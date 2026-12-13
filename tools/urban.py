# -*- coding: utf-8 -*-
"""Пульт керування каталогом URBAN: база товарів MyDrop, бренди, масовий імпорт, оновлення залишків.

Звичайний цикл оновлення каталогу (усе робить помічник, власнику нічого запускати не треба):
  1. У браузері в кабінеті MyDrop (сторінка з адресою https://backend.mydrop.com.ua/...) вставити tools/mydrop_export.js
     і виконати URBAN_BASE()  → файл mydrop-base.json (усі товари постачальників у наявності).
  2. python3 tools/urban.py base mydrop-base.json
       → tools/data/mydrop_db.json   — база всіх товарів у наявності з групою і статусом;
       → tools/data/stock.json       — свіжі розміри й закупівельні ціни для товарів, що вже на сайті;
       → tools/reports/*.csv         — таблиця по 14 брендах і список неперевірених брендових товарів.
  3. python3 tools/urban.py batch --limit 150
       → tools/data/photo_batch.json — черга на фото: спершу підтверджені оригінали, потім нові небрендові.
     У браузері: URBAN_PHOTOS(<вміст photo_batch.json>, {name: 'urban-photos-N.zip'})
  4. python3 tools/urban.py publish urban-photos-N.zip   → товари з фото додаються в tools/data/imported.json
  5. python3 tools/build.py hn20261017-vXX               → сторінки, products.js, sitemap, фід.

Керування окремими товарами (працює і для старих 248 товарів):
  python3 tools/urban.py hide <id> [причина]      — сховати з каталогу (сторінка лишається, товар не видаляється)
  python3 tools/urban.py show <id>                — повернути в каталог
  python3 tools/urban.py price <id> <грн>         — власна ціна замість «дроп + 500»
  python3 tools/urban.py confirm <id> "<документ>" [постачальник]
                                                  — записати підтвердження оригінальності → товар піде в автопублікацію
  python3 tools/urban.py status                   — короткий стан каталогу і бази

Правила (рішення власника 12–13.12.2026): ціна = дроп + 500 грн; брендовий товар публікується лише з підтвердженням
оригінальності (tools/data/brand_proofs.json); копії з чужими логотипами та замасковані бренди не публікуються.
"""
import csv, datetime, io, json, os, re, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brands as BR
import import_mydrop as IM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'tools', 'data')
REPORTS = os.path.join(ROOT, 'tools', 'reports')
IMG = os.path.join(ROOT, 'assets', 'img')
MARKUP = IM.MARKUP
PHOTO_URL = 'https://backend.mydrop.com.ua/vendor/products/uploads/'
TODAY = datetime.date.today().isoformat()

# Брендові товари, у описах яких постачальник сам пише, що це копія (перевірено 13.12.2026)
REPLICA_IDS = {5215746, 5215756, 5403053, 5404841, 5404847, 5427729}

SHOES = re.compile(r'кросівк|кросовк|черевик|ботинк|шльопан|сліпон|кеди|чоботи|уггі|угги|сандал|мокасин', re.I)
ACCS = re.compile(r'шкарпет|носки|сумк|рюкзак|барсетк|бананк|кепк|бейсболк|шапк|шарф|рукавич|панам|ремін|гаманец', re.I)

def load(name, default):
    p = os.path.join(DATA, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default

def dump(name, obj, indent=1):
    json.dump(obj, open(os.path.join(DATA, name), 'w', encoding='utf-8'), ensure_ascii=False, indent=indent)

def kind(title):
    return 'взуття' if SHOES.search(title) else 'аксесуари' if ACCS.search(title) else 'одяг'

def vendor_short(v):
    v = v or ''
    for k in ('General Clothes', 'Ro&Go', 'R.A drop', 'She_dropShop', 'Friday drop', 'DuoMarket', 'Brand4Men'):
        if v.lower().startswith(k.lower()): return k
    return v.split('|')[0].strip()

SIZE_JUNK = re.compile(r'\(.*?\)|нюанс|уцінк|брак|мін\b', re.I)
def clean_size(s):
    s = re.sub(r'\s+', ' ', SIZE_JUNK.sub('', s or '')).strip(' -,;')
    if not s: return s
    if re.fullmatch(r'(?i)standa?r[dt]|one\s*size|універсальн\S*|єдиний', s): return 'Універсальний'
    n = norm_size(s)
    if n and re.fullmatch(r'\d{2,3}-\d{2,3}', n): n = n.replace('-', '–')
    return n if n else re.sub(r'\s*[-–]\s*', '–', s).replace('М', 'M').replace('С', 'S')

def sizes_of(x):
    out = []
    for t, n in x.get('s', []):
        c = clean_size(t)
        if IM.DEFECT.search(t or ''): continue  # розмір з приміткою «брак / нюанс / уцінка» не продаємо як звичайний
        if c and c not in out and ((n or 0) > 0 or x.get('aw')): out.append(c)
    return out

def _excluded():
    import catalog
    return set(getattr(catalog, '_EXCLUDE', set()))
EXCLUDED = set()

def published_ids():
    from catalog import P
    return {p['id']: p for p in P}

# ------------------------------------------------------------------ base
def cmd_base(path):
    raw = json.load(open(path, encoding='utf-8'))
    items = raw['items']
    proofs = {p['mydrop_id']: p for p in load('brand_proofs.json', {'proofs': []})['proofs']}
    pub = published_ids()
    EXCLUDED.update(_excluded())
    db = {}
    for x in items:
        t = x['t'] or ''
        b = x.get('b')
        if not b:
            b, other = BR.detect(t)
        else:
            other = False
        rec = {'id': x['id'], 'vid': x['vid'], 'supplier': vendor_short(x['v']), 'title': IM.clean(t), 'sku': (x.get('sku') or '').strip(),
               'drop': x.get('dp'), 'rrp': x.get('rrp'), 'sizes': sizes_of(x), 'stock': sum(max(0, n or 0) for _, n in x.get('s', [])),
               'always': bool(x.get('aw')), 'photos': x.get('imgs') or ([x['img']] if x.get('img') else []), 'kind': kind(t),
               'mydrop_category': x.get('cat') or []}
        if b:
            rec['group'] = 'brand'; rec['brand'] = b
            pr = proofs.get(x['id'])
            if pr and pr.get('brand') == b:
                rec['status'] = 'published' if x['id'] in pub else 'confirmed'
                rec['proof'] = pr.get('proof')
            elif x['id'] in REPLICA_IDS or BR.replica_declared(t):
                rec['status'] = 'replica'
            else:
                rec['status'] = 'unconfirmed'
        else:
            rec['group'] = 'unbranded'
            if x['id'] in pub: rec['status'] = 'published'
            elif other or BR.disguised(t) or x['id'] in EXCLUDED: rec['status'] = 'foreign_logo'
            elif IM.SKIP.search(t) or not IM.category(t, rec['mydrop_category']): rec['status'] = 'not_for_shop'
            elif rec['drop'] in (None, 0): rec['status'] = 'no_price'
            else: rec['status'] = 'ready'
        db[str(x['id'])] = rec
    dump('mydrop_db.json', {'updated': TODAY, 'source': 'MyDrop, усі постачальники, лише в наявності',
                            'statuses': STATUS_NAMES, 'items': db}, indent=None)
    # залишки та ціни для товарів на сайті
    stock = {}
    for pid in pub:
        r = db.get(str(pid))
        stock[str(pid)] = {'in_stock': bool(r), 'sizes': r['sizes'] if r else [], 'drop': r['drop'] if r else None}
    dump('stock.json', {'updated': TODAY, 'items': stock})
    reports(db)
    cmd_status()

STATUS_NAMES = {
    'published': 'вже на сайті', 'confirmed': 'оригінал підтверджено — чекає фото й публікації',
    'unconfirmed': 'бренд без підтвердження оригінальності — не публікується', 'replica': 'постачальник сам пише, що це копія — не публікується',
    'ready': 'без бренду — готовий до публікації', 'foreign_logo': 'чужий бренд/логотип або персонаж — не публікується',
    'not_for_shop': 'не наш асортимент (взуття, білизна, літо тощо)', 'no_price': 'постачальник не вказав ціну'}

# ------------------------------------------------------------------ reports
def money(v): return '' if v is None else f'{int(v)}'

SIZE_ORDER = ['XXS', 'XS', 'S', 'M', 'L', 'XL', 'XXL', '2XL', '3XL', 'XXXL', '4XL', '5XL', '6XL']
SIZE_RX = re.compile(r'^(\d{0,1}X{0,4}[SML]|\d{2,3}(-\d{2,3})?|[SML]-\d?X{0,3}[SML]|\d?X{1,4}L-\d?X{1,4}L|ONE ?SIZE|ЄДИНИЙ)$')
CYR = str.maketrans({'С': 'S', 'М': 'M', 'Л': 'L', 'Х': 'X', 'Ь': '', 'с': 'S', 'м': 'M', 'л': 'L', 'х': 'X'})
def norm_size(s):
    u = s.upper().replace(' ', '').translate(CYR)
    u = {'XXL': '2XL', 'XXXL': '3XL', 'XXXXL': '4XL'}.get(u, u)
    return u if SIZE_RX.match(u) else None

def sort_sizes(ss):
    ss = [n for n in (norm_size(s) for s in ss) if n]
    def k(s):
        u = s.upper().replace(' ', '')
        if u in SIZE_ORDER: return (0, SIZE_ORDER.index(u), u)
        m = re.match(r'(\d+)', u)
        return (1, int(m.group(1)), u) if m else (2, 0, u)
    return sorted(set(ss), key=k)

def reports(db):
    os.makedirs(REPORTS, exist_ok=True)
    br = [r for r in db.values() if r['group'] == 'brand']
    rows = []
    for slug, (name, _) in BR.BRANDS.items():
        it = [r for r in br if r['brand'] == slug]
        drops = [r['drop'] for r in it if r['drop']]
        sup = {}
        for r in it: sup[r['supplier']] = sup.get(r['supplier'], 0) + 1
        st = {s: sum(1 for r in it if r['status'] == s) for s in ('published', 'confirmed', 'unconfirmed', 'replica')}
        sizes = sort_sizes(s for r in it if r['kind'] != 'взуття' for s in r['sizes'] if len(s) <= 6)
        shoe = sort_sizes(s for r in it if r['kind'] == 'взуття' for s in r['sizes'] if len(s) <= 6)
        status = ('опубліковано ' + str(st['published']) + '; ' if st['published'] else '') + \
                 (f"підтверджено {st['confirmed']}; " if st['confirmed'] else '') + \
                 f"не підтверджено {st['unconfirmed']}" + (f"; копія за описом постачальника {st['replica']}" if st['replica'] else '')
        rows.append([name, len(it), sum(1 for r in it if r['kind'] == 'одяг'), sum(1 for r in it if r['kind'] == 'взуття'),
                     sum(1 for r in it if r['kind'] == 'аксесуари'),
                     ', '.join(f'{k} {v}' for k, v in sorted(sup.items(), key=lambda a: -a[1])),
                     money(min(drops)) if drops else '', money(max(drops)) if drops else '',
                     money(sum(drops) / len(drops)) if drops else '',
                     ' '.join(sizes), ' '.join(shoe), status, st['published']])
    head = ['Бренд', 'Товарів у наявності', 'Одяг', 'Взуття', 'Аксесуари', 'Постачальники (кількість)',
            'Закупівля від, грн', 'Закупівля до, грн', 'Закупівля в середньому, грн', 'Розміри одягу', 'Розміри взуття',
            'Статус перевірки', 'На сайті']
    with open(os.path.join(REPORTS, 'brands_summary.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f); w.writerow(head); w.writerows(rows)
    det = []
    for r in sorted(br, key=lambda r: (r['brand'], r['supplier'], r['title'])):
        det.append([r['id'], BR.name(r['brand']), r['kind'], r['supplier'], r['sku'], r['title'], money(r['drop']),
                    money(r['drop'] + MARKUP) if r['drop'] else '', money(r['rrp']), ', '.join(r['sizes']), r['stock'] if not r['always'] else 'завжди',
                    STATUS_NAMES[r['status']], ' '.join(PHOTO_URL + p for p in r['photos'][:6]),
                    f"https://mydrop.com.ua/dropshipper/products?search={r['id']}"])
    with open(os.path.join(REPORTS, 'brands_items.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['ID MyDrop', 'Бренд', 'Тип', 'Постачальник', 'Артикул', 'Назва', 'Закупівля (дроп), грн', 'Ціна на сайті (дроп + 500), грн',
                    'РРЦ постачальника, грн', 'Розміри в наявності', 'Залишок, шт', 'Статус', 'Фото', 'Посилання MyDrop'])
        w.writerows(det)
    return rows

# ------------------------------------------------------------------ batch
def cmd_batch(limit=150, per_design=1):
    db = load('mydrop_db.json', {'items': {}})['items']
    have = {int(f.split('-')[1]) for f in os.listdir(IMG) if f.startswith('w-')}
    pub = published_ids()
    first = [r for r in db.values() if r['status'] == 'confirmed' and r['kind'] == 'одяг']
    ready = [r for r in db.values() if r['status'] == 'ready' and r['id'] not in pub]
    # різноманіття: не більше per_design кольорів одного дизайну (назва без кольору після коми)
    seen, pick = {}, []
    ready.sort(key=lambda r: (r['supplier'] == 'Ro&Go', -(r['stock'] or 0)))
    for r in ready:
        key = re.sub(r',\s*[^,]+$', '', r['title'].lower()).strip()
        if seen.get(key, 0) >= per_design: continue
        seen[key] = seen.get(key, 0) + 1; pick.append(r)
    queue = [[r['id'], r['vid']] for r in first + pick if r['id'] not in have][:limit]
    dump('photo_batch.json', queue, indent=None)
    print(f'У черзі на фото: {len(queue)} (підтверджених оригіналів: {sum(1 for r in first if r["id"] not in have)}, '
          f'усього небрендових кандидатів: {len(pick)})')

# ------------------------------------------------------------------ publish
def cmd_publish(zpath):
    z = zipfile.ZipFile(zpath)
    details = {d['id']: d for d in json.loads(z.read('details.json'))} if 'details.json' in z.namelist() else {}
    db = load('mydrop_db.json', {'items': {}})['items']
    proofs = {p['mydrop_id']: p for p in load('brand_proofs.json', {'proofs': []})['proofs']}
    from PIL import Image
    got = {}
    for n in z.namelist():
        m = re.match(r'(\d+)-(\d+)\.webp$', os.path.basename(n))
        if not m: continue
        data = z.read(n)
        if Image.open(io.BytesIO(data)).size != (1000, 1000): print('пропущено фото не 1000×1000:', n); continue
        open(os.path.join(IMG, f'w-{m.group(1)}-{m.group(2)}.webp'), 'wb').write(data)
        got[int(m.group(1))] = got.get(int(m.group(1)), 0) + 1
    imp = load('imported.json', {'products': []}); ids = {p['id'] for p in imp['products']} | set(published_ids())
    added, refused = 0, []
    for pid in got:
        if pid in ids: continue
        d, r = details.get(pid), db.get(str(pid))
        if not d or not r: refused.append((pid, 'немає даних товару')); continue
        text = f"{d['title']} {d.get('description','')}"
        b, other = BR.detect(text)
        pr = proofs.get(pid)
        if b and not (pr and pr.get('brand') == b): refused.append((pid, 'бренд без підтвердження')); continue
        if not b and (other or BR.disguised(text)): refused.append((pid, 'чужий бренд/логотип в описі')); continue
        if not IM.category(d['title'], d.get('category', [])) or IM.SKIP.search(d['title']): refused.append((pid, 'не наш асортимент')); continue
        if IM.SUMMER.search(text): refused.append((pid, 'літній товар')); continue
        item = IM.build_item(d, b, pr)
        item['sizes'] = list(dict.fromkeys(clean_size(s) for s in item['sizes'] if clean_size(s))) or item['sizes']
        item['supplier'] = r['supplier']
        imp['products'].append(item); ids.add(pid); added += 1
    dump('imported.json', imp)
    print(f'Фото отримано для {len(got)} товарів. Опубліковано нових: {added}. Не опубліковано: {len(refused)}')
    for pid, why in refused[:30]: print('  ', pid, why)

# ------------------------------------------------------------------ manage
def overrides():
    return load('overrides.json', {'_опис': 'Ручні зміни каталогу: hidden — сховати з каталогу (сторінка лишається), price — власна ціна.', 'items': {}})

def cmd_hide(pid, why='сховано власником'):
    o = overrides(); o['items'].setdefault(str(pid), {})['hidden'] = why; dump('overrides.json', o); print('Сховано', pid)

def cmd_show(pid):
    o = overrides(); o['items'].setdefault(str(pid), {}).pop('hidden', None); o['items'][str(pid)]['force_show'] = True
    dump('overrides.json', o); print('Повернуто в каталог', pid)

def cmd_price(pid, price):
    o = overrides(); o['items'].setdefault(str(pid), {})['price'] = int(price); dump('overrides.json', o); print('Ціна', pid, price)

def cmd_confirm(pid, proof, supplier=None):
    db = load('mydrop_db.json', {'items': {}})['items']; r = db.get(str(pid))
    if not r or r['group'] != 'brand': print('Товар не знайдено серед брендових у базі:', pid); sys.exit(1)
    pf = load('brand_proofs.json', {'proofs': []})
    pf['proofs'] = [p for p in pf['proofs'] if p['mydrop_id'] != int(pid)] + [
        {'mydrop_id': int(pid), 'brand': r['brand'], 'supplier': supplier or r['supplier'], 'proof': proof, 'checked': TODAY}]
    dump('brand_proofs.json', pf); r['status'] = 'confirmed'
    full = load('mydrop_db.json', {}); full['items'] = db; dump('mydrop_db.json', full, indent=None)
    print(f'Підтверджено: {r["title"]} ({BR.name(r["brand"])}). Піде в чергу на фото й публікацію.')

def cmd_status():
    db = load('mydrop_db.json', {'items': {}, 'updated': '—'})
    from collections import Counter
    c = Counter((r['group'], r['status']) for r in db['items'].values())
    from catalog import P
    vis = [p for p in P if not p.get('hidden')]
    print(f"База MyDrop від {db.get('updated')}: {len(db['items'])} товарів у наявності")
    for (g, s), n in sorted(c.items()):
        print(f"  {'брендові' if g == 'brand' else 'без бренду'} — {STATUS_NAMES[s]}: {n}")
    print(f'На сайті: {len(P)} товарів, з них показано в каталозі {len(vis)}, сховано {len(P) - len(vis)}')

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(0)
    c = a[0]
    if c == 'base': cmd_base(a[1])
    elif c == 'batch': cmd_batch(int(a[a.index('--limit') + 1]) if '--limit' in a else 150, int(a[a.index('--per-design') + 1]) if '--per-design' in a else 1)
    elif c == 'publish': cmd_publish(a[1])
    elif c == 'hide': cmd_hide(int(a[1]), ' '.join(a[2:]) or 'сховано власником')
    elif c == 'show': cmd_show(int(a[1]))
    elif c == 'price': cmd_price(int(a[1]), a[2])
    elif c == 'confirm': cmd_confirm(int(a[1]), a[2], a[3] if len(a) > 3 else None)
    elif c == 'status': cmd_status()
    elif c == 'report':
        reports(load('mydrop_db.json', {'items': {}})['items']); print('Звіти оновлено: tools/reports/')
    else: print(__doc__)
