# -*- coding: utf-8 -*-
"""Панель керування каталогом URBAN (локально, на компʼютері власника).

  python3 tools/panel/server.py   → http://127.0.0.1:8787

Працює з тими самими даними, що й сайт (tools/data/*), і тими самими інструментами:
urban.py (база, приховування, ціни), site_sync.py (перевірка, фото, публікація, перевірка живого сайту).
Зміни в панелі спершу збираються локально; кнопка «Оновити сайт» збирає сторінки й відправляє їх на urbangrid.com.ua.
Папка tools у сайт не потрапляє (.dockerignore), тож панель і дані не видно в інтернеті.
"""
import json, os, re, subprocess, sys, threading, time
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TOOLS = os.path.join(ROOT, 'tools')
DATA = os.path.join(TOOLS, 'data')
IMG = os.path.join(ROOT, 'assets', 'img')
HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(DATA, 'panel_log.jsonl')
BASES = os.path.expanduser('~/urban-backups/mydrop-bases')
PORT = int(os.environ.get('PORT', 8787))
LOCK = os.path.join(ROOT, '.catalog.lock')  # спільний з автооновленням: не запускати збірку двічі одночасно
sys.path.insert(0, TOOLS)
import brands as BR
import import_mydrop as IM

EVIDENCE = {'invoice': "Накладна офіційного дистриб'ютора", 'certificate': 'Сертифікат / авторизаційний лист бренду',
            'brand': 'Підтвердження від бренду', 'other': 'Інший документ'}
lock = threading.Lock()
job = {'running': False, 'title': '', 'log': [], 'result': None, 'started': None}


def load(name, default):
    p = os.path.join(DATA, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default


def dump(name, obj):
    p = os.path.join(DATA, name); tmp = p + '.tmp'
    json.dump(obj, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.replace(tmp, p)


def log(action, ids=(), **kw):
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(json.dumps({'at': time.strftime('%Y-%m-%d %H:%M:%S'), 'action': action, 'ids': list(ids), **kw}, ensure_ascii=False) + '\n')


def run(*args, timeout=900):
    r = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, timeout=timeout)
    return r.returncode, (r.stdout + ('\n' + r.stderr if r.stderr.strip() else '')).strip()


def site_products():
    code, out = run('-c', 'import json,sys;sys.path.insert(0,"tools");from catalog import P,MARKUP;'
                    'print(json.dumps({"markup":MARKUP,"P":[{k:p.get(k) for k in ("id","sku","name","supplier","brand","origin","hidden","price","sizes","slug","cat")} for p in P]},ensure_ascii=False))')
    if code: raise RuntimeError(out)
    return json.loads(out.splitlines()[-1])


def pending_changes():
    out = subprocess.run(['git', 'status', '--porcelain'], cwd=ROOT, capture_output=True, text=True).stdout
    return [l[3:] for l in out.splitlines() if l.strip() and 'panel_log' not in l]


def data():
    db = load('mydrop_db.json', {'items': {}, 'updated': None})
    proofs = {p['mydrop_id']: p for p in load('brand_proofs.json', {'proofs': []})['proofs']}
    review = load('brand_review.json', {'items': {}})['items']
    over = load('overrides.json', {'items': {}})['items']
    stock = load('stock.json', {'items': {}})['items']
    sp = site_products(); markup = sp['markup']
    site = {p['id']: p for p in sp['P']}
    nimg = {}
    for f in os.listdir(IMG):
        m = re.match(r'w-(\d+)-(\d+)\.webp$', f)
        if m: nimg[int(m.group(1))] = max(nimg.get(int(m.group(1)), 0), int(m.group(2)))
    sku_count = {}
    for r in db['items'].values():
        if r['sku']: k = (r['supplier'], r['sku'].lower()); sku_count[k] = sku_count.get(k, 0) + 1
    items = []
    for r in db['items'].values():
        if r['group'] != 'brand' and r['status'] not in ('ready', 'published'): continue
        pid = r['id']; s = site.get(pid); pr = proofs.get(pid); rv = review.get(str(pid), {})
        st = 'confirmed' if pr and pr.get('brand') == r.get('brand') else 'rejected' if rv.get('status') == 'rejected' else 'pending'
        items.append({'id': pid, 'group': r['group'], 'brand': r.get('brand'), 'brandName': BR.name(r.get('brand')) if r.get('brand') else '',
                      'supplier': r['supplier'], 'title': r['title'], 'sku': r['sku'], 'drop': r['drop'], 'rrp': r['rrp'],
                      'sizes': r['sizes'], 'stock': r['stock'], 'always': r['always'], 'photos': r['photos'], 'kind': r.get('kind'),
                      'cat': r.get('mydrop_category') or [], 'dbStatus': r['status'], 'replica': r['status'] == 'replica',
                      'review': st if r['group'] == 'brand' else None, 'proof': pr, 'note': rv.get('note', ''),
                      'onSite': bool(s), 'hidden': s.get('hidden') if s else None, 'price': s['price'] if s else (r['drop'] or 0) + markup,
                      'ownPrice': (over.get(str(pid)) or {}).get('price'), 'siteImgs': nimg.get(pid, 0),
                      'skuDup': sku_count.get((r['supplier'], (r['sku'] or '').lower()), 0) > 1, 'slug': s.get('slug') if s else None,
                      'fits': not IM.SKIP.search(r['title']) and bool(IM.category(r['title'], r.get('mydrop_category') or []))})
    seen = {i['id'] for i in items}
    for p in sp['P']:  # товари сайту, яких уже немає в базі постачальника (закінчились) або з ручного каталогу
        if p['id'] in seen: continue
        st = stock.get(str(p['id']))
        items.append({'id': p['id'], 'group': 'brand' if p.get('brand') else 'unbranded', 'brand': p.get('brand'),
                      'brandName': BR.name(p.get('brand')) if p.get('brand') else '', 'supplier': p.get('supplier') or '—',
                      'title': p['name'], 'sku': p.get('sku'), 'drop': (st or {}).get('drop'), 'rrp': None, 'sizes': p.get('sizes') or [],
                      'stock': 0 if st and not st['in_stock'] else None, 'always': False, 'photos': [], 'kind': None, 'cat': [],
                      'dbStatus': 'gone' if st and not st['in_stock'] else 'manual', 'replica': False, 'review': None, 'proof': None, 'note': '',
                      'onSite': True, 'hidden': p.get('hidden'), 'price': p['price'], 'ownPrice': (over.get(str(p['id'])) or {}).get('price'),
                      'siteImgs': nimg.get(p['id'], 0), 'skuDup': False, 'slug': p.get('slug'), 'fits': True})
    return {'updated': db.get('updated'), 'markup': markup, 'evidence': EVIDENCE, 'items': items,
            'pending': pending_changes(), 'job': {k: job[k] for k in ('running', 'title')}}


def ids_of(body):
    return [int(i) for i in body.get('ids', []) if str(i).isdigit()]


def set_review(ids, status, ev, note):
    db = load('mydrop_db.json', {'items': {}})['items']
    pf = load('brand_proofs.json', {'proofs': []}); rv = load('brand_review.json', {'_опис': 'Рішення панелі щодо брендових товарів без підтвердження (відхилено + примітка).', 'items': {}})
    recs = [db.get(str(i)) for i in ids]
    if any(r is None or r['group'] != 'brand' for r in recs):
        return 400, {'error': 'Статус перевірки змінюється лише для брендових товарів з бази MyDrop'}
    today = time.strftime('%Y-%m-%d')
    if status == 'confirmed':
        ev = ev or {}
        if ev.get('type') not in EVIDENCE or len((ev.get('ref') or '').strip()) < 3:
            return 400, {'error': 'Для підтвердження потрібен документ: тип і номер/опис'}
        bad = [r['id'] for r in recs if r['status'] == 'replica']
        if bad:
            return 400, {'error': f'{len(bad)} тов.: постачальник сам пише, що це копія — підтвердити неможливо', 'blocked': bad}
        proof = f"{EVIDENCE[ev['type']]}: {ev['ref'].strip()[:300]}"
        pf['proofs'] = [p for p in pf['proofs'] if p['mydrop_id'] not in ids] + [
            {'mydrop_id': r['id'], 'brand': r['brand'], 'supplier': r['supplier'], 'proof': proof, 'checked': today, 'note': (note or '')[:300]} for r in recs]
        for i in ids: rv['items'].pop(str(i), None)
    else:
        pf['proofs'] = [p for p in pf['proofs'] if p['mydrop_id'] not in ids]  # зняте підтвердження → товар ховається з сайту при наступному оновленні
        for i in ids:
            if status == 'rejected': rv['items'][str(i)] = {'status': 'rejected', 'note': (note or '')[:300], 'at': today}
            else: rv['items'].pop(str(i), None)
    dump('brand_proofs.json', pf); dump('brand_review.json', rv)
    log('review', ids, status=status, evidence=ev if status == 'confirmed' else None, note=note)
    return 200, {'ok': True, 'changed': len(ids)}


def set_hidden(ids, hidden, reason):
    o = load('overrides.json', {'_опис': 'Ручні зміни каталогу: hidden — сховати з каталогу (сторінка лишається), price — власна ціна.', 'items': {}})
    for i in ids:
        e = o['items'].setdefault(str(i), {})
        if hidden: e['hidden'] = reason or 'сховано власником'; e.pop('force_show', None)
        else: e.pop('hidden', None); e['force_show'] = True
    dump('overrides.json', o); log('hide' if hidden else 'show', ids, reason=reason)
    return 200, {'ok': True, 'changed': len(ids)}


def set_price(ids, price):
    o = load('overrides.json', {'items': {}})
    if price is not None:
        try: price = int(price)
        except (TypeError, ValueError): return 400, {'error': 'Ціна має бути числом'}
        if price < 50 or price > 200000: return 400, {'error': 'Неправдоподібна ціна'}
    for i in ids:
        e = o['items'].setdefault(str(i), {})
        if price is None: e.pop('price', None)
        else: e['price'] = price
    dump('overrides.json', o); log('price', ids, price=price)
    return 200, {'ok': True, 'changed': len(ids)}


def set_markup(m):
    try: m = int(m)
    except (TypeError, ValueError): return 400, {'error': 'Націнка має бути числом'}
    if not 0 <= m <= 10000: return 400, {'error': 'Націнка від 0 до 10000 грн'}
    s = load('settings.json', {}); s['markup'] = m; dump('settings.json', s); log('markup', markup=m)
    return 200, {'ok': True, 'markup': m}


def start_job(title, fn):
    with lock:
        if job['running']: return 409, {'error': f"Уже виконується: {job['title']}"}
        if os.path.exists(LOCK) and time.time() - os.path.getmtime(LOCK) < 1800:
            return 409, {'error': 'Зараз іде автооновлення каталогу — спробуйте за кілька хвилин'}
        job.update(running=True, title=title, log=[], result=None, started=time.strftime('%H:%M:%S'))

    def go():
        open(LOCK, 'w').write('panel')
        try:
            job['result'] = fn(job['log'].append)
        except Exception as e:
            job['log'].append(f'Помилка: {e}'); job['result'] = {'ok': False}
        finally:
            job['running'] = False
            try: os.remove(LOCK)
            except FileNotFoundError: pass
    threading.Thread(target=go, daemon=True).start()
    return 200, {'ok': True}


def job_publish(ids):
    def fn(say):
        say(f'Перевірка й підготовка {len(ids)} тов.: фото з MyDrop → 1000×1000…')
        code, out = run('tools/site_sync.py', 'prepare', *map(str, ids), timeout=3600)
        res = json.loads(out[out.index('{\n'):]) if '{\n' in out else {'published': [], 'refused': {}}
        say(f"Додано до каталогу: {len(res['published'])}. Відмовлено: {len(res['refused'])}.")
        for i, why in list(res['refused'].items())[:50]: say(f'  {i}: ' + '; '.join(why))
        log('prepare', res['published'], refused=res['refused'])
        if res['published']: say('Щоб товари зʼявились на сайті, натисніть «Оновити сайт».')
        return {'ok': True, **res}
    return fn


def job_deploy(message):
    def fn(say):
        say('Збираю сторінки, відправляю у 5 репозиторіїв і чекаю, поки оновиться urbangrid.com.ua (до 6 хв)…')
        code, out = run('tools/site_sync.py', 'deploy', message, timeout=1200)
        res = json.loads(out[out.index('{\n'):]) if '{\n' in out else {'ok': False, 'log': [out[-2000:]]}
        for l in res.get('log', []): say(l)
        recent = [i for e in read_log(200) if e['action'] == 'prepare' for i in e['ids']]
        if res.get('ok') and recent:
            code, out = run('tools/site_sync.py', 'verify', *map(str, recent[:20]))
            if '{\n' in out:
                v = json.loads(out[out.index('{\n'):])
                for i, r in v.items():
                    say(f"  {i}: {'є на сайті, сторінка ' + str(r['page']) + ', ' + str(r['price']) + ' грн, ' + r['url'] if r['in_catalog'] else 'на сайті немає (сховано або ще не оновилось)'}")
        log('deploy', version=res.get('version'), ok=res.get('ok'))
        return res
    return fn


def job_base(path):
    def fn(say):
        say('Оновлюю базу постачальників: наявність, розміри, закупівельні ціни…')
        code, out = run('tools/urban.py', 'base', path, timeout=1200)
        for l in out.splitlines()[-12:]: say(l)
        log('base', file=os.path.basename(path), ok=code == 0)
        if code == 0: say('Готово. Ціни перераховано (закупівля + націнка), відсутні товари буде сховано. Натисніть «Оновити сайт».')
        return {'ok': code == 0}
    return fn


def read_log(n=300):
    if not os.path.exists(LOG): return []
    return [json.loads(l) for l in open(LOG, encoding='utf-8').read().splitlines()[-n:]][::-1]


class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def send(self, code, body, ctype='application/json; charset=utf-8', cache='no-store'):
        b = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code); self.send_header('Content-Type', ctype); self.send_header('Content-Length', str(len(b)))
        self.send_header('Cache-Control', cache); self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        p = self.path.split('?')[0]
        if p in ('/', '/index.html'):
            return self.send(200, open(os.path.join(HERE, 'index.html'), 'rb').read(), 'text/html; charset=utf-8')
        m = re.match(r'^/img/(w-\d+-\d+\.webp)$', p)
        if m and os.path.exists(os.path.join(IMG, m.group(1))):
            return self.send(200, open(os.path.join(IMG, m.group(1)), 'rb').read(), 'image/webp', 'max-age=3600')
        if p == '/api/data':
            try: return self.send(200, data())
            except Exception as e: return self.send(500, {'error': str(e)})
        if p == '/api/job': return self.send(200, job)
        if p == '/api/log': return self.send(200, read_log())
        self.send(404, {'error': 'not found'})

    def do_POST(self):
        if self.headers.get('Origin') not in (None, f'http://127.0.0.1:{PORT}', f'http://localhost:{PORT}'):
            return self.send(403, {'error': 'forbidden'})
        n = int(self.headers.get('Content-Length') or 0)
        raw = self.rfile.read(n)
        p = self.path
        if p == '/api/base':  # завантаження нового файлу mydrop-base.json з панелі
            try:
                j = json.loads(raw); assert isinstance(j.get('items'), list) and j['items']
            except Exception:
                return self.send(400, {'error': 'Це не файл бази MyDrop (mydrop-base.json)'})
            os.makedirs(BASES, exist_ok=True)
            path = os.path.join(BASES, f"mydrop-base-{time.strftime('%Y%m%d-%H%M%S')}.json")
            open(path, 'wb').write(raw)
            return self.send(*start_job('Оновлення залишків і цін', job_base(path)))
        try: b = json.loads(raw or b'{}')
        except ValueError: return self.send(400, {'error': 'bad json'})
        if job['running'] and p != '/api/markup':
            return self.send(409, {'error': f"Зачекайте: виконується «{job['title']}»"})
        if p == '/api/review': return self.send(*set_review(ids_of(b), b.get('status'), b.get('evidence'), b.get('note', '')))
        if p == '/api/hide': return self.send(*set_hidden(ids_of(b), bool(b.get('hidden')), b.get('reason', '')))
        if p == '/api/price': return self.send(*set_price(ids_of(b), b.get('price')))
        if p == '/api/markup': return self.send(*set_markup(b.get('markup')))
        if p == '/api/publish':
            ids = ids_of(b)
            if not ids: return self.send(400, {'error': 'Не вибрано товарів'})
            if len(ids) > 300: return self.send(400, {'error': 'За один раз — до 300 товарів'})
            return self.send(*start_job(f'Публікація {len(ids)} тов.', job_publish(ids)))
        if p == '/api/deploy':
            return self.send(*start_job('Оновлення сайту', job_deploy((b.get('message') or 'Оновлення каталогу з панелі керування')[:200])))
        self.send(404, {'error': 'not found'})


if __name__ == '__main__':
    print(f'Панель URBAN: http://127.0.0.1:{PORT}')
    ThreadingHTTPServer(('127.0.0.1', PORT), H).serve_forever()
