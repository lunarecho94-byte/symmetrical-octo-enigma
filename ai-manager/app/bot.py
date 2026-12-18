"""Розмова з покупцем — спільна логіка для Telegram і Viber.
Кнопки обробляються сервером напряму (надійно й безкоштовно), вільний текст — Claude."""
import json
import re

from . import ai, db, orders, outbox
from .config import C

STOP_RE = re.compile(r'^\s*(/stop|стоп|stop|відписатися|отписаться|відписатись)\s*$', re.I)


def peer_row(channel, peer):
    return db.one('SELECT * FROM peers WHERE channel=? AND peer=?', (channel, str(peer)))


def upsert_peer(channel, peer, name=None, phone=None):
    ts = db.now()
    db.ex('INSERT INTO peers(channel,peer,phone,name,created_at,updated_at) VALUES(?,?,?,?,?,?) '
          'ON CONFLICT(channel,peer) DO UPDATE SET phone=COALESCE(excluded.phone,peers.phone), name=COALESCE(excluded.name,peers.name), updated_at=excluded.updated_at',
          (channel, str(peer), phone, name, ts, ts))


def set_state(channel, peer, state, data=None):
    db.ex('UPDATE peers SET state=?, state_data=?, updated_at=? WHERE channel=? AND peer=?',
          (state, json.dumps(data, ensure_ascii=False) if data else None, db.now(), channel, str(peer)))


def current_order(channel, peer):
    col = 'tg_chat_id' if channel == 'telegram' else 'viber_user_id'
    o = db.one(f"SELECT id FROM orders WHERE {col}=? AND status NOT IN ('DELIVERED','CANCELLED') ORDER BY created_at DESC LIMIT 1", (str(peer),))
    if not o:
        o = db.one(f'SELECT id FROM orders WHERE {col}=? AND created_at>? ORDER BY created_at DESC LIMIT 1', (str(peer), db.now() - 30 * 86400))
    return db.order(o['id']) if o else None


def say(channel, peer, msg, order_id=None, kind='reply', role='bot', dedupe=None):
    if isinstance(msg, str):
        msg = {'text': msg}
    return outbox.enqueue(channel, peer, msg, dedupe_key=dedupe, order_id=order_id, kind=kind, role=role)


def record_in(channel, peer, text, order_id=None, meta=None):
    db.ex('INSERT INTO messages(order_id,channel,peer,direction,role,text,meta,created_at) VALUES(?,?,?,?,?,?,?,?)',
          (order_id, channel, str(peer), 'in', 'customer', (text or '')[:4000], json.dumps(meta) if meta else None, db.now()))
    if order_id:
        db.ex('UPDATE orders SET last_customer_at=? WHERE id=?', (db.now(), order_id))
        outbox.cancel_pending(order_id, ['reminder'])


def owns(o, channel, peer):
    if not o:
        return False
    return str(o.get('tg_chat_id' if channel == 'telegram' else 'viber_user_id') or '') == str(peer)


WELCOME = ("Вітаємо в URBAN! 👋\nЯ — менеджер магазину зимового одягу. Допоможу підібрати куртку чи інший одяг, розмір, "
           "розповім про доставку й оплату.\n\nЩо шукаєте?")


def handle(ev):
    """ev: channel, peer, name, text, button, start, contact, contact_own (bool)"""
    ch, peer = ev['channel'], str(ev['peer'])
    upsert_peer(ch, peer, ev.get('name'))
    o = current_order(ch, peer)

    # 1) вхід за одноразовим посиланням із сайту
    if ev.get('start') is not None:
        token = ev['start']
        record_in(ch, peer, '/start', o['id'] if o else None)
        if not token:
            if o and o['status'] == 'WAITING_CONFIRMATION':
                return orders.send_summary(o, again=True)
            return say(ch, peer, WELCOME)
        linked, err = orders.consume_token(token, ch, peer)
        if err:
            text = {'used': 'Це посилання вже використане в іншому чаті.', 'expired': 'Термін дії посилання минув.'}.get(err, 'Посилання недійсне.')
            return say(ch, peer, text + ' Напишіть, будь ласка, номер замовлення або телефон — менеджер допоможе. Також можу допомогти з вибором одягу 🙂')
        linked = orders.bind(linked, ch, peer, ev.get('name'))
        upsert_peer(ch, peer, ev.get('name'), linked.get('phone'))
        if linked['status'] in ('WAITING_CHANNEL_LINK', 'NEW', 'WAITING_CONFIRMATION'):
            orders.send_summary(linked, again=linked['status'] == 'WAITING_CONFIRMATION')
            orders.set_status(linked['id'], 'WAITING_CONFIRMATION', 'customer', f'покупець відкрив бота ({ch})')
        else:
            say(ch, peer, f"Замовлення №{linked['id']} знайдено ✅ Поточний стан: {status_text(linked)}", linked['id'])
        return True

    # 2) контакт (телефон)
    if ev.get('contact'):
        record_in(ch, peer, '[поділився номером телефону]', o['id'] if o else None)
        if not ev.get('contact_own'):
            return say(ch, peer, 'Будь ласка, надішліть саме свій номер кнопкою «📱 Надіслати мій номер».')
        phone = orders.norm_phone(ev['contact'])
        if not phone:
            return say(ch, peer, 'Не вдалося розпізнати номер. Напишіть його, будь ласка, у форматі 0XX XXX XX XX.')
        upsert_peer(ch, peer, ev.get('name'), phone)
        col = 'tg_chat_id' if ch == 'telegram' else 'viber_user_id'
        db.ex(f'INSERT INTO customers(phone,name,{col},consent,consent_at,created_at,updated_at) VALUES(?,?,?,1,?,?,?) '
              f'ON CONFLICT(phone) DO UPDATE SET {col}=excluded.{col}, consent=1, unsubscribed=0, updated_at=excluded.updated_at',
              (phone, ev.get('name'), peer, db.now(), db.now(), db.now()))
        if o and o['status'] == 'WAITING_PHONE':
            db.ex('UPDATE orders SET phone=?, updated_at=? WHERE id=?', (phone, db.now(), o['id']))
            orders.set_status(o['id'], 'NEW', 'customer', 'отримано телефон')
            o = db.order(o['id'])
            orders.bind(o, ch, peer)
            orders.send_summary(db.order(o['id']))
            orders.set_status(o['id'], 'WAITING_CONFIRMATION', 'customer')
            return True
        say(ch, peer, {'text': 'Дякую, номер збережено ✅', 'remove_keyboard': True})
        return _ai_turn(ch, peer, o, extra='Покупець щойно поділився номером телефону. Продовж оформлення.')

    # 3) кнопки
    if ev.get('button'):
        return _button(ch, peer, ev['button'], o, ev.get('message_id'))

    text = (ev.get('text') or '').strip()
    if not text:
        return None
    record_in(ch, peer, text, o['id'] if o else None)

    # 4) відписка
    if STOP_RE.match(text):
        p = peer_row(ch, peer) or {}
        if p.get('phone'):
            db.ex('UPDATE customers SET unsubscribed=1, updated_at=? WHERE phone=?', (db.now(), p['phone']))
        if o:
            outbox.cancel_pending(o['id'], ['reminder'])
            orders.notify_owner(f"🔕 Клієнт відписався від повідомлень бота: {orders.order_line(o)}", dedupe=f'own-stop:{ch}:{peer}', order_id=o['id'])
        return say(ch, peer, 'Ви відписалися від автоматичних повідомлень. Якщо знадобиться допомога — просто напишіть сюди.', dedupe=f'stop:{ch}:{peer}:{db.now() // 3600}')

    p = peer_row(ch, peer) or {}
    if p.get('phone'):
        db.ex('UPDATE customers SET unsubscribed=0 WHERE phone=? AND unsubscribed=1', (p['phone'],))
    state = p.get('state')
    extra = None
    if state and state.startswith('edit:'):
        extra = f"Покупець натиснув «змінити {orders.FIELDS.get(state[5:], state[5:])}» і зараз пише нове значення. Виклич propose_order_change."
        set_state(ch, peer, None)
    return _ai_turn(ch, peer, o, extra)


def _manager_mode(o):
    return db.get_setting('ai_enabled') != '1' or (o and (not o['ai_enabled'] or o['status'] == 'NEEDS_MANAGER'))


def _forward_to_owner(ch, peer, o, text):
    who = orders.order_line(o) if o else f'{ch} {peer}'
    orders.notify_owner(f"💬 Клієнт пише ({who}):\n«{text[:1500]}»\nВідповісти можна в панелі AI-менеджера.", order_id=o['id'] if o else None)
    say(ch, peer, 'Дякую! Передав ваше повідомлення менеджеру — він відповість найближчим часом.', o['id'] if o else None,
        dedupe=f'ack:{ch}:{peer}:{db.now() // 1800}')


def _rate_ok(ch, peer):
    p = peer_row(ch, peer) or {}
    calls = [t for t in json.loads(p.get('ai_calls_json') or '[]') if t > db.now() - 3600]
    if len(calls) >= C.AI_MAX_PER_HOUR:
        return False
    calls.append(db.now())
    db.ex('UPDATE peers SET ai_calls_json=? WHERE channel=? AND peer=?', (json.dumps(calls), ch, str(peer)))
    return True


def _ai_turn(ch, peer, o, extra=None):
    last = db.one("SELECT text FROM messages WHERE channel=? AND peer=? AND direction='in' ORDER BY id DESC LIMIT 1", (ch, str(peer)))
    text = (last or {}).get('text') or ''
    if _manager_mode(o) or not C.ai_on():
        return _forward_to_owner(ch, peer, o, text)
    if not _rate_ok(ch, peer):
        if o:
            orders.handoff(o, 'забагато повідомлень за годину', 'system')
        return say(ch, peer, 'Дякую за повідомлення! Підключаю менеджера — він відповість найближчим часом.', o['id'] if o else None,
                   dedupe=f'rate:{ch}:{peer}:{db.now() // 3600}')
    ctx = ai.Ctx(ch, peer, o)
    try:
        if extra:
            db.ex("INSERT INTO messages(order_id,channel,peer,direction,role,text,created_at) VALUES(?,?,?,'system','system',?,?)",
                  (o['id'] if o else None, ch, str(peer), extra, db.now()))
        answer = ai.reply(ctx, extra)
    except Exception as e:
        db.log_error('claude', f'{type(e).__name__}: {e}')
        if o:
            orders.handoff(o, 'AI тимчасово не відповідає', 'system')
        else:
            orders.notify_owner(f'🙋 AI не зміг відповісти клієнту ({ch}): «{text[:300]}»')
        return say(ch, peer, 'Вибачте, зараз не можу відповісти — передав питання менеджеру, він напише найближчим часом.',
                   o['id'] if o else None, dedupe=f'aifail:{ch}:{peer}:{db.now() // 600}')
    oid = ctx.order['id'] if ctx.order else None
    if ctx.need_contact:
        say(ch, peer, {'text': answer or 'Щоб оформити замовлення, поділіться, будь ласка, номером телефону 👇', 'request_contact': True}, oid, role='ai')
        return True
    if answer:
        say(ch, peer, answer, oid, kind='ai', role='ai')
    return True



def status_text(o):
    return {
        'WAITING_CONFIRMATION': 'очікує вашого підтвердження', 'CONFIRMED': 'підтверджено',
        'WAITING_PAYMENT': f"очікуємо оплату доставки {o['prepay']} грн", 'PAID': 'оплачено, готуємо до відправки',
        'PREPARING': 'готуємо до відправки', 'SHIPPED': f"відправлено, ТТН {o.get('ttn') or '—'}", 'DELIVERED': 'доставлено',
        'CANCELLED': 'скасовано', 'NEEDS_MANAGER': 'з ним працює менеджер',
    }.get(o['status'], 'обробляється')


EDIT_BUTTONS = [('size', 'Розмір'), ('product', 'Товар'), ('qty', 'Кількість'), ('name', "Ім'я"), ('phone', 'Телефон'),
                ('city', 'Місто'), ('warehouse', 'Відділення НП')]
EDIT_ASK = {'size': 'Який розмір вам потрібен?', 'product': 'Який товар хочете замість цього? Можна назву, артикул або посилання.',
            'qty': 'Яка кількість потрібна?', 'name': "Напишіть, будь ласка, правильне ім'я та прізвище.",
            'phone': 'Напишіть, будь ласка, правильний номер телефону.', 'city': 'В яке місто доставити?',
            'warehouse': 'Напишіть номер або адресу відділення Нової Пошти (поштомати не підходять).'}


def _button(ch, peer, data, o_cur, message_id=None):
    record_in(ch, peer, f'[кнопка] {data}', o_cur['id'] if o_cur else None)
    m = re.fullmatch(r'(c|e|x|xy|xn|ay|an|ef):([A-Za-z0-9_-]+)(?::(\w+))?', data or '')
    if not m:
        return say(ch, peer, 'Ця кнопка вже не діє. Напишіть, будь ласка, що потрібно 🙂')
    act, ref, sub = m.groups()
    if act in ('ay', 'an'):
        chg = db.one('SELECT * FROM pending_changes WHERE id=?', (int(ref),)) if ref.isdigit() else None
        o = db.order(chg['order_id']) if chg else None
    else:
        o = db.order(ref)
    if not owns(o, ch, peer):
        return say(ch, peer, 'Це замовлення привʼязане до іншого чату. Якщо це ваше замовлення — напишіть менеджеру.')
    if act == 'c':
        o2, done = orders.confirm(o)
        if not done:
            return say(ch, peer, f"Замовлення №{o['id']}: {status_text(o)}.", o['id'])
        return True
    if act == 'e':
        if o['status'] in ('SHIPPED', 'DELIVERED', 'CANCELLED'):
            return say(ch, peer, f"Замовлення вже {status_text(o)} — змінити його неможливо. Напишіть, і менеджер допоможе.", o['id'])
        rows = [[{'text': t, 'data': f"ef:{o['id']}:{f}"} for f, t in EDIT_BUTTONS[i:i + 2]] for i in range(0, len(EDIT_BUTTONS), 2)]
        return say(ch, peer, {'text': 'Що саме потрібно змінити?', 'buttons': rows}, o['id'])
    if act == 'ef':
        if sub not in orders.FIELDS:
            return None
        if sub in ('size', 'product', 'qty') and len(o['items']) > 1:
            names = '\n'.join(f"{i + 1}. {it['name']} ({it.get('size') or '—'})" for i, it in enumerate(o['items']))
            say(ch, peer, f"У замовленні кілька товарів:\n{names}\nВкажіть номер позиції та нове значення.", o['id'])
        else:
            say(ch, peer, EDIT_ASK[sub], o['id'])
        set_state(ch, peer, f'edit:{sub}', {'order': o['id']})
        if not C.ai_on() or _manager_mode(o):
            orders.notify_owner(f"✏️ Клієнт хоче змінити {orders.FIELDS[sub]} у замовленні {orders.order_line(o)} — AI вимкнено, потрібен менеджер.",
                                dedupe=f"own-edit:{o['id']}:{sub}", order_id=o['id'])
        return True
    if act == 'x':
        if o['status'] in ('SHIPPED', 'DELIVERED', 'CANCELLED'):
            return say(ch, peer, f"Замовлення вже {status_text(o)}.", o['id'])
        return say(ch, peer, {'text': f"Точно скасувати замовлення №{o['id']}?",
                              'buttons': [[{'text': '❌ Так, скасувати', 'data': f"xy:{o['id']}"}, {'text': '↩️ Ні, залишити', 'data': f"xn:{o['id']}"}]]}, o['id'])
    if act == 'xy':
        o2, done = orders.cancel(o)
        if done:
            return say(ch, peer, f"Замовлення №{o['id']} скасовано. Якщо передумаєте або захочете підібрати щось інше — пишіть, я на звʼязку 🙂", o['id'],
                       dedupe=f"cancelled:{o['id']}")
        return say(ch, peer, f"Замовлення №{o['id']}: {status_text(o)}.", o['id'])
    if act == 'xn':
        return say(ch, peer, 'Чудово, залишаємо замовлення ✅' + (' Підтвердіть його, будь ласка, кнопкою вище.' if o['status'] == 'WAITING_CONFIRMATION' else ''), o['id'])
    if act == 'ay':
        o2, text = orders.apply_change(int(ref))
        say(ch, peer, text, o['id'])
        if o2 and o2['status'] == 'WAITING_CONFIRMATION':
            orders.send_summary(o2, again=True)
        return True
    if act == 'an':
        db.ex("UPDATE pending_changes SET status='rejected' WHERE id=? AND status='pending'", (int(ref),))
        return say(ch, peer, 'Добре, залишаємо як було.', o['id'])
    return None
