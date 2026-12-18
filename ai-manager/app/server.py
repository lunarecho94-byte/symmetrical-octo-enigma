"""HTTP-сервер AI-менеджера URBAN: вебхуки Telegram / Viber / Monobank, прийом замовлень із сайту, API та панель."""
import hashlib
import hmac
import json
import os
import queue
import re
import secrets
import threading
import time
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from . import bot, catalog, channels, db, orders, outbox, parser, payments, scheduler
from .config import C

ADMIN_HTML = os.path.join(os.path.dirname(__file__), 'admin.html')
_secret = (C.ADMIN_SECRET or secrets.token_hex(32)).encode()
_hits = {}
_hits_lock = threading.Lock()
INBOX = queue.Queue()


def rate(key, limit, window):
    t = time.time()
    with _hits_lock:
        arr = [x for x in _hits.get(key, []) if x > t - window]
        ok = len(arr) < limit
        if ok:
            arr.append(t)
        _hits[key] = arr
        if len(_hits) > 20000:
            _hits.clear()
    return ok


def sign(exp):
    return hmac.new(_secret, str(exp).encode(), hashlib.sha256).hexdigest()


# ---------------- обробка вхідних подій у фоні (вебхук відповідає миттєво) ----------------

def inbox_worker(stop):
    while not stop.is_set():
        try:
            ev = INBOX.get(timeout=1)
        except queue.Empty:
            continue
        try:
            bot.handle(ev)
        except Exception as e:
            db.log_error(f"bot:{ev.get('channel')}", f'{type(e).__name__}: {e}\n{traceback.format_exc()[-800:]}')


def tg_event(upd):
    if 'callback_query' in upd:
        cq = upd['callback_query']
        msg = cq.get('message') or {}
        chat = (msg.get('chat') or {}).get('id') or cq['from']['id']
        channels.tg_answer_callback(cq['id'])
        channels.tg_remove_buttons(chat, msg.get('message_id'))
        return {'channel': 'telegram', 'peer': chat, 'name': cq['from'].get('first_name'), 'button': cq.get('data', ''),
                'message_id': msg.get('message_id')}
    m = upd.get('message')
    if not m or (m.get('chat') or {}).get('type') != 'private':
        return None
    ev = {'channel': 'telegram', 'peer': m['chat']['id'], 'name': (m.get('from') or {}).get('first_name')}
    if m.get('contact'):
        ev['contact'] = m['contact'].get('phone_number')
        ev['contact_own'] = m['contact'].get('user_id') == (m.get('from') or {}).get('id')
        return ev
    text = m.get('text') or m.get('caption') or ''
    if text.startswith('/start'):
        ev['start'] = text[6:].strip()
        return ev
    if not text:
        text = '[покупець надіслав вкладення без тексту]'
    ev['text'] = text[:2000]
    return ev


BUTTON_RE = re.compile(r'^(c|e|x|xy|xn|ay|an|ef):[A-Za-z0-9_-]+(?::\w+)?$')


def viber_event(e):
    """Повертає (event для черги або None, тіло відповіді Viber або None)."""
    kind = e.get('event')
    if kind == 'webhook':
        return None, None
    if kind == 'conversation_started':
        user = e.get('user') or {}
        uid, token = user.get('id'), e.get('context') or ''
        bot.upsert_peer('viber', uid, user.get('name'))
        if token:
            o, err = orders.consume_token(token, 'viber', uid)
            if o and not err:
                o = orders.bind(o, 'viber', uid, user.get('name'))
                if o['status'] in ('WAITING_CHANNEL_LINK', 'NEW'):
                    orders.set_status(o['id'], 'WAITING_CONFIRMATION', 'customer', 'покупець відкрив Viber-бота')
                return None, channels.viber_welcome(orders.summary_msg(o))
        return None, channels.viber_welcome({'text': bot.WELCOME})
    if kind == 'subscribed':
        uid = (e.get('user') or {}).get('id')
        db.ex('UPDATE customers SET viber_subscribed=1, unsubscribed=0, updated_at=? WHERE viber_user_id=?', (db.now(), uid))
        return None, None
    if kind == 'unsubscribed':
        db.ex('UPDATE customers SET viber_subscribed=0, updated_at=? WHERE viber_user_id=?', (db.now(), e.get('user_id')))
        return None, None
    if kind == 'failed':
        db.log_error('viber', f"не доставлено: {e.get('desc')}")
        return None, None
    if kind != 'message':
        return None, None
    s, m = e.get('sender') or {}, e.get('message') or {}
    uid = s.get('id')
    db.ex('UPDATE customers SET viber_subscribed=1 WHERE viber_user_id=?', (uid,))   # написав боту = підписаний
    ev = {'channel': 'viber', 'peer': uid, 'name': s.get('name')}
    if m.get('type') == 'contact':
        ev['contact'] = (m.get('contact') or {}).get('phone_number')
        ev['contact_own'] = True
        return ev, None
    text = (m.get('text') or '').strip()
    if BUTTON_RE.match(text):
        ev['button'] = text
    else:
        ev['text'] = text[:2000] or '[вкладення без тексту]'
    return ev, None


# ---------------- HTTP ----------------

class H(BaseHTTPRequestHandler):
    server_version = 'urban-ai'
    protocol_version = 'HTTP/1.1'

    def log_message(self, fmt, *args):
        path = re.sub(r'/api/mono/webhook/[^ ]+', '/api/mono/webhook/***', str(args[0]) if args else '')
        print(f'[http] {self.address_string()} {path} {args[1] if len(args) > 1 else ""}', flush=True)

    def ip(self):
        return (self.headers.get('X-Forwarded-For') or self.client_address[0]).split(',')[0].strip()

    def body(self, limit=64 * 1024):
        n = int(self.headers.get('Content-Length') or 0)
        if n > limit:
            raise ValueError('завеликий запит')
        return self.rfile.read(n) if n else b''

    def json_body(self, raw=None):
        raw = self.body() if raw is None else raw
        try:
            return json.loads(raw.decode('utf-8') or '{}')
        except Exception:
            raise ValueError('некоректний JSON')

    def send(self, code, obj=None, ctype='application/json; charset=utf-8', headers=None):
        b = obj if isinstance(obj, bytes) else json.dumps(obj if obj is not None else {}, ensure_ascii=False).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(b)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(b)

    def cors(self):
        return {'Access-Control-Allow-Origin': C.SITE_URL, 'Access-Control-Allow-Methods': 'POST, OPTIONS',
                'Access-Control-Allow-Headers': 'Content-Type', 'Vary': 'Origin'}

    def is_admin(self):
        if not C.ADMIN_PASSWORD:
            return False
        a = self.headers.get('Authorization', '')
        if a.startswith('Bearer ') and hmac.compare_digest(a[7:].encode(), C.ADMIN_PASSWORD.encode()):
            return True
        m = re.search(r'(?:^|;\s*)ua=(\d+)\.([0-9a-f]{64})', self.headers.get('Cookie', ''))
        return bool(m and int(m.group(1)) > time.time() and hmac.compare_digest(m.group(2), sign(m.group(1))))

    # --- маршрути ---
    def do_OPTIONS(self):
        self.send(204, b'', headers=self.cors())

    def do_GET(self):
        try:
            u = urlparse(self.path)
            p, qs = u.path, {k: v[0] for k, v in parse_qs(u.query).items()}
            if p in ('/', '/health'):
                return self.send(200, {'ok': True, 'service': 'urban-ai-manager'})
            if p == '/admin' or p == '/admin/':
                return self.send(200, open(ADMIN_HTML, 'rb').read(), 'text/html; charset=utf-8',
                                 {'X-Frame-Options': 'DENY', 'Referrer-Policy': 'no-referrer'})
            if p.startswith('/api/mono/webhook/'):
                ok = C.MONO_WEBHOOK_SECRET and hmac.compare_digest(p.rsplit('/', 1)[-1], C.MONO_WEBHOOK_SECRET)
                return self.send(200 if ok else 404, {'ok': bool(ok)})
            if not p.startswith('/api/ai/'):
                return self.send(404, {'error': 'not found'})
            if not self.is_admin():
                return self.send(401, {'error': 'потрібен вхід'})
            return self.admin_get(p, qs)
        except Exception as e:
            db.log_error('http-get', f'{e}')
            return self.send(500, {'error': 'внутрішня помилка'})

    def do_POST(self):
        try:
            u = urlparse(self.path)
            p = u.path
            if p == '/api/telegram/webhook':
                return self.telegram()
            if p == '/api/viber/webhook':
                return self.viber()
            if p.startswith('/api/mono/webhook/'):
                ok = C.MONO_WEBHOOK_SECRET and hmac.compare_digest(p.rsplit('/', 1)[-1], C.MONO_WEBHOOK_SECRET)
                self.body()
                if ok:
                    payments.on_webhook(None)
                return self.send(200 if ok else 404, {'ok': bool(ok)})
            if p == '/api/ai/process-order':
                return self.process_order()
            if p == '/api/admin/login':
                return self.login()
            if p == '/api/admin/logout':
                return self.send(200, {'ok': True}, headers={'Set-Cookie': 'ua=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Strict'})
            if not p.startswith('/api/ai/'):
                return self.send(404, {'error': 'not found'})
            if not self.is_admin():
                return self.send(401, {'error': 'потрібен вхід'})
            return self.admin_post(p, self.json_body())
        except ValueError as e:
            return self.send(400, {'error': str(e)})
        except Exception as e:
            db.log_error('http-post', f'{type(e).__name__}: {e}\n{traceback.format_exc()[-800:]}')
            return self.send(500, {'error': 'внутрішня помилка'})

    # --- вебхуки ---
    def telegram(self):
        raw = self.body(512 * 1024)
        if not C.TELEGRAM_WEBHOOK_SECRET or not hmac.compare_digest(
                self.headers.get('X-Telegram-Bot-Api-Secret-Token', '').encode(), C.TELEGRAM_WEBHOOK_SECRET.encode()):
            return self.send(401, {'ok': False})
        upd = self.json_body(raw)
        if db.seen_event('telegram', upd.get('update_id')):
            return self.send(200, {'ok': True, 'duplicate': True})
        ev = tg_event(upd)
        if ev:
            INBOX.put(ev)
        return self.send(200, {'ok': True})

    def viber(self):
        raw = self.body(512 * 1024)
        if not C.viber_on():
            return self.send(503, {'ok': False, 'error': 'Viber вимкнено'})
        if not channels.viber_signature_ok(raw, self.headers.get('X-Viber-Content-Signature', '')):
            return self.send(401, {'ok': False})
        e = self.json_body(raw)
        eid = e.get('message_token')
        if eid and e.get('event') in ('message', 'conversation_started', 'subscribed', 'unsubscribed') and \
                db.seen_event('viber', f"{e.get('event')}:{eid}"):
            return self.send(200, {'ok': True, 'duplicate': True})
        ev, resp = viber_event(e)
        if ev:
            INBOX.put(ev)
        return self.send(200, resp or {'ok': True})

    # --- замовлення з сайту ---
    def process_order(self):
        if not rate(f'po:{self.ip()}', 20, 600):
            return self.send(429, {'ok': False, 'error': 'забагато запитів'}, headers=self.cors())
        data = self.json_body()
        if data.get('text'):
            if not self.is_admin():
                return self.send(401, {'error': 'текстові сповіщення приймаються лише з панелі'})
            data = parser.parse(data['text'])
            source = 'telegram'
        else:
            if data.get('website'):          # пастка для ботів (приховане поле форми)
                return self.send(200, {'ok': True}, headers=self.cors())
            source = 'site'
        o, created = orders.create(data, source, self.ip())
        links = {}
        if created:
            o, links = orders.start(o)
        elif o['status'] == 'WAITING_CHANNEL_LINK':
            links = orders.make_tokens(o['id'])
        res = {'ok': True, 'order_id': o['id'], 'status': o['status'], 'duplicate': not created,
               'contacted_via': o.get('channel') if o['status'] == 'WAITING_CONFIRMATION' else None, 'links': links}
        return self.send(200, res, headers=self.cors())

    def login(self):
        if not rate(f'login:{self.ip()}', 6, 900):
            return self.send(429, {'error': 'забагато спроб, зачекайте 15 хвилин'})
        d = self.json_body()
        if not C.ADMIN_PASSWORD or not hmac.compare_digest(str(d.get('password', '')).encode(), C.ADMIN_PASSWORD.encode()):
            time.sleep(1)
            return self.send(401, {'error': 'невірний пароль'})
        exp = int(time.time()) + 14 * 86400
        return self.send(200, {'ok': True}, headers={'Set-Cookie': f'ua={exp}.{sign(exp)}; Path=/; Max-Age={14 * 86400}; HttpOnly; Secure; SameSite=Strict'})

    # --- адмін API ---
    def admin_get(self, p, qs):
        if p == '/api/ai/orders':
            where, args = [], []
            if qs.get('status'):
                where.append('status=?')
                args.append(qs['status'])
            if qs.get('q'):
                where.append('(id LIKE ? OR phone LIKE ? OR customer_name LIKE ? OR ttn LIKE ?)')
                like = f"%{qs['q'].strip()}%"
                digits = re.sub(r'\D', '', qs['q']) or '@@'
                args += [like, f'%{digits}%', like, like]
            sql = 'SELECT * FROM orders' + (' WHERE ' + ' AND '.join(where) if where else '') + ' ORDER BY created_at DESC LIMIT 300'
            rows = db.q(sql, args)
            for r in rows:
                r['items'] = json.loads(r.pop('items_json'))
                c = db.customer(r['phone']) or {}
                r['customer'] = {k: c.get(k) for k in ('tg_chat_id', 'viber_user_id', 'viber_subscribed', 'unsubscribed', 'auto_off', 'consent')}
            return self.send(200, {'orders': rows})
        if p == '/api/ai/conversations':
            if qs.get('order_id'):
                o = db.order(qs['order_id'])
                if not o:
                    return self.send(404, {'error': 'немає замовлення'})
                ch, peer = orders.peer_of(o)
                msgs = db.q('SELECT * FROM messages WHERE order_id=? OR (channel=? AND peer=?) ORDER BY id LIMIT 500',
                            (o['id'], ch or '-', str(peer or '-')))
                log = db.q('SELECT * FROM status_log WHERE order_id=? ORDER BY id', (o['id'],))
                out = db.q('SELECT id,channel,kind,status,attempts,last_error,created_at,sent_at FROM outbox WHERE order_id=? ORDER BY id', (o['id'],))
                return self.send(200, {'messages': msgs, 'log': log, 'outbox': out})
            rows = db.q('SELECT channel, peer, MAX(id) AS last_id, COUNT(*) AS n, MAX(created_at) AS last_at FROM messages '
                        "WHERE channel IN ('telegram','viber') GROUP BY channel, peer ORDER BY last_at DESC LIMIT 200")
            for r in rows:
                pr = bot.peer_row(r['channel'], r['peer']) or {}
                r.update(name=pr.get('name'), phone=pr.get('phone'))
            return self.send(200, {'conversations': rows})
        if p == '/api/ai/errors':
            return self.send(200, {'errors': db.q('SELECT * FROM errors ORDER BY id DESC LIMIT 200')})
        if p == '/api/ai/payments':
            return self.send(200, {'payments': db.q('SELECT * FROM payments ORDER BY time DESC LIMIT 200')})
        if p == '/api/ai/status':
            return self.send(200, status())
        return self.send(404, {'error': 'not found'})

    def admin_post(self, p, d):
        def need_order():
            o = db.order(str(d.get('order_id', '')))
            if not o:
                raise ValueError('замовлення не знайдено')
            return o
        if p == '/api/ai/orders/confirm':
            o, done = orders.confirm(need_order(), 'manager')
            return self.send(200, {'ok': done, 'order': o})
        if p == '/api/ai/orders/cancel':
            o = need_order()
            o, done = orders.cancel(o, 'manager', d.get('reason'))
            if done and d.get('notify_customer'):
                orders.send(o, {'text': f"Замовлення №{o['id']} скасовано." + (f" {d['reason']}" if d.get('reason') else '')}, 'cancelled', dedupe=f"cancelled:{o['id']}", role='manager')
            return self.send(200, {'ok': done, 'order': o})
        if p == '/api/ai/orders/update':
            o = need_order()
            if 'status' in d:
                if d['status'] not in db.STATUSES:
                    raise ValueError('невідомий статус')
                o = orders.set_status(o['id'], d['status'], 'manager', d.get('note'))
                if d['status'] == 'NEEDS_MANAGER':
                    db.ex('UPDATE orders SET ai_enabled=0 WHERE id=?', (o['id'],))
            if d.get('ttn'):
                o = orders.set_ttn(o, d['ttn'], 'manager')
            if d.get('paid'):
                if d.get('payment_id'):
                    o = payments.assign(d['payment_id'], o['id'])
                else:
                    o = orders.mark_paid(o, 'manager')
            if 'ai_enabled' in d:
                db.ex('UPDATE orders SET ai_enabled=? WHERE id=?', (1 if d['ai_enabled'] else 0, o['id']))
                orders.log_change(o['id'], 'ai_enabled', None, d['ai_enabled'], 'manager')
            if 'auto_off' in d and o.get('phone'):
                db.ex('UPDATE customers SET auto_off=? WHERE phone=?', (1 if d['auto_off'] else 0, o['phone']))
                orders.log_change(o['id'], 'auto_off', None, d['auto_off'], 'manager')
            if d.get('handoff'):
                o = orders.handoff(o, d.get('note') or 'передано вручну', 'manager')
            if d.get('message'):
                if not orders.send(o, {'text': str(d['message'])[:3500]}, 'manager', role='manager'):
                    raise ValueError('клієнт не підключив жоден месенджер — надіслати неможливо')
            if d.get('resend_summary'):
                orders.send_summary(o, again=True)
            return self.send(200, {'ok': True, 'order': db.order(o['id'])})
        if p == '/api/ai/chat':
            # тестовий діалог з Claude без месенджера (нічого не надсилається покупцям)
            from . import ai
            peer = f"test-{d.get('order_id') or 'none'}"
            o = db.order(d['order_id']) if d.get('order_id') else None
            db.ex("INSERT INTO messages(order_id,channel,peer,direction,role,text,created_at) VALUES(?,?,?,?,?,?,?)",
                  (None, 'test', peer, 'in', 'customer', str(d.get('message', ''))[:2000], db.now()))
            if not C.ai_on():
                return self.send(200, {'ok': False, 'error': 'ANTHROPIC_API_KEY не задано'})
            ctx = ai.Ctx('test', peer, o)
            ans = ai.reply(ctx)
            db.ex("INSERT INTO messages(order_id,channel,peer,direction,role,text,created_at) VALUES(?,?,?,?,?,?,?)",
                  (None, 'test', peer, 'out', 'ai', ans or '', db.now()))
            return self.send(200, {'ok': True, 'reply': ans, 'actions': ctx.actions})
        if p == '/api/ai/settings':
            if 'ai_enabled' in d:
                db.set_setting('ai_enabled', '1' if d['ai_enabled'] else '0')
            return self.send(200, status())
        if p == '/api/ai/setup-webhooks':
            res = {}
            for name, fn in (('telegram', channels.tg_set_webhook), ('viber', channels.viber_set_webhook), ('monobank', payments.set_webhook)):
                try:
                    res[name] = fn()
                except Exception as e:
                    res[name] = {'ok': False, 'error': str(e)}
            return self.send(200, res)
        if p == '/api/ai/payments/assign':
            return self.send(200, {'ok': True, 'order': payments.assign(d.get('payment_id'), d.get('order_id'))})
        return self.send(404, {'error': 'not found'})


def status():
    pend = db.one("SELECT COUNT(*) n FROM outbox WHERE status='pending'")['n']
    return {'ai_enabled': db.get_setting('ai_enabled') == '1',
            'integrations': {'claude': C.ai_on(), 'claude_model': C.ANTHROPIC_MODEL, 'telegram': C.telegram_on(),
                             'telegram_bot': C.TELEGRAM_BOT_USERNAME or None, 'viber': C.viber_on(), 'monobank': C.mono_on(),
                             'mono_jar_link': bool(C.MONO_JAR_URL), 'owner_notifications': C.owner_on(),
                             'nova_poshta_key': bool(C.NP_API_KEY), 'public_url': C.PUBLIC_URL or None},
            'catalog': catalog.status(), 'outbox_pending': pend,
            'mono_last_ok': db.get_setting('mono_last_ok'), 'statuses': db.STATUSES}


def run():
    db.init()
    stop = threading.Event()
    if C.WORKERS:
        catalog.refresh(True)
        outbox.start(stop)
        scheduler.start(stop)
        threading.Thread(target=inbox_worker, args=(stop,), daemon=True, name='inbox').start()
    srv = ThreadingHTTPServer(('0.0.0.0', C.PORT), H)
    srv.daemon_threads = True
    print(f'[urban-ai] слухаю порт {C.PORT}; telegram={C.telegram_on()} viber={C.viber_on()} claude={C.ai_on()} mono={C.mono_on()}', flush=True)
    try:
        srv.serve_forever()
    finally:
        stop.set()


if __name__ == '__main__':
    run()
