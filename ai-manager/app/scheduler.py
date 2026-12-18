"""Фонові задачі: одне ввічливе нагадування, сповіщення власнику, перевірка оплат Monobank, відстеження ТТН, оновлення каталогу."""
import threading
import time

from . import catalog, db, novaposhta, orders, outbox, payments
from .config import C


def reminders():
    t = db.now()
    after = C.REMIND_AFTER_MIN * 60
    # одне нагадування: покупець не відповів після нашого повідомлення
    for o in db.q("SELECT * FROM orders WHERE status IN ('WAITING_CONFIRMATION','WAITING_PAYMENT') AND reminded_at IS NULL "
                  "AND channel IS NOT NULL AND last_bot_at IS NOT NULL AND last_bot_at<? "
                  "AND (last_customer_at IS NULL OR last_customer_at<last_bot_at)", (t - after,)):
        o = db.order(o['id'])
        db.ex('UPDATE orders SET reminded_at=? WHERE id=?', (t, o['id']))
        if not orders.automation_allowed(o):
            continue
        if o['status'] == 'WAITING_CONFIRMATION':
            msg = {'text': f"Нагадую про ваше замовлення №{o['id']} на {orders.money(o['total'])} грн 🙂 Підтвердіть, будь ласка, чи все правильно — і ми одразу його оформимо.",
                   'buttons': [[{'text': '✅ Підтверджую замовлення', 'data': f"c:{o['id']}"}],
                               [{'text': '✏️ Хочу змінити дані', 'data': f"e:{o['id']}"}],
                               [{'text': '❌ Скасувати замовлення', 'data': f"x:{o['id']}"}]]}
        else:
            link = orders.pay_link(o)
            msg = {'text': f"Нагадую: щоб ми відправили замовлення №{o['id']}, залишилось сплатити доставку — {o['prepay']} грн. "
                           f"У коментарі вкажіть «Замовлення {o['id']}». Якщо вже оплатили — дякуємо, бот напише, щойно банк підтвердить."}
            if link:
                msg['buttons'] = [[{'text': f"💳 Оплатити доставку {o['prepay']} грн", 'url': link}]]
        orders.send(o, msg, 'reminder', dedupe=f"remind:{o['id']}:{o['status']}", at=orders.next_allowed(t))
    # власнику: клієнт так і не відповів
    for o in db.q("SELECT * FROM orders WHERE status IN ('WAITING_CONFIRMATION','WAITING_PAYMENT') AND owner_alerted_at IS NULL "
                  "AND updated_at<? AND (last_customer_at IS NULL OR last_customer_at<?)", (t - C.OWNER_ALERT_AFTER_MIN * 60, t - C.OWNER_ALERT_AFTER_MIN * 60)):
        db.ex('UPDATE orders SET owner_alerted_at=? WHERE id=?', (t, o['id']))
        what = 'не підтвердив замовлення' if o['status'] == 'WAITING_CONFIRMATION' else 'не оплатив доставку'
        orders.notify_owner(f"⏰ Клієнт не відповідає ({what}): {orders.order_line(db.order(o['id']))}\nМожна зателефонувати.",
                            dedupe=f"own-silent:{o['id']}:{o['status']}", order_id=o['id'])
    # власнику: клієнт не відкрив жоден месенджер — завдання на привʼязку / дзвінок
    for o in db.q("SELECT * FROM orders WHERE status='WAITING_CHANNEL_LINK' AND owner_alerted_at IS NULL AND created_at<?",
                  (t - C.CHANNEL_LINK_ALERT_MIN * 60,)):
        db.ex('UPDATE orders SET owner_alerted_at=? WHERE id=?', (t, o['id']))
        orders.notify_owner(f"📵 Клієнт не підключив Telegram{'/Viber' if C.viber_on() else ''} після замовлення: {orders.order_line(db.order(o['id']))}\n"
                            "Бот не може написати першим — зателефонуйте або надішліть клієнту посилання на бота.",
                            dedupe=f"own-nolink:{o['id']}", order_id=o['id'])


def tracking():
    for o in db.q("SELECT * FROM orders WHERE ttn IS NOT NULL AND status='SHIPPED'"):
        try:
            r = novaposhta.track(o['ttn'], o.get('phone'))
        except Exception as e:
            db.log_error('novaposhta-track', f"{o['id']}: {e}")
            continue
        if not r:
            continue
        if r['status'] != o.get('np_status'):
            db.ex('UPDATE orders SET np_status=?, updated_at=? WHERE id=?', (r['status'], db.now(), o['id']))
            orders.log_change(o['id'], 'np_status', o.get('np_status'), r['status'], 'novaposhta')
        if r['code'] in novaposhta.DELIVERED_CODES:
            db.ex("UPDATE orders SET delivery_status='DELIVERED' WHERE id=?", (o['id'],))
            od = orders.set_status(o['id'], 'DELIVERED', 'novaposhta')
            orders.notify_owner(f"📬 Замовлення #{o['id']} отримано клієнтом (ТТН {o['ttn']})", dedupe=f"own-delivered:{o['id']}", order_id=o['id'])
        elif r['code'] in novaposhta.RETURN_CODES:
            db.ex("UPDATE orders SET delivery_status='RETURNING' WHERE id=?", (o['id'],))
            orders.handoff(db.order(o['id']), f"Нова Пошта: {r['status']}", 'novaposhta')
        elif r['code'] == '7' and not db.one("SELECT 1 FROM outbox WHERE dedupe_key=?", (f"arrived:{o['id']}",)):
            orders.send(db.order(o['id']), {'text': f"Ваша посилка №{o['id']} вже у відділенні 📦 {r.get('warehouse') or ''}\nТТН {o['ttn']}. Можна забирати — примірка перед оплатою."},
                        'arrived', dedupe=f"arrived:{o['id']}")


def loop(stop):
    last = {'remind': 0, 'mono': 0, 'track': 0, 'cat': 0}
    while not stop.is_set():
        t = time.time()
        for name, every, fn in (('remind', 60, reminders), ('track', 1800, tracking), ('cat', C.CATALOG_REFRESH_SEC, lambda: catalog.refresh(True))):
            if t - last[name] >= every:
                last[name] = t
                try:
                    fn()
                except Exception as e:
                    db.log_error(f'scheduler:{name}', str(e))
        waiting = C.mono_on() and db.one("SELECT 1 FROM orders WHERE status='WAITING_PAYMENT' LIMIT 1")
        if C.mono_on() and (t - last['mono'] >= (90 if waiting else 900) or (db.get_setting('mono_poll_asap') == '1' and t - last['mono'] >= 62)):
            last['mono'] = t
            db.set_setting('mono_poll_asap', '0')
            payments.poll()
        stop.wait(5)


def start(stop):
    th = threading.Thread(target=loop, args=(stop,), daemon=True, name='scheduler')
    th.start()
    return th
