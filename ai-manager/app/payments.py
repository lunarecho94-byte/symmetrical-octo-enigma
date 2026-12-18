"""Підтвердження передоплати через Monobank (особистий ключ власника, api.monobank.ua).
Оплата вважається отриманою ЛИШЕ коли банк показує надходження в банку з номером замовлення в коментарі.
Вебхук Monobank не має підпису, тому він лише «будить» перевірку — сам факт оплати береться з виписки банку."""
import re
import threading
import time

from . import db, http, orders
from .config import C

_last_call = [0.0]
_call_lock = threading.Lock()
ORDER_RE = re.compile(r'UG[\s\-_]*(\d{6})(?:[\s\-_]*(\d{1,2}))?', re.I)


def _mono(path, method='GET', data=None):
    with _call_lock:   # Monobank дозволяє 1 запит на 60 секунд
        wait = 61 - (time.time() - _last_call[0])
        if wait > 0 and method == 'GET' and _last_call[0]:
            return None
        _last_call[0] = time.time()
    h = {'X-Token': C.MONO_TOKEN}
    return http.request(method, f'{C.MONO_API}{path}', data, headers=h, timeout=30)


def jar_id():
    jid = db.get_setting('mono_jar_id')
    if jid:
        return jid
    info = _mono('/personal/client-info')
    if info is None:
        return None
    tail = (C.MONO_JAR_URL.rstrip('/').split('/')[-1].split('?')[0]) if C.MONO_JAR_URL else ''
    jars = info.get('jars') or []
    for j in jars:
        sid = str(j.get('sendId', ''))
        if tail and (sid.endswith(tail) or sid == f'jar/{tail}'):
            db.set_setting('mono_jar_id', j['id'])
            db.set_setting('mono_jar_title', j.get('title', ''))
            return j['id']
    if len(jars) == 1 and not tail:
        db.set_setting('mono_jar_id', jars[0]['id'])
        return jars[0]['id']
    db.log_error('monobank', f'банку не знайдено серед {len(jars)} банок рахунку (перевірте MONO_JAR_URL)')
    return None


def poll():
    if not C.mono_on():
        return 'off'
    try:
        jid = jar_id()
        if not jid:
            return 'no-jar'
        frm = int(db.get_setting('mono_last_time') or (time.time() - 3 * 86400)) - 600
        to = int(time.time())
        items = _mono(f'/personal/statement/{jid}/{frm}/{to}')
        if items is None:
            return 'rate'
        for it in items:
            handle_item(it, jid)
        db.set_setting('mono_last_time', to)
        db.set_setting('mono_last_ok', to)
        return f'ok:{len(items)}'
    except Exception as e:
        db.log_error('monobank', str(e))
        return 'error'


def find_order(text):
    for m in ORDER_RE.finditer(text or ''):
        cand = [f'UG-{m.group(1)}-{m.group(2)}'] if m.group(2) else []
        cand.append(f'UG-{m.group(1)}')
        for oid in cand:
            o = db.order(oid)
            if o:
                return o
    return None


def handle_item(it, account):
    amount = int(it.get('amount') or 0)
    if amount <= 0:
        return
    pid = str(it.get('id'))
    if db.one('SELECT 1 FROM payments WHERE id=?', (pid,)):
        return
    text = f"{it.get('comment') or ''} {it.get('description') or ''}"
    o = find_order(text)
    db.ex('INSERT OR IGNORE INTO payments(id,account,amount,comment,description,time,order_id,matched_by,created_at) VALUES(?,?,?,?,?,?,?,?,?)',
          (pid, account, amount, it.get('comment'), it.get('description'), it.get('time'), o['id'] if o else None,
           'comment' if o else None, db.now()))
    if not o:
        orders.notify_owner(f"💳 У банку надійшло {orders.money(amount / 100)} грн без номера замовлення в коментарі "
                            f"(«{(it.get('comment') or '').strip()[:80]}»). Призначте платіж замовленню в панелі AI-менеджера.",
                            dedupe=f'own-unmatched:{pid}')
        return
    if amount < o['prepay'] * 100:
        orders.notify_owner(f"💳 Замовлення #{o['id']}: надійшло {orders.money(amount / 100)} грн — менше за передоплату {o['prepay']} грн. Перевірте.",
                            dedupe=f'own-partial:{pid}', order_id=o['id'])
        return
    if o['status'] == 'CANCELLED':
        orders.notify_owner(f"💳 Оплата {orders.money(amount / 100)} грн надійшла за СКАСОВАНЕ замовлення #{o['id']} — зв'яжіться з клієнтом.",
                            dedupe=f'own-paidcancel:{pid}', order_id=o['id'])
        return
    orders.mark_paid(o, 'monobank', pid, amount)


def assign(payment_id, order_id, by='manager'):
    p = db.one('SELECT * FROM payments WHERE id=?', (payment_id,))
    o = db.order(order_id)
    if not p or not o:
        raise ValueError('платіж або замовлення не знайдено')
    db.ex("UPDATE payments SET order_id=?, matched_by='manager' WHERE id=?", (order_id, payment_id))
    return orders.mark_paid(o, by, payment_id, p['amount'])


def set_webhook():
    if not (C.mono_on() and C.PUBLIC_URL and C.MONO_WEBHOOK_SECRET):
        raise ValueError('Потрібні MONO_TOKEN, PUBLIC_URL і MONO_WEBHOOK_SECRET')
    with _call_lock:
        _last_call[0] = time.time()
    http.request('POST', f'{C.MONO_API}/personal/webhook', {'webHookUrl': f'{C.PUBLIC_URL}/api/mono/webhook/{C.MONO_WEBHOOK_SECRET}'},
                 headers={'X-Token': C.MONO_TOKEN}, timeout=30)
    return {'ok': True}


def on_webhook(payload):
    """Подія від Monobank — лише сигнал перевірити виписку (без довіри до вмісту)."""
    db.set_setting('mono_poll_asap', '1')
