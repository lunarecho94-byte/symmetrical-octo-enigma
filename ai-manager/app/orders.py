"""Замовлення: прийом, єдиний облік, статуси, перший контакт, підтвердження, зміни, оплата, ТТН."""
import datetime as dt
import hashlib
import json
import re
import secrets
import urllib.parse
import zoneinfo

from . import catalog, channels, db, outbox
from .config import C

KYIV = zoneinfo.ZoneInfo('Europe/Kyiv')
SHOP_NAME = 'URBAN'


# ---------------- допоміжне ----------------

def norm_phone(s):
    d = re.sub(r'\D', '', str(s or ''))
    if d.startswith('80') and len(d) == 11:
        d = '3' + d
    if d.startswith('0') and len(d) == 10:
        d = '38' + d
    if len(d) == 12 and d.startswith('380'):
        return d
    return None


def show_phone(p):
    return f'+{p[:3]} {p[3:5]} {p[5:8]} {p[8:10]} {p[10:]}' if p and len(p) == 12 else (p or '—')


def money(v):
    return f'{int(v):,}'.replace(',', ' ')


def kyiv_now():
    return dt.datetime.now(KYIV)


def next_allowed(ts):
    """Нагадування не шлемо вночі: переносимо на ранок."""
    t = dt.datetime.fromtimestamp(ts, KYIV)
    if C.QUIET_FROM <= t.hour or t.hour < C.QUIET_TO:
        day = t if t.hour < C.QUIET_TO else t + dt.timedelta(days=1)
        t = day.replace(hour=C.QUIET_TO, minute=5, second=0, microsecond=0)
    return int(t.timestamp())


def hash_token(raw):
    return hashlib.sha256(raw.encode()).hexdigest()


def notify_owner(text, dedupe=None, order_id=None):
    outbox.enqueue('owner', C.OWNER_TG_CHAT_ID or 'owner', {'text': text}, dedupe_key=dedupe, order_id=order_id, kind='owner')


def log_change(oid, field, old, new, by, note=None):
    db.ex('INSERT INTO status_log(order_id,field,old,new,by,note,at) VALUES(?,?,?,?,?,?,?)',
          (oid, field, None if old is None else str(old), None if new is None else str(new), by, note, db.now()))


def system_msg(o, text):
    db.ex('INSERT INTO messages(order_id,channel,peer,direction,role,text,created_at) VALUES(?,?,?,?,?,?,?)',
          (o['id'], o.get('channel'), o.get('tg_chat_id') if o.get('channel') == 'telegram' else o.get('viber_user_id'),
           'system', 'system', text, db.now()))


def set_status(oid, new, by='system', note=None, field='status'):
    o = db.order(oid)
    if not o or o[field] == new:
        return o
    db.ex(f'UPDATE orders SET {field}=?, updated_at=? WHERE id=?', (new, db.now(), oid))
    log_change(oid, field, o[field], new, by, note)
    if field == 'status' and new in db.FINAL:
        outbox.cancel_pending(oid, ['reminder'])
    return db.order(oid)


def order_line(o):
    return f"#{o['id']} · {o.get('customer_name') or 'без імені'} · {show_phone(o.get('phone'))} · {money(o['total'])} грн"


# ---------------- створення ----------------

def _clean(s, n=300):
    return re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', str(s or '')).strip()[:n]


def _check_items(items):
    """Перевіряємо товари за каталогом: ціна і наявність розміру — з бази магазину, не з браузера."""
    out, warnings = [], []
    for it in items[:30]:
        qty = max(1, min(int(it.get('qty') or 1), 20))
        p = catalog.find(it.get('slug') or it.get('article') or it.get('sku') or it.get('name'))
        size = _clean(it.get('size'), 20)
        line = {'name': _clean(it.get('name'), 200), 'article': _clean(it.get('article') or it.get('sku'), 60),
                'slug': _clean(it.get('slug'), 160), 'size': size, 'qty': qty, 'price': int(float(it.get('price') or 0))}
        if p:
            line.update(name=p['name'], article=p.get('art') or p.get('sku'), slug=p['slug'], price=int(p['price']))
            if it.get('price') and int(float(it['price'])) != int(p['price']):
                warnings.append(f"ціна «{p['name']}» на сайті {it['price']} грн, у каталозі {p['price']} грн — взято з каталогу")
            if size and not catalog.has_size(p, size):
                warnings.append(f"розміру {size} товару «{p['name']}» зараз немає в наявності")
        elif catalog.products():
            warnings.append(f"товар «{line['name'] or line['article']}» не знайдено в каталозі (міг закінчитися)")
        out.append(line)
    return out, warnings


def create(data, source='site', ip=None):
    """Створює замовлення (ідемпотентно). Повертає (order, created: bool)."""
    items_in = data.get('items') or []
    if not isinstance(items_in, list) or not items_in:
        raise ValueError('немає товарів')
    phone = norm_phone(data.get('phone'))
    if source == 'site' and not phone:
        raise ValueError('некоректний телефон')
    items, warnings = _check_items(items_in)
    total = sum(i['price'] * i['qty'] for i in items)
    ext = _clean(data.get('order_id') or data.get('id'), 40)
    if ext and not re.fullmatch(r'[A-Za-z0-9_-]{3,40}', ext):
        ext = ''
    # ключ дубля: той самий номер із сайту, або той самий телефон+товари протягом 10 хв
    basket = '|'.join(sorted(f"{i['slug'] or i['article']}:{i['size']}:{i['qty']}" for i in items))
    dkey = f'{source}:{ext}' if ext else f"{source}:{phone}:{hashlib.sha1(basket.encode()).hexdigest()[:12]}:{db.now() // 600}"
    with db.tx():
        ex_ = db.conn().execute('SELECT id FROM orders WHERE dedupe_key=?', (dkey,)).fetchone()
        if ex_:
            o = None
            existing = ex_['id']
        else:
            existing = None
            if phone:
                rec = db.conn().execute("SELECT id, items_json FROM orders WHERE phone=? AND created_at>? AND status NOT IN ('CANCELLED','DELIVERED') ORDER BY created_at DESC",
                                        (phone, db.now() - 600)).fetchall()
                for r in rec:
                    b2 = '|'.join(sorted(f"{i.get('slug') or i.get('article')}:{i.get('size')}:{i.get('qty')}" for i in json.loads(r['items_json'])))
                    if b2 == basket:
                        existing = r['id']
                        break
            if not existing:
                oid = ext or f"UG-{secrets.randbelow(900000) + 100000}"
                n = 1
                while db.conn().execute('SELECT 1 FROM orders WHERE id=?', (oid,)).fetchone():
                    n += 1
                    oid = f'{ext or "UG"}-{n}' if ext else f"UG-{secrets.randbelow(900000) + 100000}"
                ts = db.now()
                db.conn().execute(
                    'INSERT INTO orders(id,source,dedupe_key,customer_name,phone,city,warehouse,items_json,total,prepay,utm,comment,'
                    'no_call,page,status,warnings,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                    (oid, source, dkey, _clean(data.get('name'), 120), phone, _clean(data.get('city'), 200),
                     _clean(data.get('warehouse'), 300), json.dumps(items, ensure_ascii=False), total,
                     C.PREPAY if source in ('site', 'telegram', 'viber', 'manual') else 0, _clean(data.get('utm'), 600),
                     _clean(data.get('comment'), 1000), 1 if data.get('no_call') else 0, _clean(data.get('page'), 300),
                     'NEW', '\n'.join(warnings) or None, ts, ts))
                db.conn().execute('INSERT INTO status_log(order_id,field,old,new,by,note,at) VALUES(?,?,?,?,?,?,?)',
                                  (oid, 'status', None, 'NEW', source, None, ts))
                if phone:
                    db.conn().execute('INSERT INTO customers(phone,name,created_at,updated_at) VALUES(?,?,?,?) '
                                      'ON CONFLICT(phone) DO UPDATE SET name=COALESCE(excluded.name,customers.name), updated_at=excluded.updated_at',
                                      (phone, _clean(data.get('name'), 120) or None, ts, ts))
                o = oid
    if existing:
        return db.order(existing), False
    order = db.order(o)
    if C.OWNER_NOTIFY_NEW:
        notify_owner(f"🆕 Нове замовлення {order_line(order)}\n{items_text(order)}", dedupe=f'own-new:{o}', order_id=o)
    if warnings:
        notify_owner(f"⚠️ Замовлення #{o}: перевірте\n" + '\n'.join(f'• {w}' for w in warnings), dedupe=f'own-warn:{o}', order_id=o)
    return order, True


# ---------------- канали та прив'язка ----------------

def make_tokens(oid):
    """Одноразові коди прив'язки (у базі — лише хеш), окремо для кожного каналу."""
    res = {}
    for ch, on in (('telegram', C.telegram_on()), ('viber', C.viber_on())):
        if not on:
            continue
        raw = secrets.token_urlsafe(24)
        db.ex('INSERT INTO link_tokens(token_hash,order_id,channel,expires_at,created_at) VALUES(?,?,?,?,?)',
              (hash_token(raw), oid, ch, db.now() + C.LINK_TTL_HOURS * 3600, db.now()))
        link = channels.tg_link(raw) if ch == 'telegram' else channels.viber_link(raw)
        if link:
            res[ch] = link
    return res


def consume_token(raw, channel, peer):
    """Перевіряє код: існує, не прострочений, не використаний іншим. Повертає (order, error)."""
    if not raw or not re.fullmatch(r'[A-Za-z0-9_-]{16,64}', raw):
        return None, 'invalid'
    h = hash_token(raw)
    with db.tx():
        r = db.conn().execute('SELECT * FROM link_tokens WHERE token_hash=? AND channel=?', (h, channel)).fetchone()
        if not r:
            return None, 'invalid'
        if r['used_at']:
            if r['used_by'] == str(peer):
                return db.order(r['order_id']), None   # той самий покупець відкрив посилання вдруге
            return None, 'used'
        if r['expires_at'] < db.now():
            return None, 'expired'
        db.conn().execute('UPDATE link_tokens SET used_at=?, used_by=? WHERE token_hash=?', (db.now(), str(peer), h))
    return db.order(r['order_id']), None


def bind(o, channel, peer, name=None):
    """Пов'язує месенджер з покупцем (телефоном) і замовленням. Згода — покупець сам відкрив бота."""
    ts = db.now()
    col = 'tg_chat_id' if channel == 'telegram' else 'viber_user_id'
    db.ex(f'UPDATE orders SET channel=?, {col}=?, updated_at=? WHERE id=?', (channel, str(peer), ts, o['id']))
    if o.get('phone'):
        extra = ', viber_subscribed=1' if channel == 'viber' else ''
        db.ex(f'UPDATE customers SET {col}=?, consent=1, consent_at=COALESCE(consent_at,?), unsubscribed=0{extra}, updated_at=? WHERE phone=?',
              (str(peer), ts, ts, o['phone']))
    db.ex('INSERT INTO peers(channel,peer,phone,name,created_at,updated_at) VALUES(?,?,?,?,?,?) '
          'ON CONFLICT(channel,peer) DO UPDATE SET phone=COALESCE(excluded.phone,peers.phone), name=COALESCE(excluded.name,peers.name), updated_at=excluded.updated_at',
          (channel, str(peer), o.get('phone'), name, ts, ts))
    log_change(o['id'], 'channel', o.get('channel'), channel, 'customer', 'покупець підключив месенджер')
    return db.order(o['id'])


def available_channel(o):
    """Куди можна написати першими: Viber (якщо підписаний) → Telegram (якщо є chat_id) → нікуди."""
    c = db.customer(o.get('phone'))
    if not c or c.get('unsubscribed'):
        return None, None
    if C.viber_on() and c.get('viber_user_id') and c.get('viber_subscribed'):
        return 'viber', c['viber_user_id']
    if C.telegram_on() and c.get('tg_chat_id'):
        return 'telegram', c['tg_chat_id']
    return None, None


def peer_of(o):
    if o.get('channel') == 'viber' and o.get('viber_user_id'):
        return 'viber', o['viber_user_id']
    if o.get('channel') == 'telegram' and o.get('tg_chat_id'):
        return 'telegram', o['tg_chat_id']
    return None, None


def send(o, msg, kind, dedupe=None, at=None, role='bot'):
    ch, peer = peer_of(o)
    if not ch:
        return None
    return outbox.enqueue(ch, peer, msg, dedupe_key=dedupe, order_id=o['id'], kind=kind, at=at, role=role)


def automation_allowed(o):
    c = db.customer(o.get('phone'))
    return not (c and (c.get('auto_off') or c.get('unsubscribed')))


def start(o):
    """Головна функція: після нового замовлення система сама першою пише покупцю, якщо є куди."""
    if o['status'] != 'NEW':
        return o, {}
    if not o.get('phone'):
        return set_status(o['id'], 'WAITING_PHONE', note='немає телефону'), {}
    c = db.customer(o['phone']) or {}
    if c.get('auto_off'):
        o = set_status(o['id'], 'NEEDS_MANAGER', note='автоматичні повідомлення для клієнта вимкнено')
        notify_owner(f"👤 Замовлення {order_line(o)}: для цього клієнта автоповідомлення вимкнено — потрібен менеджер.",
                     dedupe=f'own-auto-off:{o["id"]}', order_id=o['id'])
        return o, {}
    ch, peer = available_channel(o)
    if ch:
        o = bind(o, ch, peer)
        send_summary(o)
        return set_status(o['id'], 'WAITING_CONFIRMATION', note=f'перше повідомлення в {ch}'), {}
    links = make_tokens(o['id'])
    return set_status(o['id'], 'WAITING_CHANNEL_LINK', note='очікуємо, що покупець відкриє бота'), links


# ---------------- тексти ----------------

def items_text(o):
    rows = []
    for i in o['items']:
        rows.append(f"{i['name']}\nАртикул: {i.get('article') or '—'}\nРозмір: {i.get('size') or '—'}\nКількість: {i['qty']}")
    return '\n\n'.join(rows)


def summary_msg(o):
    name = (o.get('customer_name') or '').split(' ')[0] or 'друже'
    text = (f"Вітаємо, {name}! 👋\n\nДякуємо за замовлення в {SHOP_NAME}!\n\nВаше замовлення №{o['id']}:\n\n{items_text(o)}\n\n"
            f"💰 Сума: {money(o['total'])} грн\n\n📦 Доставка: {o.get('city') or '—'}, {o.get('warehouse') or '—'}\n\n"
            "Підкажіть, будь ласка, чи все правильно?")
    return {'text': text, 'buttons': [[{'text': '✅ Підтверджую замовлення', 'data': f"c:{o['id']}"}],
                                      [{'text': '✏️ Хочу змінити дані', 'data': f"e:{o['id']}"}],
                                      [{'text': '❌ Скасувати замовлення', 'data': f"x:{o['id']}"}]]}


def send_summary(o, again=False):
    return send(o, summary_msg(o), 'summary', dedupe=None if again else f"summary:{o['id']}")


def pay_link(o):
    if not C.MONO_JAR_URL:
        return None
    sep = '&' if '?' in C.MONO_JAR_URL else '?'
    return f"{C.MONO_JAR_URL}{sep}a={o['prepay']}&t={urllib.parse.quote('Замовлення ' + o['id'])}"


def payment_msg(o):
    link = pay_link(o)
    base = (f"Дякуємо, замовлення №{o['id']} підтверджено ✅\n\n"
            f"Щоб ми відправили посилку, сплатіть, будь ласка, доставку — {money(o['prepay'])} грн. "
            f"За товар ({money(o['total'])} грн) платите при отриманні у відділенні Нової Пошти — після огляду й примірки.")
    if link:
        return {'text': base + f"\n\nУ коментарі до оплати залиште: Замовлення {o['id']}\nЩойно банк підтвердить оплату — я одразу напишу.",
                'buttons': [[{'text': f"💳 Оплатити доставку {money(o['prepay'])} грн", 'url': link}]]}
    return {'text': base + '\n\nРеквізити для оплати надішле менеджер найближчим часом.'}


# ---------------- дії покупця ----------------

def confirm(o, by='customer'):
    if o['status'] not in ('WAITING_CONFIRMATION', 'WAITING_CHANNEL_LINK', 'NEW', 'NEEDS_MANAGER', 'WAITING_PHONE'):
        return o, False
    o = set_status(o['id'], 'CONFIRMED', by)
    outbox.cancel_pending(o['id'], ['reminder'])
    notify_owner(f"✅ Клієнт підтвердив замовлення {order_line(o)}", dedupe=f"own-confirm:{o['id']}", order_id=o['id'])
    if o['prepay'] > 0 and o['payment_status'] != 'PAID':
        send(o, payment_msg(o), 'payment', dedupe=f"pay:{o['id']}")
        o = set_status(o['id'], 'WAITING_PAYMENT', 'system')
        if C.MONO_JAR_URL:
            notify_owner(f"⏳ Очікується оплата доставки {money(o['prepay'])} грн — замовлення #{o['id']}",
                         dedupe=f"own-waitpay:{o['id']}", order_id=o['id'])
        else:
            notify_owner(f"💳 Замовлення #{o['id']} підтверджено. Банку Monobank не задано — надішліть клієнту реквізити на {money(o['prepay'])} грн.",
                         dedupe=f"own-waitpay:{o['id']}", order_id=o['id'])
    return o, True


def cancel(o, by='customer', reason=None):
    if o['status'] in ('CANCELLED', 'SHIPPED', 'DELIVERED'):
        return o, False
    o = set_status(o['id'], 'CANCELLED', by, reason)
    outbox.cancel_pending(o['id'], ['reminder', 'payment', 'summary'])
    notify_owner(f"❌ Клієнт скасував замовлення {order_line(o)}" + (f"\nПричина: {reason}" if reason else ''),
                 dedupe=f"own-cancel:{o['id']}", order_id=o['id'])
    return o, True


FIELDS = {'size': 'розмір', 'product': 'товар', 'qty': 'кількість', 'name': "ім'я", 'phone': 'телефон',
          'city': 'місто', 'warehouse': 'відділення Нової Пошти'}


def np_check(city, warehouse=None):
    from . import novaposhta
    return novaposhta.validate(city, warehouse)


def propose_change(o, field, value, item_index=0):
    """Перевіряє зміну (наявність, Нова Пошта) і створює запит на підтвердження покупцем. Нічого не змінює сама."""
    if field not in FIELDS:
        return {'ok': False, 'error': f'невідоме поле {field}'}
    if o['status'] in ('SHIPPED', 'DELIVERED', 'CANCELLED'):
        return {'ok': False, 'error': f"замовлення вже у статусі {o['status']} — змінити неможливо, потрібен менеджер"}
    value = str(value).strip()
    idx = int(item_index or 0)
    if field in ('size', 'product', 'qty') and not (0 <= idx < len(o['items'])):
        return {'ok': False, 'error': 'немає такої позиції в замовленні'}
    summary = ''
    if field == 'size':
        it = o['items'][idx]
        p = catalog.find(it.get('slug') or it.get('article'))
        if not p:
            return {'ok': False, 'error': 'товар більше не знайдено в каталозі'}
        if not catalog.has_size(p, value):
            return {'ok': False, 'error': f"розміру {value} немає в наявності", 'available_sizes': p.get('sizes')}
        value = next(s for s in p['sizes'] if catalog.norm_size(s) == catalog.norm_size(value))
        summary = f"розмір «{it['name']}»: {it.get('size') or '—'} → {value}"
    elif field == 'product':
        p = catalog.find(value)
        if not p:
            return {'ok': False, 'error': 'такого товару немає в каталозі; знайдіть його через search_products і передайте slug'}
        summary = f"товар: «{o['items'][idx]['name']}» → «{p['name']}» ({money(p['price'])} грн)"
        size = o['items'][idx].get('size')
        if size and not catalog.has_size(p, size):
            summary += f"; розміру {size} у нового товару немає — уточніть розмір окремою зміною"
        value = p['slug']
    elif field == 'qty':
        if not value.isdigit() or not 1 <= int(value) <= 20:
            return {'ok': False, 'error': 'кількість має бути від 1 до 20'}
        summary = f"кількість «{o['items'][idx]['name']}»: {o['items'][idx]['qty']} → {value}"
    elif field == 'phone':
        p = norm_phone(value)
        if not p:
            return {'ok': False, 'error': 'некоректний номер телефону'}
        value = p
        summary = f"телефон: {show_phone(o.get('phone'))} → {show_phone(p)}"
    elif field == 'name':
        if len(value) < 2:
            return {'ok': False, 'error': "ім'я надто коротке"}
        summary = f"ім'я: {o.get('customer_name')} → {value}"
    elif field == 'city':
        r = np_check(value)
        if r.get('ok') is False:
            return {'ok': False, 'error': r.get('error'), 'suggestions': r.get('suggestions')}
        value = r.get('city') or value
        summary = f"місто: {o.get('city')} → {value} (відділення теж треба буде вказати заново)"
    elif field == 'warehouse':
        r = np_check(o.get('city'), value)
        if r.get('ok') is False:
            return {'ok': False, 'error': r.get('error'), 'suggestions': r.get('suggestions')}
        value = r.get('warehouse') or value
        summary = f"відділення: {o.get('warehouse')} → {value}"
    db.ex("UPDATE pending_changes SET status='superseded' WHERE order_id=? AND status='pending' AND field=? AND COALESCE(item_index,0)=?",
          (o['id'], field, idx))
    cid = db.ex('INSERT INTO pending_changes(order_id,field,item_index,value,summary,created_at) VALUES(?,?,?,?,?,?)',
                (o['id'], field, idx, value, summary, db.now()))
    send(o, {'text': f"Змінюємо {summary}?", 'buttons': [[{'text': '✅ Так, змінити', 'data': f'ay:{cid}'},
                                                          {'text': '↩️ Ні', 'data': f'an:{cid}'}]]}, 'change', dedupe=f'chg:{cid}')
    return {'ok': True, 'pending_change_id': cid, 'summary': summary,
            'note': 'Покупцю надіслано кнопки підтвердження. Зміна збережеться лише після натискання «Так, змінити».'}


def apply_change(cid, by='customer'):
    ch = db.one('SELECT * FROM pending_changes WHERE id=?', (cid,))
    if not ch or ch['status'] != 'pending':
        return None, 'Цю зміну вже оброблено.'
    o = db.order(ch['order_id'])
    if o['status'] in ('SHIPPED', 'DELIVERED', 'CANCELLED'):
        return o, 'Замовлення вже не можна змінити.'
    items, f, v, idx = o['items'], ch['field'], ch['value'], ch['item_index'] or 0
    upd = {}
    if f in ('size', 'product', 'qty'):
        if f == 'size':
            p = catalog.find(items[idx].get('slug') or items[idx].get('article'))
            if not p or not catalog.has_size(p, v):   # повторна перевірка залишків перед збереженням
                db.ex("UPDATE pending_changes SET status='rejected' WHERE id=?", (cid,))
                return o, f'На жаль, розмір {v} щойно закінчився.'
            items[idx]['size'] = v
        elif f == 'product':
            p = catalog.find(v)
            if not p:
                db.ex("UPDATE pending_changes SET status='rejected' WHERE id=?", (cid,))
                return o, 'На жаль, цей товар щойно закінчився.'
            items[idx].update(name=p['name'], article=p.get('art') or p.get('sku'), slug=p['slug'], price=int(p['price']))
            if items[idx].get('size') and not catalog.has_size(p, items[idx]['size']):
                items[idx]['size'] = ''
        elif f == 'qty':
            items[idx]['qty'] = int(v)
        upd['items_json'] = json.dumps(items, ensure_ascii=False)
        upd['total'] = sum(i['price'] * i['qty'] for i in items)
    elif f == 'name':
        upd['customer_name'] = v
    elif f == 'phone':
        upd['phone'] = v
    elif f == 'city':
        upd['city'] = v
        upd['warehouse'] = ''
    elif f == 'warehouse':
        upd['warehouse'] = v
    sets = ', '.join(f'{k}=?' for k in upd)
    db.ex(f'UPDATE orders SET {sets}, updated_at=? WHERE id=?', (*upd.values(), db.now(), o['id']))
    db.ex("UPDATE pending_changes SET status='applied' WHERE id=?", (cid,))
    log_change(o['id'], f, None, v, by, ch['summary'])
    if f == 'phone' and o.get('phone'):
        c_old = db.customer(o['phone']) or {}
        db.ex('INSERT INTO customers(phone,name,tg_chat_id,viber_user_id,viber_subscribed,consent,consent_at,created_at,updated_at) '
              'VALUES(?,?,?,?,?,?,?,?,?) ON CONFLICT(phone) DO NOTHING',
              (v, o.get('customer_name'), o.get('tg_chat_id'), o.get('viber_user_id'), c_old.get('viber_subscribed', 0),
               1, db.now(), db.now(), db.now()))
    icon = '📏' if f == 'size' else '✏️'
    what = 'змінив розмір' if f == 'size' else f"змінив {FIELDS[f]}"
    notify_owner(f"{icon} Клієнт {what}: замовлення #{o['id']}\n{ch['summary']}", dedupe=f'own-chg:{cid}', order_id=o['id'])
    o = db.order(o['id'])
    return o, f"Готово, змінено: {ch['summary']}." + (f"\nНова сума: {money(o['total'])} грн." if 'total' in upd else '')


# ---------------- оплата та доставка ----------------

def mark_paid(o, by, payment_id=None, amount=None):
    if o['payment_status'] == 'PAID':
        return o
    db.ex("UPDATE orders SET payment_status='PAID', updated_at=? WHERE id=?", (db.now(), o['id']))
    log_change(o['id'], 'payment_status', o['payment_status'], 'PAID', by, f'платіж {payment_id or "—"}')
    if o['status'] in ('WAITING_PAYMENT', 'CONFIRMED', 'WAITING_CONFIRMATION', 'NEEDS_MANAGER'):
        o = set_status(o['id'], 'PAID', by)
    o = db.order(o['id'])
    outbox.cancel_pending(o['id'], ['reminder'])
    amt = f'{money(amount / 100)} грн' if amount else f"{money(o['prepay'])} грн"
    send(o, {'text': f"Оплату {amt} за замовлення №{o['id']} отримано ✅ Дякуємо! Готуємо посилку до відправки — номер ТТН надішлю, щойно її передадуть Новій Пошті."},
         'paid', dedupe=f"paid:{o['id']}")
    src = 'підтверджено банком Monobank' if by == 'monobank' else 'позначено вручну в панелі'
    notify_owner(f"💰 Оплата надійшла ({src}): {amt}, замовлення {order_line(o)}\nМожна відправляти.",
                 dedupe=f"own-paid:{o['id']}", order_id=o['id'])
    return o


def set_ttn(o, ttn, by='manager'):
    ttn = re.sub(r'\D', '', str(ttn))
    if not re.fullmatch(r'\d{14}|\d{11}|\d{20}', ttn):
        raise ValueError('ТТН Нової Пошти має 14 цифр')
    if o.get('ttn') == ttn:
        return o
    db.ex("UPDATE orders SET ttn=?, delivery_status='SHIPPED', updated_at=? WHERE id=?", (ttn, db.now(), o['id']))
    log_change(o['id'], 'ttn', o.get('ttn'), ttn, by)
    if o['status'] not in ('DELIVERED', 'CANCELLED'):
        o = set_status(o['id'], 'SHIPPED', by)
    o = db.order(o['id'])
    pay_left = '' if o['total'] <= 0 else f"\nПри отриманні сплатите за товар {money(o['total'])} грн — після огляду й примірки."
    send(o, {'text': f"Ваше замовлення №{o['id']} передано Новій Пошті 🚚\n\nНомер ТТН: {ttn}\nВідділення: {o.get('city') or ''}, {o.get('warehouse') or ''}{pay_left}",
             'buttons': [[{'text': '📦 Відстежити посилку', 'url': f'https://novaposhta.ua/tracking/?cargo_number={ttn}'}]]},
         'ttn', dedupe=f'ttn:{o["id"]}:{ttn}')
    notify_owner(f"🚚 Замовлення #{o['id']} відправлено, ТТН {ttn}" + ('' if peer_of(o)[0] else ' (клієнт не підключив месенджер — ТТН у SMS від НП)'),
                 dedupe=f"own-ttn:{o['id']}:{ttn}", order_id=o['id'])
    return o


def handoff(o, reason, by='ai'):
    if o['status'] in db.FINAL:
        return o
    prev = o['status']
    o = set_status(o['id'], 'NEEDS_MANAGER', by, reason)
    db.ex('UPDATE orders SET ai_enabled=0 WHERE id=?', (o['id'],))
    if prev != 'NEEDS_MANAGER':
        notify_owner(f"🙋 Потрібен менеджер: замовлення {order_line(o)}\nПричина: {reason}\nДіалог — у панелі AI-менеджера.",
                     dedupe=f"own-handoff:{o['id']}:{db.now() // 3600}", order_id=o['id'])
    return db.order(o['id'])
