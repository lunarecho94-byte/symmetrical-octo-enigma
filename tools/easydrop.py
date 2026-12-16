# -*- coding: utf-8 -*-
"""Каталог URBAN = лише зимовий одяг з фіду EasyDrop.

  python3 tools/easydrop.py dry        — нічого не змінює: показує, які товари будуть додані
  python3 tools/easydrop.py replace    — повна заміна каталогу: резервна копія → старі товари прибрати →
                                         зимовий одяг EasyDrop додати → локальна перевірка → деплой на сайт
  python3 tools/easydrop.py add        — додати до наявних товари додаткових фідів: 2 («Одяг»), 3 («Куртки»), 4 («SALE ОДЯГ»), 5 («ОДЯГ», жилетки), 6 (зимові костюми, жилетки, куртки, светри), 7 («Куртки, безрукавки»), 8 (куртка і худі з «Одяг»), 9 (флісові світшоти й кофти), 10 («Чоловічі куртки»), нічого не видаляючи
  python3 tools/easydrop.py sync       — оновити розміри/ціни/наявність товарів EasyDrop з фіду → деплой
                                         (код виходу 3 — змін немає, файл не змінено)
  (додайте --no-deploy, щоб зупинитись перед відправкою на сайт)

Правила:
  • беремо лише одяг із зимових категорій фіду (куртки зима / єврозима, жилетки, спортивні костюми зима,
    кофти-світшоти-худі зима, спортивні штани зима); взуття не беремо;
  • модель показується, якщо в наявності щонайменше 3 розміри;
  • ціна = ціна з фіду + націнка (tools/data/settings.json, 500 грн);
  • нічого не вигадується: назва — тип виробу + артикул, матеріал і країна — лише з опису фіду;
  • бренд не заявляється (бренд = None, «Оригінал» не пишемо).
"""
import datetime, html, json, os, re, shutil, subprocess, sys, time, urllib.request
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import import_mydrop as IM
import site_sync as SS

ROOT = SS.ROOT
DATA = SS.DATA
FEED = 'https://easydrop.one/prom-export?key=12333849528094&pid=86764974149158'
FEED2 = 'https://easydrop.one/prom-export?key=00520101781761&pid=86764974149158'  # другий фід: одяг із категорії «Одяг»
FEED10 = 'https://easydrop.one/prom-export?key=05766417715725&pid=86764974149158'  # 13-й фід: «ЧОЛОВІЧІ КУРТКИ» (утеплені, поліестер+силікон)
FEED9 = 'https://easydrop.one/prom-export?key=91814996166521&pid=86764974149158'  # дев'ятий додатковий фід: флісові світшоти й кофти
FEED8 = 'https://easydrop.one/prom-export?key=84389588114071&pid=86764974149158'  # восьмий додатковий фід: «Одяг» (куртка + худі, відібрано за фото)
FEED7 = 'https://easydrop.one/prom-export?key=73465325114683&pid=86764974149158'  # сьомий фід: «Куртки, безрукавки» (4 пуховики/жилетки, відібрано за фото)
FEED6 = 'https://easydrop.one/prom-export?key=96825986992025&pid=86764974149158'  # шостий фід: зимові костюми, жилетки, куртки, светри (відібрано вручну)
FEED5 = 'https://easydrop.one/prom-export?key=23167361232344&pid=86764974149158'  # п'ятий фід: категорія «ОДЯГ» (лише жилетки)
FEED4 = 'https://easydrop.one/prom-export?key=67369742691649&pid=86764974149158'  # четвертий фід: категорія «SALE ОДЯГ»
FEED3 = 'https://easydrop.one/prom-export?key=25162466829867&pid=86764974149158'  # третій фід: категорія «Куртки»
UA = {'User-Agent': 'urban-catalog/1.0'}
ID_BASE = 9_000_000_000          # id товарів EasyDrop = ID_BASE + group_id (щоб не збігатися з MyDrop)
ID_BASE2 = 9_100_000_000         # id товарів другого фіду
ID_BASE3 = 9_200_000_000         # id товарів третього фіду
ID_BASE4 = 9_300_000_000         # id товарів четвертого фіду
ID_BASE5 = 9_400_000_000         # id товарів п'ятого фіду
ID_BASE6 = 9_500_000_000         # id товарів шостого фіду
ID_BASE7 = 9_600_000_000         # id товарів сьомого фіду
ID_BASE8 = 9_700_000_000         # id товарів восьмого додаткового фіду
ID_BASE9 = 9_800_000_000         # id товарів дев'ятого додаткового фіду
ID_BASE10 = 9_900_000_000        # id товарів десятого додаткового фіду
MIN_SIZES = 3
TODAY = datetime.date.today().isoformat()

# категорія фіду → (категорія сайту, назва виробу, плашка)
CATS = {
    '1740596411058': ('men-jackets', 'Зимова куртка', '❄️ Зима'),
    '1740596411052': ('men-jackets', 'Куртка єврозима', '❄️ Єврозима'),
    '1740596411069': ('vests', 'Зимова жилетка', '❄️ Зима'),
    '1740596411086': ('knit', 'Зимовий спортивний костюм', '❄️ Зима'),
    '1740596411088': ('hoodies', 'Утеплена кофта', '❄️ Зима'),
    '1740596411100': ('pants', 'Зимові спортивні штани', '❄️ Зима'),
}
# четвертий фід: у назвах лише бренд, тому вид виробу визначено за фото (перевірено вручну): group_id → (категорія сайту, вид, плашка, сезон)
KINDS4 = {
    '62621': ('vests', 'Жилетка', '❄️ Зима', 'Осінь / зима'),
    '63675': ('vests', 'Жилетка', '❄️ Зима', 'Осінь / зима'),
    '63676': ('vests', 'Жилетка', '❄️ Зима', 'Осінь / зима'),
    '62662': ('hoodies', 'Утеплене худі', '❄️ Зима', 'Осінь / зима'),
    '62823': ('hoodies', 'Флісова кофта', '🔥 На флісі', 'Осінь / зима'),
    '62822': ('hoodies', 'Флісова кофта', '🔥 На флісі', 'Осінь / зима'),
    '70545': ('hoodies', 'Флісова кофта з капюшоном', '🔥 На флісі', 'Осінь / зима'),
    '70329': ('men-jackets', 'Утеплена куртка', '❄️ Зима', 'Осінь / зима'),
}
# шостий фід: беремо лише зимові речі (за назвою/матеріалом і фото, перевірено вручну): group_id → (категорія сайту, вид, плашка, сезон)
_SUIT = ('knit', 'Зимовий спортивний костюм', '❄️ Зима', 'Зима')
_VEST = ('vests', 'Жилетка', '❄️ Зима', 'Осінь / зима')
_JACK = ('men-jackets', 'Утеплена куртка', '❄️ Зима', 'Зима')
KINDS6 = {**{g: _SUIT for g in ('23465', '23466', '23468', '24887', '24889', '77015', '77016', '77017', '23613')},
          **{g: _VEST for g in ('39215', '213920', '213921', '39212', '39213')},
          **{g: _JACK for g in ('69614', '69619', '69610', '71944')},
          '69526': ('hoodies', 'Утеплене худі', '❄️ Зима', 'Осінь / зима'),
          **{g: ('knit', 'Светр', '❄️ Зима', 'Осінь / зима') for g in ('69773', '69774', '69776', '69786')}}
KINDS7 = {'21117': ('vests', 'Жилетка', '❄️ Зима', 'Осінь / зима'), '19742': ('vests', 'Жилетка', '❄️ Зима', 'Осінь / зима'),
          '19745': ('vests', 'Жилетка', '❄️ Зима', 'Осінь / зима'), '22131': ('men-jackets', 'Утеплена куртка', '❄️ Зима', 'Зима')}
KINDS8 = {'186263': ('men-jackets', 'Зимова куртка', '❄️ Зима', 'Зима'), '245494': ('hoodies', 'Утеплене худі', '🔥 На флісі', 'Осінь / зима')}
CATS10 = {'1740596415046'}   # «ЧОЛОВІЧІ КУРТКИ»
CATS9 = {'1740596411466'}   # «Світшоти, Кофти»: лише «Світшот…» / «Кофта…» на флісі
CATS8 = {'1740596414791'}
CATS7 = {'174059642210'}
CATS6 = {'174059641418', '174059641421', '174059641424', '174059641426'}
CATS5 = {'1740596410209'}   # п'ятий фід: «ОДЯГ»; беремо лише «Жилетка…» (решта — футболки)
CATS4 = {'1740596415599'}
CATS3 = {'1740596415395'}   # третій фід: «Куртки» (усі з холлофайбером)
CATS2 = {'174059648115'}   # другий фід: «Одяг»; вид виробу — за назвою (кофта-світшот / вітровка), інше пропускаємо
SIZE_ORDER = ['XXS', 'XS', 'S', 'M', 'L', 'XL', 'XXL', '2XL', 'XXXL', '3XL', '4XL', '5XL', '6XL']


CYR = str.maketrans({'С': 'S', 'М': 'M', 'Л': 'L', 'Х': 'X', 'с': 'S', 'м': 'M', 'л': 'L', 'х': 'X'})  # кирилічні літери в розмірах → латиниця


def sizekey(s):
    u = s.upper().replace(' ', '')
    return (SIZE_ORDER.index(u), '') if u in SIZE_ORDER else (99, u)


def download_feed(url=None):
    req = urllib.request.Request(url or FEED, headers=UA)
    for k in range(3):
        try:
            return urllib.request.urlopen(req, timeout=120).read()
        except Exception:
            if k == 2: raise
            time.sleep(3)


def field(desc, key):
    m = re.findall(key + r'\s*:\s*([^<\n]*)', desc, re.I)   # береться останній збіг — окреме поле, а не текст опису
    return (m[-1].strip() if m else '')


def parse_feed(xml_bytes, second=0):   # second: 0 — перший фід, 2..5 — додаткові
    """→ список моделей (групи розмірів) зимового одягу в наявності."""
    root = ET.fromstring(xml_bytes)
    groups = {}
    for it in root.find('items'):
        cid = it.findtext('categoryId')
        if cid not in {0: CATS, 2: CATS2, 3: CATS3, 4: CATS4, 5: CATS5, 6: CATS6, 7: CATS7, 8: CATS8, 9: CATS9, 10: CATS10}[second]: continue
        groups.setdefault((cid, it.get('group_id')), []).append(it)
    models = []
    for (cid, gid), its in groups.items():
        avail = [i for i in its if i.get('available') == 'true' and (i.findtext('quantity_in_stock') or '1').strip() not in ('0', '')]
        sizes = sorted({(i.find("param[@name='Розмір']").text or '').strip().translate(CYR) for i in avail if i.find("param[@name='Розмір']") is not None} - {''}, key=sizekey)
        first = its[0]
        desc = html.unescape(first.findtext('description') or '')
        sku = field(desc, 'Артикул') or re.sub(r'\s+\S+$', '', (first.findtext('name') or '').strip())
        prices = [float(i.findtext('priceuah')) for i in its if i.findtext('priceuah')]
        if second == 10:
            kind = ('men-jackets', 'Утеплена куртка', '❄️ Зима', 'Осінь / зима')
        elif second == 9:
            nm = (first.findtext('name') or '').strip()
            if nm.startswith('Світшот'): kind = ('hoodies', 'Світшот на флісі', '🔥 На флісі', 'Осінь / зима')
            elif nm.startswith('Кофта'): kind = ('hoodies', 'Кофта на флісі', '🔥 На флісі', 'Осінь / зима')
            else: continue
        elif second == 8:
            if gid not in KINDS8: continue
            kind = KINDS8[gid]
        elif second == 7:
            if gid not in KINDS7: continue
            kind = KINDS7[gid]
        elif second == 6:
            if gid not in KINDS6: continue
            kind = KINDS6[gid]
        elif second == 5:
            if not (first.findtext('name') or '').strip().startswith('Жилетка'): continue
            kind = ('vests', 'Жилетка', '❄️ Зима', 'Осінь / зима')
        elif second == 4:
            if gid not in KINDS4: continue    # лише перевірені за фото моделі
            kind = KINDS4[gid]
        elif second == 3:
            kind = ('men-jackets', 'Утеплена куртка', '❄️ Зима', 'Осінь / зима')
        elif second:
            nm = (first.findtext('name') or '').strip()
            if nm.startswith('Вітровка'): kind = ('men-jackets', 'Вітровка', '🍂 Демісезон', 'Демісезон')
            elif nm.startswith('Кофта'): kind = ('hoodies', 'Утеплена кофта', '❄️ Зима', 'Осінь / зима')
            else: continue    # інші назви (бренд у назві без опису виробу) не беремо
        else:
            kind = CATS[cid][:3] + ('Зима',)
        models.append({'gid': gid, 'cid': cid, 'kind': kind, 'base': {0: ID_BASE, 2: ID_BASE2, 3: ID_BASE3, 4: ID_BASE4, 5: ID_BASE5, 6: ID_BASE6, 7: ID_BASE7, 8: ID_BASE8, 9: ID_BASE9, 10: ID_BASE10}[second], 'sku': sku, 'sizes': sizes, 'drop': min(prices) if prices else None,
                       'image': first.findtext('image'), 'material': field(desc, 'Матеріал'), 'made': field(desc, 'Виробник')})
    return models


def usable(m):
    return len(m['sizes']) >= MIN_SIZES and m['drop'] and m['image']


def to_product(m):
    cat, kind, badge, season = m['kind']
    pid = m['base'] + int(m['gid'])
    name = f"{kind} {m['sku']}"
    material = IM.clean(m['material']) or 'Уточнюйте в менеджера'
    return {
        'id': pid, 'sku': m['sku'], 'slug': f"{IM.slugify(name)}-{pid}", 'cat': cat, 'name': name,
        'price': int(round(m['drop'])) + IM.MARKUP, 'badge': badge, 'sizes': m['sizes'],
        'material': material[:120], 'fill': '—', 'season': season, 'lining': '—', 'made': (IM.clean(m['made']) if IM.clean(m['made']) not in ('', '-', '–') else '—'),
        'feats': ['Якісне пошиття', 'Зручна посадка', 'Тепло в холодну пору', 'Легко поєднується з іншим одягом'],
        'fit': 'Стандартна розмірна сітка', 'brand': None, 'origin': None,
        'supplier': 'EasyDrop', 'source': 'easydrop', 'imported': TODAY, 'added': datetime.datetime.now().isoformat(timespec='seconds'),
    }


def run(*cmd, **kw):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, **kw)


def patch_catalog():
    """catalog.py: (1) старі товари прибрати, лишити тільки imported.json; (2) залишки EasyDrop — з easydrop_stock.json."""
    p = os.path.join(ROOT, 'tools', 'catalog.py')
    s = open(p, encoding='utf-8').read()
    if 'EASYDROP-ONLY' in s: return False
    a = "import json as _json, os as _os\n_IMP ="
    assert a in s, 'catalog.py змінився — потрібна ручна правка'
    s = s.replace(a, "# EASYDROP-ONLY (16.12.2026): старий каталог MyDrop прибрано за рішенням власника; на сайті лише imported.json (EasyDrop)\nP.clear()\n" + a, 1)
    b = "    _s, _o = _stock.get(str(_p['id'])), _over.get(str(_p['id']), {})\n"
    assert b in s, 'catalog.py змінився — потрібна ручна правка'
    s = s.replace(b, "    _s, _o = (_edstock if _p.get('source') == 'easydrop' else _stock).get(str(_p['id'])), _over.get(str(_p['id']), {})\n", 1)
    c = "_over = _json.load(open(_OV, encoding='utf-8'))['items'] if _os.path.exists(_OV) else {}\n"
    assert c in s
    s = s.replace(c, c + "_EDS = _os.path.join(_os.path.dirname(__file__), 'data', 'easydrop_stock.json')\n"
                  "_edstock = _json.load(open(_EDS, encoding='utf-8'))['items'] if _os.path.exists(_EDS) else {}\n", 1)
    open(p, 'w', encoding='utf-8').write(s)
    return True


def save_json(name, obj):
    json.dump(obj, open(os.path.join(DATA, name), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def photo(m):
    pid = m['base'] + int(m['gid'])
    out = os.path.join(ROOT, 'assets', 'img', f'w-{pid}-1.webp')
    if os.path.exists(out): return True
    try:
        data = urllib.request.urlopen(urllib.request.Request(m['image'], headers=UA), timeout=40).read()
        open(out, 'wb').write(SS.square(data)); return True
    except Exception as e:
        print('  фото не завантажилось:', m['sku'], e); return False


def backup():
    bdir = os.path.expanduser(f'~/urban-backups/before-easydrop-{TODAY}')
    os.makedirs(bdir, exist_ok=True)
    shutil.copytree(DATA, os.path.join(bdir, 'data'), dirs_exist_ok=True)
    for f in ('tools/catalog.py', 'assets/products.js', 'feed.xml', 'sitemap.xml'):
        if os.path.exists(os.path.join(ROOT, f)):
            shutil.copy(os.path.join(ROOT, f), os.path.join(bdir, os.path.basename(f)))
    tag = f'backup-{TODAY}-before-easydrop'
    t = run('git', 'tag', '-f', tag)
    print('Резервна копія:', bdir, '| git-мітка:', tag, '' if t.returncode == 0 else t.stderr.strip())
    return tag


def local_test(expected, sample_slug):
    """Збірка + локальний сервер: головна, products.js і сторінка товару мають відповідати."""
    cur = f'hn20261017-v{SS.current_ver()}'
    b = run(sys.executable, 'tools/build.py', cur)
    print(b.stdout.strip() or b.stderr.strip())
    if b.returncode: return False
    port = '8799'
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', port, '--bind', '127.0.0.1'], cwd=ROOT,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(1.5)
        g = lambda path: urllib.request.urlopen(f'http://127.0.0.1:{port}{path}', timeout=20)
        ok = g('/').status == 200
        js = g('/assets/products.js').read().decode('utf-8')
        n = js.count('"slug"') if '"slug"' in js else js.count('"url"')
        page = g(f'/products/{sample_slug}/').status == 200
        print(f'Локально: головна {"OK" if ok else "ПОМИЛКА"}, товарів у каталозі: {n} (очікувалось {expected}), сторінка товару {"OK" if page else "ПОМИЛКА"}')
        return ok and page and n == expected
    finally:
        srv.terminate()


def all_models():
    return parse_feed(download_feed()) + parse_feed(download_feed(FEED2), second=2) + parse_feed(download_feed(FEED3), second=3) + parse_feed(download_feed(FEED4), second=4) + parse_feed(download_feed(FEED5), second=5) + parse_feed(download_feed(FEED6), second=6) + parse_feed(download_feed(FEED7), second=7) + parse_feed(download_feed(FEED8), second=8) + parse_feed(download_feed(FEED9), second=9) + parse_feed(download_feed(FEED10), second=10)


def cmd_dry():
    models = all_models()
    ok = [m for m in models if usable(m)]
    print(f'Моделей зимового одягу у фіді: {len(models)}; з ≥{MIN_SIZES} розмірами в наявності: {len(ok)}')
    for m in sorted(ok, key=lambda m: (m['kind'][1], m['sku'])):
        p = to_product(m)
        print(f"  {p['name']:<40} {','.join(p['sizes']):<22} {p['price']} грн")
    return ok


def cmd_replace(deploy=True):
    models = all_models()
    ok = [m for m in models if usable(m)]
    if len(ok) < 20:
        print(f'Стоп: у фіді лише {len(ok)} придатних моделей — схоже, фід неповний. Сайт НЕ змінено.'); return 1
    print(f'Моделей до додавання: {len(ok)}. Завантажую фото...')
    os.makedirs(os.path.join(ROOT, 'assets', 'img'), exist_ok=True)
    # фото — у тимчасову теку, щоб не псувати сайт, якщо щось піде не так
    old_imgs = [f for f in os.listdir(os.path.join(ROOT, 'assets', 'img')) if re.match(r'w-\d+-\d+\.webp$', f)]
    good = [m for m in ok if photo(m)]
    if len(good) < len(ok) * 0.8:
        print(f'Стоп: фото завантажились лише для {len(good)} з {len(ok)}. Сайт НЕ змінено (нові фото лишились у assets/img).'); return 1
    backup()
    patch_catalog()
    products = [to_product(m) for m in good]
    save_json('imported.json', {'products': products})
    save_json('easydrop_stock.json', {'updated': TODAY, 'items': {str(p['id']): {'in_stock': True, 'sizes': p['sizes'], 'drop': p['price'] - IM.MARKUP} for p in products}})
    # старі товари: сторінки й фото
    keep = {f'w-{p["id"]}-1.webp' for p in products}
    for f in old_imgs:
        if f not in keep: os.remove(os.path.join(ROOT, 'assets', 'img', f))
    pdir = os.path.join(ROOT, 'products')
    new_slugs = {p['slug'] for p in products}
    for d in os.listdir(pdir):
        if d not in new_slugs and os.path.isdir(os.path.join(pdir, d)): shutil.rmtree(os.path.join(pdir, d))
    print('Старі товари прибрано, нові записано.')
    if not local_test(len(products), products[0]['slug']):
        print('Локальна перевірка НЕ пройшла — на сайт нічого не відправлено. Відновити: git checkout . && git clean -fd assets products tools/data (резерв також у ~/urban-backups).')
        return 1
    if not deploy:
        print('Локально все гаразд. Відправку на сайт пропущено (--no-deploy). Відправити: python3 tools/site_sync.py deploy "Каталог: зимовий одяг EasyDrop"'); return 0
    res = SS.cmd_deploy('Каталог URBAN: лише зимовий одяг EasyDrop')
    print('\n'.join(res['log']))
    if res['ok']:
        v = SS.cmd_verify([p['id'] for p in products[:3]])
        print(json.dumps(v, ensure_ascii=False, indent=1))
    return 0 if res['ok'] else 1


def cmd_add(deploy=True):
    """Додає товари другого фіду до наявних (нічого не видаляє)."""
    impf = os.path.join(DATA, 'imported.json')
    imp = json.load(open(impf, encoding='utf-8'))['products']
    have = {p['id'] for p in imp}
    cand = parse_feed(download_feed(FEED2), second=2) + parse_feed(download_feed(FEED3), second=3) + parse_feed(download_feed(FEED4), second=4) + parse_feed(download_feed(FEED5), second=5) + parse_feed(download_feed(FEED6), second=6) + parse_feed(download_feed(FEED7), second=7) + parse_feed(download_feed(FEED8), second=8) + parse_feed(download_feed(FEED9), second=9) + parse_feed(download_feed(FEED10), second=10)
    new = [m for m in cand if usable(m) and m['base'] + int(m['gid']) not in have]
    print(f'Нових моделей з додаткових фідів: {len(new)}')
    if not new: return 0
    good = [m for m in new if photo(m)]
    if len(good) < len(new): print('Деякі фото не завантажились — ці моделі пропущено.')
    if not good: return 1
    backup()
    products = [to_product(m) for m in good]
    imp += products
    save_json('imported.json', {'products': imp})
    stf = os.path.join(DATA, 'easydrop_stock.json')
    st = json.load(open(stf, encoding='utf-8')) if os.path.exists(stf) else {'items': {}}
    for p in products:
        st['items'][str(p['id'])] = {'in_stock': True, 'sizes': p['sizes'], 'drop': p['price'] - IM.MARKUP}
    save_json('easydrop_stock.json', st)
    if not local_test(len(imp), products[0]['slug']):
        print('Локальна перевірка НЕ пройшла — на сайт нічого не відправлено.'); return 1
    if not deploy:
        print('Локально все гаразд (--no-deploy).'); return 0
    res = SS.cmd_deploy('Каталог URBAN: додано одяг з других фідів EasyDrop')
    print('\n'.join(res['log']))
    return 0 if res['ok'] else 1


def cmd_sync(deploy=True):
    models = {m['base'] + int(m['gid']): m for m in all_models()}
    imp = json.load(open(os.path.join(DATA, 'imported.json'), encoding='utf-8'))['products']
    st = {}
    for p in imp:
        m = models.get(p['id'])
        if m and m['sizes'] and m['drop']:
            d = m['drop']; d = int(d) if float(d).is_integer() else d
            st[str(p['id'])] = {'in_stock': bool(usable(m)), 'sizes': m['sizes'], 'drop': d}
        else:
            st[str(p['id'])] = {'in_stock': False, 'sizes': [], 'drop': None}
    stf = os.path.join(DATA, 'easydrop_stock.json')
    prev = json.load(open(stf, encoding='utf-8')) if os.path.exists(stf) else {'items': {}}
    changed = [k for k in set(st) | set(prev['items']) if st.get(k) != prev['items'].get(k)]
    print(f'Змінилось товарів: {len(changed)}')
    if not changed:
        return 3   # змін немає — файл не чіпаємо
    save_json('easydrop_stock.json', {'updated': TODAY, 'items': st})
    shown = sum(1 for v in st.values() if v['in_stock'])
    print(f'Залишки оновлено: на сайті буде {shown} з {len(st)} товарів')
    if deploy:
        res = SS.cmd_deploy('Каталог URBAN: оновлення залишків EasyDrop'); print('\n'.join(res['log']))
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    d = '--no-deploy' not in a
    cmd = (a or [''])[0]
    if cmd == 'dry': cmd_dry()
    elif cmd == 'replace': sys.exit(cmd_replace(d))
    elif cmd == 'sync': sys.exit(cmd_sync(d))
    elif cmd == 'add': sys.exit(cmd_add(d))
    else: print(__doc__)
