#!/usr/bin/env python3
"""URBAN -> McRich: передає замовлення з сайту в CRM McRich (22.12.2026).

Працює в тому ж контейнері, що й Caddy, на 127.0.0.1:8091. Caddy пересилає сюди POST /api/crm/order.
Ключ McRich — лише в змінній Railway MCRICH_API_KEY (репозиторій публічний, у код не вписувати).
Без ключа сервіс відповідає «not configured», а сайт і Telegram працюють як раніше.

Що робить:
1. Приймає замовлення з кошика чи «Купити в 1 клік» (JSON).
2. Для кожної позиції знаходить товар у McRich за номером товару MyDrop / артикулом і розмір (variantId).
3. Створює замовлення orders.create (source=site, externalRef = номер UG-…; повтор не дублює).
4. Якщо щось не вдалося — шле власнику в Telegram коротке попередження (змінні TG_BOT_TOKEN, TG_CHAT_ID).
Лише стандартна бібліотека Python.
"""
import json, os, re, sys, time, uuid, threading, urllib.request, urllib.error, urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

API_URL = os.environ.get('MCRICH_API_URL', '').rstrip('/')  # задано — беремо його; порожньо — міст сам знаходить адресу API на mcrich.app
API_KEY = os.environ.get('MCRICH_API_KEY', '').strip()
TG_TOKEN = os.environ.get('TG_BOT_TOKEN', '').strip()
TG_CHAT = os.environ.get('TG_CHAT_ID', '').strip()
PORT = int(os.environ.get('CRM_PORT', '8091'))
NS = uuid.UUID('6f2b1c1e-5a3d-4e8b-9c55-1d2a7e0b4f11')  # для requestKey з номера замовлення
UUID_RE = re.compile(r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$')


def log(*a):
    print(time.strftime('%Y-%m-%d %H:%M:%S'), *a, flush=True)


# ---------------- McRich API ----------------
class ApiError(Exception):
    def __init__(self, msg, code=''):
        super().__init__(msg); self.code = code


# Як саме звертатися до API McRich (адреса й заголовок ключа). Документації в доступі не було, тож якщо
# MCRICH_API_URL не задано, міст пробує кілька поширених варіантів лише на домені mcrich.app безпечним читанням
# (products.search) і запамʼятовує перший, що відповів «ok». Вибраний варіант пише в журнал (без ключа).
CANDIDATES = [
    ('path', 'https://mcrich.app/api/v1', 'bearer'),
    ('path', 'https://mcrich.app/api', 'bearer'),
    ('rpc', 'https://mcrich.app/api/rpc', 'bearer'),
    ('jsonrpc', 'https://mcrich.app/api/v1', 'bearer'),
    ('jsonrpc', 'https://mcrich.app/api', 'bearer'),
    ('path', 'https://mcrich.app/api/v1', 'xkey'),
    ('path', 'https://mcrich.app/api', 'xkey'),
    ('rpc', 'https://mcrich.app/api/rpc', 'xkey'),
    ('slash', 'https://mcrich.app/api/v1', 'bearer'),
    ('slash', 'https://mcrich.app/api', 'bearer'),
    ('path', 'https://mcrich.app/api/site', 'bearer'),
    ('path', 'https://mcrich.app/api/public', 'bearer'),
    ('path', 'https://mcrich.app/api/trpc', 'bearer'),
    ('mcp', 'https://mcrich.app/api/mcp', 'bearer'),
    ('mcp', 'https://mcrich.app/mcp', 'bearer'),
    ('jsonrpc', 'https://mcrich.app/api/', 'bearer'),
]
DOC_URLS = ['https://mcrich.app/api', 'https://mcrich.app/api/', 'https://mcrich.app/api/v1', 'https://mcrich.app/api/docs',
            'https://mcrich.app/api/openapi.json', 'https://mcrich.app/docs/api', 'https://mcrich.app/developers', 'https://mcrich.app/llms.txt']
_mode = None
_mode_fail = 0.0
_mode_lock = threading.Lock()


def _http(url, payload, auth, timeout):
    body = json.dumps(payload, ensure_ascii=False).encode('utf-8')
    h = {'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': 'urban-site/1.0'}
    if auth == 'bearer':
        h['Authorization'] = f'Bearer {API_KEY}'
    else:
        h['X-API-Key'] = API_KEY
    req = urllib.request.Request(url, data=body, method='POST', headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8', 'replace')
    except Exception as e:
        raise ApiError(f'мережа: {e.__class__.__name__}', 'network')


def _raw_call(mode, method, params, timeout):
    style, base, auth = mode
    if style == 'path':
        return _http(f'{base}/{method}', params, auth, timeout)
    if style == 'slash':
        return _http(f'{base}/' + method.replace('.', '/'), params, auth, timeout)
    if style == 'mcp':
        return _http(base, {'jsonrpc': '2.0', 'id': 1, 'method': 'tools/call', 'params': {'name': method, 'arguments': params}}, auth, timeout)
    if style == 'rpc':
        return _http(base, {'method': method, 'params': params}, auth, timeout)
    return _http(base, {'jsonrpc': '2.0', 'id': 1, 'method': method, 'params': params}, auth, timeout)


def _parse(status, raw):
    try:
        j = json.loads(raw)
    except ValueError:
        raise ApiError(f'HTTP {status}, відповідь не JSON', f'http_{status}')
    if isinstance(j, dict) and 'jsonrpc' in j:
        if 'error' in j:
            e = j['error'] or {}
            raise ApiError(e.get('message') or 'помилка', str((e.get('data') or {}).get('code') if isinstance(e.get('data'), dict) else '') or str(e.get('code') or 'error'))
        j = j.get('result')
        if isinstance(j, dict) and 'content' in j:  # MCP tools/call
            if j.get('structuredContent') is not None:
                j = j['structuredContent']
            else:
                txt = ''.join(c.get('text', '') for c in j.get('content') or [] if isinstance(c, dict))
                m = re.search(r'\{.*\}', txt, re.S)
                try:
                    j = json.loads(m.group(0)) if m else {'kind': 'error', 'message': txt[:200]}
                except ValueError:
                    j = {'kind': 'error', 'message': txt[:200]}
    if isinstance(j, dict) and j.get('kind') == 'ok':
        return j.get('value')
    if isinstance(j, dict) and j.get('kind') in ('error', 'held'):
        raise ApiError(j.get('message') or 'помилка', j.get('code') or j.get('kind'))
    if isinstance(j, dict) and j.get('error'):
        e = j['error']
        raise ApiError(e.get('message') if isinstance(e, dict) else str(e), (e.get('code') if isinstance(e, dict) else '') or f'http_{status}')
    if status >= 400:
        raise ApiError(f'HTTP {status}', f'http_{status}')
    return j.get('result', j.get('value', j)) if isinstance(j, dict) else j


def _discover():
    global _mode, _mode_fail
    with _mode_lock:
        if _mode:
            return _mode
        if time.time() - _mode_fail < 600:
            raise ApiError('API McRich недоступне (повторна спроба пізніше)', 'no_api_mode')
        if API_URL:
            _mode = ('path', API_URL, os.environ.get('MCRICH_AUTH', 'bearer'))
            return _mode
        tried = []
        for m in CANDIDATES:
            try:
                st, raw = _raw_call(m, 'products.search', {'q': 'куртка'}, 15)
                val = _parse(st, raw)
                if isinstance(val, (list, dict)):
                    _mode = m
                    log('api mode found:', m[0], m[1], m[2])
                    return _mode
                tried.append(f'{m[0]} {m[1]} {m[2]}: unexpected')
            except ApiError as e:
                tried.append(f'{m[0]} {m[1]} {m[2]}: {e.code} {str(e)[:80]}')
        _mode_fail = time.time()
        log('api mode NOT found; tried:', ' | '.join(tried))
        for u in DOC_URLS:  # підказки для налаштування: що відповідають сторінки API (без ключа)
            try:
                req = urllib.request.Request(u, headers={'Accept': 'application/json, text/plain, */*', 'User-Agent': 'urban-site/1.0'})
                with urllib.request.urlopen(req, timeout=10) as r:
                    log('doc', u, r.status, r.geturl(), r.read(600).decode('utf-8', 'replace').replace('\n', ' ')[:600])
            except urllib.error.HTTPError as e:
                log('doc', u, e.code, e.headers.get('Location', ''), e.read(300).decode('utf-8', 'replace').replace('\n', ' ')[:300])
            except Exception as e:
                log('doc', u, 'err', e.__class__.__name__)
        raise ApiError('не вдалося зʼєднатися з API McRich (адреса API невідома)', 'no_api_mode')


def call(method, params, timeout=20):
    """Виклик методу McRich (напр. orders.create) з ключем сайту. Повертає value або кидає ApiError."""
    mode = _discover()
    st, raw = _raw_call(mode, method, params, timeout)
    return _parse(st, raw)


# ---------------- пошук розміру ----------------
_SZ = {'XXS': '2XS', 'XXL': '2XL', 'XXXL': '3XL', 'XXXXL': '4XL', 'XXXXXL': '5XL', '2X': '2XL', '3X': '3XL'}
_ONE = {'ONESIZE', 'ONE', 'UNI', 'UNIVERSAL', 'УНІВЕРСАЛЬНИЙ', 'УНИВЕРСАЛЬНЫЙ', 'ЄДИНИЙ', 'ОДИНРОЗМІР', 'OS', 'UNISIZE', 'БЕЗРОЗМІРУ', '—', '-'}


def norm_size(s):
    s = re.sub(r'\s+', '', str(s or '')).upper().replace('–', '-').replace('—', '-')
    s = s.replace('Р.', '').replace('РОЗМІР', '').replace('РАЗМЕР', '')
    if s in _ONE or s == '':
        return 'ONE'
    return _SZ.get(s, s)


_cache = {}  # code -> (time, [product dict])
_cache_lock = threading.Lock()


def find_products(code):
    """Товари McRich, у яких артикул моделі (sku) точно дорівнює code. Кеш на 10 хвилин."""
    code = str(code or '').strip()
    if len(code) < 2:
        return []
    with _cache_lock:
        hit = _cache.get(code)
        if hit and time.time() - hit[0] < 600:
            return hit[1]
    found = call('products.search', {'q': code}) or []
    if isinstance(found, dict):
        found = found.get('items') or found.get('value') or []
    exact = [p for p in found if str(p.get('sku') or '').strip().lower() == code.lower()]
    full = []
    for p in exact[:4]:
        g = call('products.get', {'id': p['id']})
        if g:
            full.append(g)
    with _cache_lock:
        _cache[code] = (time.time(), full)
    return full


def pick_variant(products, size):
    """variantId потрібного розміру: спершу точний розмір у наявності, потім будь-який точний, потім єдиний розмір товару."""
    want = norm_size(size)
    exact_in, exact_any, single = None, None, None
    for g in products:
        sizes = ((g.get('content') or {}).get('sizes')) or []
        for s in sizes:
            if norm_size(s.get('size')) == want:
                if (s.get('onHand') or 0) > 0 and not exact_in:
                    exact_in = s.get('variantId')
                if not exact_any:
                    exact_any = s.get('variantId')
        if len(sizes) == 1 and not single:
            single = sizes[0].get('variantId')
    if exact_in or exact_any:
        return exact_in or exact_any
    if want == 'ONE' and single:
        return single
    return None


def mydrop_id_from_k(k):
    """Поле k товару сайту = base64 перевернутого посилання на товар у MyDrop (…/p/<номер>)."""
    import base64
    try:
        url = base64.b64decode(str(k or '')).decode('utf-8')[::-1]
    except Exception:
        return ''
    m = re.search(r'/p/(\d+)', url)
    return m.group(1) if m else ''


def resolve_item(it):
    codes = []
    if not it.get('mydrop_id') and it.get('k'):
        it = dict(it, mydrop_id=mydrop_id_from_k(it.get('k')))
    for c in (it.get('mydrop_id'), it.get('sku'), it.get('art')):
        c = str(c or '').strip()
        if c and c not in codes:
            codes.append(c)
        m = re.search(r'-(\d{5,})$', c)  # «look2057-5626246» -> номер товару MyDrop
        if m and m.group(1) not in codes:
            codes.append(m.group(1))
    seen_product = False
    for c in codes:
        prods = find_products(c)
        if not prods:
            continue
        seen_product = True
        v = pick_variant(prods, it.get('size'))
        if v:
            return v, None
    if seen_product:
        return None, f'розміру «{it.get("size") or "—"}» немає в McRich'
    return None, 'товару немає в каталозі McRich'


# ---------------- замовлення ----------------
def clean(s, n):
    return re.sub(r'\s+', ' ', str(s or '')).strip()[:n]


def phone_e164(p):
    d = re.sub(r'\D', '', str(p or ''))
    if d.startswith('0') and len(d) == 10:
        d = '38' + d
    if len(d) == 12 and d.startswith('380'):
        return '+' + d
    return ''


def build_order(o, test=False):
    """Готує параметри orders.create. Повертає (params, problems)."""
    oid = clean(o.get('order_id'), 40)
    if not re.match(r'^UG-\d{4,12}$', oid):
        raise ValueError('bad order_id')
    phone = phone_e164(o.get('phone'))
    name = clean(o.get('name'), 120)
    if not phone or len(name) < 2:
        raise ValueError('bad customer')
    raw_items = o.get('items') or []
    if not isinstance(raw_items, list) or not 1 <= len(raw_items) <= 20:
        raise ValueError('bad items')
    items, problems, total = [], [], 0
    for it in raw_items:
        qty = int(it.get('qty') or 0); price = int(round(float(it.get('price') or 0)))
        if not 1 <= qty <= 20 or not 1 <= price <= 200000:
            raise ValueError('bad item')
        v, why = resolve_item(it)
        label = f'{clean(it.get("name"), 80)} (арт. {clean(it.get("art") or it.get("sku"), 40)}, розмір {clean(it.get("size"), 20) or "—"})'
        if not v:
            problems.append(f'{label}: {why}'); continue
        items.append({'variantId': v, 'quantity': qty, 'price': price * 100})
        total += price * qty
    city, wh = clean(o.get('city'), 200), clean(o.get('warehouse'), 400)
    cref, wref = str(o.get('city_ref') or '').lower(), str(o.get('warehouse_ref') or '').lower()
    if UUID_RE.match(cref) and UUID_RE.match(wref):
        delivery = {'method': 'np_warehouse', 'cityRef': cref, 'cityName': city, 'warehouseRef': wref, 'warehouseName': wh}
    else:
        delivery = {'method': 'other', 'carrier': 'Нова Пошта', 'cityName': city, 'warehouseName': wh}
    note = [f'Замовлення з сайту urbangrid.com.ua, {oid}.',
            'Оплата: передоплата за доставку 150 грн (ще не оплачена, реквізити надсилає менеджер), за товар — накладений платіж.']
    if o.get('no_call'):
        note.append('Можна не телефонувати — відправити без дзвінка.')
    if o.get('comment'):
        note.append('Коментар покупця: ' + clean(o.get('comment'), 300))
    utm = clean(o.get('utm'), 300)
    if utm:
        note.append('UTM: ' + utm)
    params = {
        'source': 'site', 'externalRef': oid,
        'requestKey': str(uuid.uuid5(NS, oid)),
        'customer': {'name': name, 'phone': phone},
        'items': items, 'delivery': delivery,
        'payment': {'prepaid': 0, 'cod': total * 100},
        'note': ' '.join(note)[:1000],
    }
    if test:
        params['test'] = True
    return params, problems


def tg_alert(text):
    if not (TG_TOKEN and TG_CHAT):
        return
    try:
        data = urllib.parse.urlencode({'chat_id': TG_CHAT, 'text': text[:3500], 'disable_web_page_preview': 'true'}).encode()
        urllib.request.urlopen(f'https://api.telegram.org/bot{TG_TOKEN}/sendMessage', data=data, timeout=15).read()
    except Exception as e:
        log('tg alert failed', e.__class__.__name__)


def process(o, test=False):
    oid = clean(o.get('order_id'), 40)
    try:
        params, problems = build_order(o, test)
    except ApiError as e:
        log('resolve failed', oid, e.code, e)
        if not test:
            tg_alert(f'⚠️ Замовлення {oid} з сайту не потрапило в McRich: не вдалося перевірити товари ({e}). Внесіть його в McRich вручну.')
        return {'ok': False, 'error': 'crm_unavailable'}
    if problems:
        log('items not found', oid, problems)
        if not test:
            tg_alert(f'⚠️ Замовлення {oid} з сайту не потрапило в McRich — не знайдено:\n' + '\n'.join('• ' + p for p in problems) + '\nВнесіть його в McRich вручну.')
        return {'ok': False, 'error': 'items_not_found', 'problems': problems if test else None}
    last = None
    for attempt in range(2):
        try:
            res = call('orders.create', params, timeout=25)
            log('created' if not test else 'test ok', oid, json.dumps(res, ensure_ascii=False)[:300])
            return {'ok': True, 'test': test, 'result': res if test else None}
        except ApiError as e:
            last = e
            if e.code not in ('network', 'http_502', 'http_503', 'http_504'):
                break
            time.sleep(2)
    log('create failed', oid, last.code, last)
    if not test:
        tg_alert(f'⚠️ Замовлення {oid} з сайту не потрапило в McRich: {last}. Внесіть його в McRich вручну.')
    return {'ok': False, 'error': last.code or 'create_failed', 'message': str(last) if test else None}


# ---------------- захист від спаму ----------------
_hits, _hits_lock = {}, threading.Lock()


def allowed(ip, limit=8, window=600):
    now = time.time()
    with _hits_lock:
        q = [t for t in _hits.get(ip, []) if now - t < window]
        g = [t for t in _hits.get('*', []) if now - t < 3600]
        if len(q) >= limit or len(g) >= 300:
            _hits[ip] = q; return False
        q.append(now); g.append(now); _hits[ip] = q; _hits['*'] = g
        return True


class H(BaseHTTPRequestHandler):
    server_version = 'urban-crm'

    def _send(self, code, obj):
        b = json.dumps({k: v for k, v in obj.items() if v is not None}, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(b)))
        self.end_headers(); self.wfile.write(b)

    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path.split('?')[0] == '/api/crm/health':
            return self._send(200, {'ok': True, 'configured': bool(API_KEY)})
        self._send(404, {'ok': False})

    def do_POST(self):
        if self.path.split('?')[0] != '/api/crm/order':
            return self._send(404, {'ok': False})
        n = int(self.headers.get('Content-Length') or 0)
        if n <= 0 or n > 16384:
            return self._send(413, {'ok': False})
        try:
            o = json.loads(self.rfile.read(n).decode('utf-8'))
            assert isinstance(o, dict)
        except Exception:
            return self._send(400, {'ok': False, 'error': 'bad_json'})
        if o.get('website'):  # пастка для ботів
            return self._send(200, {'ok': True})
        if not API_KEY:
            return self._send(503, {'ok': False, 'error': 'not_configured'})
        ip = (self.headers.get('X-Forwarded-For') or self.client_address[0]).split(',')[-1].strip()  # останній — той, що дописав край Railway
        if not allowed(ip):
            return self._send(429, {'ok': False, 'error': 'rate_limited'})
        test = o.get('test') is True
        try:
            build_order(dict(o, items=[{'qty': 1, 'price': 1}]))  # швидка перевірка полів без звернень до CRM
        except ValueError as e:
            return self._send(400, {'ok': False, 'error': str(e)})
        except ApiError:
            pass
        if test:  # пробне: перевірки McRich без запису, відповідь одразу
            return self._send(200, process(o, test=True))
        threading.Thread(target=process, args=(o,), daemon=True).start()  # покупець не чекає CRM
        self._send(202, {'ok': True, 'queued': True})


def selftest():
    """Після запуску: перевіряє ключ і пошук на першому товарі сайту пробним замовленням (test: true — нічого не записує)."""
    if not API_KEY:
        log('selftest: MCRICH_API_KEY not set — bridge idle'); return
    try:
        s = open(os.path.join(os.environ.get('SITE_ROOT', '/srv'), 'assets/products.js'), encoding='utf-8').read()
        m = re.search(r'window\.PRODUCTS\s*=\s*(\[.*?\]);\s*$', s, re.S | re.M)
        prods = json.loads(m.group(1)) if m else []
    except Exception as e:
        log('selftest: no products.js', e.__class__.__name__); return
    ok = 0
    for p in prods[:3]:
        if not p.get('sizes'):
            continue
        o = {'order_id': 'UG-000000', 'name': 'Перевірка Звʼязку', 'phone': '+380670000000', 'city': 'Київ',
             'warehouse': 'Відділення №1', 'items': [{'sku': p.get('sku'), 'art': p.get('art'), 'k': p.get('k'),
             'name': p.get('name'), 'size': p['sizes'][0], 'qty': 1, 'price': p.get('price') or 1}]}
        r = process(o, test=True)
        log('selftest', p.get('sku'), p['sizes'][0], json.dumps(r, ensure_ascii=False)[:400])
        ok += bool(r.get('ok'))
    log(f'selftest done: {ok} ok')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'selftest':
        selftest(); sys.exit(0)
    srv = ThreadingHTTPServer(('127.0.0.1', PORT), H)
    log(f'mcrich bridge on 127.0.0.1:{PORT}, api={API_URL or "auto"}, key={"set" if API_KEY else "missing"}')
    if os.environ.get('CRM_SELFTEST', '1') == '1':
        threading.Thread(target=selftest, daemon=True).start()
    srv.serve_forever()
