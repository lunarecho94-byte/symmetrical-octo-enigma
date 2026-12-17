# -*- coding: utf-8 -*-
"""Передача товарів з панелі керування на живий сайт URBAN.

  python3 tools/site_sync.py check <id> [<id> ...]    — перевірка даних перед публікацією (JSON)
  python3 tools/site_sync.py prepare <id> [<id> ...]  — фото з MyDrop → 1000×1000 WebP → tools/data/imported.json
  python3 tools/site_sync.py deploy "<опис змін>"     — збірка (build.py) → коміт → пуш у 5 репозиторіїв → перевірка живого сайту
  python3 tools/site_sync.py verify <id> [<id> ...]   — чи є товари на живому сайті (products.js і сторінка товару)

Захист:
  • брендовий товар — лише з записом у tools/data/brand_proofs.json (інакше відмова; те саме перевіряють urban.py publish і catalog.py);
  • повтор: той самий id, той самий артикул того самого постачальника або та сама назва того самого постачальника вже на сайті → відмова;
  • без фото, без ціни, без розмірів у наявності, не наш асортимент → відмова;
  • нічого не вигадується: розміри й ціни — лише з бази MyDrop, характеристики, яких немає в описі, лишаються «—».
"""
import io, json, os, re, subprocess, sys, tempfile, time, urllib.request, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brands as BR
import import_mydrop as IM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'tools', 'data')
PHOTO_URL = 'https://backend.mydrop.com.ua/vendor/products/uploads/'
SITE = 'https://urbangrid.com.ua'
REMOTES = ['symm', 'as_repo', 'urbangrid', 'urbangrid_ua', 'urbangridv']
MAX_PHOTOS = 6
CHEAP_OK = re.compile(r'шкарпет|носк|набір', re.I)
COLOR = re.compile(r'чорн|біл|сір|син|блакит|червон|бордо|зелен|хакі|олив|беж|крем|коричн|жовт|помаранч|рожев|фіолет|бузков|молочн|графіт|мокко|black|white|grey|gray|navy|blue|red|green|khaki|olive|beige|brown|pink', re.I)


def load(name, default):
    p = os.path.join(DATA, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default


def site_products():
    """Товари, що вже є в каталозі сайту (свіжо, без кешу модулів)."""
    out = subprocess.run([sys.executable, '-c', 'import json,sys;sys.path.insert(0,"tools");from catalog import P;'
                          'print(json.dumps([{k:p.get(k) for k in ("id","sku","name","supplier","brand","hidden","price","slug")} for p in P],ensure_ascii=False))'],
                         cwd=ROOT, capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def norm(t):
    return re.sub(r'[^a-zа-яіїєґ0-9]+', ' ', (t or '').lower()).strip()


def check(rec, site, proofs, sku_count):
    """Повертає (помилки, зауваження). Помилки блокують публікацію."""
    err, warn = [], []
    pid = rec['id']
    if any(p['id'] == pid for p in site):
        err.append('вже на сайті')
    else:
        same_sku = [p for p in site if rec['sku'] and str(p.get('sku') or '').strip().lower() == rec['sku'].lower()
                    and (p.get('supplier') or '') == rec['supplier']]
        if same_sku:
            err.append(f"повтор: артикул {rec['sku']} цього постачальника вже на сайті (id {same_sku[0]['id']})")
        same_name = [p for p in site if norm(p.get('name')) == norm(IM.clean(rec['title'])) and (p.get('supplier') or '') == rec['supplier']]
        if same_name and not same_sku:
            err.append(f"повтор: така сама назва цього постачальника вже на сайті (id {same_name[0]['id']})")
    if rec['group'] == 'brand':
        pr = proofs.get(pid)
        if rec['status'] == 'replica':
            err.append('постачальник сам пише, що це копія')
        elif not (pr and pr.get('brand') == rec['brand']):
            err.append('походження не підтверджено документом')
    elif rec['status'] != 'ready' and rec['status'] != 'published':
        err.append({'foreign_logo': 'чужий бренд/логотип', 'not_for_shop': 'не наш асортимент', 'no_price': 'немає ціни'}.get(rec['status'], rec['status']))
    if not rec.get('photos'):
        err.append('немає фото')
    if not rec.get('drop'):
        err.append('немає закупівельної ціни')
    elif rec['drop'] < 200 and not CHEAP_OK.search(rec['title']):
        warn.append(f"підозріло низька закупівельна ціна ({rec['drop']} грн)")
    if not rec.get('sizes'):
        err.append('немає розмірів у наявності')
    if IM.SKIP.search(rec['title']) or not IM.category(rec['title'], rec.get('mydrop_category') or []):
        err.append('не наш асортимент (магазин зимового одягу: без взуття, футболок, шортів, шкарпеток, сумок)')
    if rec.get('always'):
        warn.append('залишок не підтверджено: постачальник ставить «завжди в наявності»')
    elif rec.get('sizes') and rec.get('stock', 0) >= 95 * len(rec['sizes']):
        warn.append('залишок умовний (≈100 на кожен розмір)')
    if sku_count.get((rec['supplier'], (rec['sku'] or '').lower()), 0) > 1:
        warn.append(f"артикул {rec['sku']} у постачальника повторюється в кількох товарах")
    if not COLOR.search(rec['title']):
        warn.append('колір не вказано в назві')
    return err, warn


def context():
    db = load('mydrop_db.json', {'items': {}})['items']
    proofs = {p['mydrop_id']: p for p in load('brand_proofs.json', {'proofs': []})['proofs']}
    sku_count = {}
    for r in db.values():
        k = (r['supplier'], (r['sku'] or '').lower())
        if r['sku']: sku_count[k] = sku_count.get(k, 0) + 1
    return db, proofs, sku_count


def cmd_check(ids):
    db, proofs, sku_count = context()
    site = site_products()
    out = {}
    for i in ids:
        r = db.get(str(i))
        out[i] = {'errors': ['товару немає в базі MyDrop (немає в наявності або не вивантажено)'], 'warnings': []} if not r else \
            dict(zip(('errors', 'warnings'), check(r, site, proofs, sku_count)))
    return out


def square(data):
    """Фото → 1000×1000 WebP тим самим способом, що й URBAN_PHOTOS: розмитий фон + фото цілком, без обрізання."""
    from PIL import Image, ImageEnhance, ImageFilter
    from PIL import ImageOps
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(data))).convert('RGB')  # поворот, записаний телефоном (EXIF)
    try:
        from photo_fix import trim_bars
        im = trim_bars(im)  # прибрати білі смуги, якими постачальник «доробив» фото до квадрата
    except Exception:
        pass
    W, H = im.size
    sc = max(1000 / W, 1000 / H)
    bg = im.resize((max(1, round(W * sc)), max(1, round(H * sc))), Image.LANCZOS)
    bg = bg.crop(((bg.width - 1000) // 2, (bg.height - 1000) // 2, (bg.width - 1000) // 2 + 1000, (bg.height - 1000) // 2 + 1000))
    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(40))).enhance(1.05)
    bg = Image.blend(bg, Image.new('RGB', (1000, 1000), 'white'), 0.35)
    s2 = min(1000 / W, 1000 / H)
    fg = im.resize((max(1, round(W * s2)), max(1, round(H * s2))), Image.LANCZOS)
    bg.paste(fg, ((1000 - fg.width) // 2, (1000 - fg.height) // 2))
    buf = io.BytesIO(); bg.save(buf, 'WEBP', quality=80); return buf.getvalue()


def fetch(url, tries=3):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'urban-catalog/1.0'}), timeout=30) as r:
                return r.read()
        except Exception:
            if k == tries - 1: raise
            time.sleep(2)


def cmd_prepare(ids):
    db, proofs, sku_count = context()
    site = site_products()
    ok, refused = [], {}
    zpath = os.path.join(tempfile.mkdtemp(), 'panel-photos.zip')
    details = []
    with zipfile.ZipFile(zpath, 'w') as z:
        for i in ids:
            r = db.get(str(i))
            if not r: refused[i] = ['товару немає в базі MyDrop']; continue
            err, _ = check(r, site, proofs, sku_count)
            if err: refused[i] = err; continue
            n = 0
            for f in r['photos'][:MAX_PHOTOS]:
                try:
                    z.writestr(f'{i}-{n + 1}.webp', square(fetch(PHOTO_URL + f))); n += 1
                except Exception as e:
                    print('фото не завантажилось', i, f, e)
            if not n: refused[i] = ['жодне фото не завантажилось']; continue
            # дані лише з бази MyDrop; опису в базі немає → характеристики, яких немає, лишаються «—»
            details.append({'id': i, 'vendorId': r['vid'], 'vendor': r['supplier'], 'title': r['title'], 'sku': r['sku'],
                            'dropPrice': r['drop'], 'description': '', 'category': r.get('mydrop_category') or [],
                            'sizes': [{'title': s, 'count': 1} for s in r['sizes']], 'alwaysInStock': False,
                            'images': r['photos'][:MAX_PHOTOS]})
            ok.append(i)
        z.writestr('details.json', json.dumps(details, ensure_ascii=False))
    published = []
    if ok:
        res = subprocess.run([sys.executable, 'tools/urban.py', 'publish', zpath], cwd=ROOT, capture_output=True, text=True)
        print(res.stdout.strip()); print(res.stderr.strip())
        now = {p['id'] for p in load('imported.json', {'products': []})['products']}
        published = [i for i in ok if i in now]
        for i in ok:
            if i not in now: refused[i] = ['відхилено під час імпорту (див. журнал)']
        # залишки й ціни для нових товарів — у stock.json, щоб автооновлення їх підхоплювало
        st = load('stock.json', {'items': {}})
        for i in published:
            r = db[str(i)]; st['items'][str(i)] = {'in_stock': True, 'sizes': r['sizes'], 'drop': r['drop']}
        json.dump(st, open(os.path.join(DATA, 'stock.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return {'published': published, 'refused': refused}


def current_ver():
    m = re.search(r'hn20261017-v(\d+)', open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read())
    return int(m.group(1))


def git(*a, check=True):
    return subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True, check=check)


def sync_with_github(log):
    """Перед збіркою підтягує зміни, зроблені з інших місць (інший компʼютер/агент), інакше пуш буде відхилено.
    Незакомічені локальні правки зберігаються (autostash)."""
    if git('fetch', '-q', 'urbangrid_ua', 'main', check=False).returncode:
        log.append('GitHub недоступний для перевірки — продовжую з локальною версією'); return True
    behind = git('rev-list', '--count', 'HEAD..urbangrid_ua/main', check=False).stdout.strip()
    if behind in ('', '0'):
        return True
    # Нові файли, які вже лежать тут незакоміченими (скопійовані іншим агентом) і є в GitHub з ТИМ САМИМ вмістом,
    # заважають git pull («untracked files would be overwritten»). Однакові — прибираємо (їх поверне pull), різні — зупинка.
    incoming = set(git('diff', '--name-only', '--diff-filter=A', 'HEAD', 'urbangrid_ua/main', check=False).stdout.split())
    untracked = set(git('ls-files', '--others', '--exclude-standard', check=False).stdout.split())
    for f in sorted(incoming & untracked):
        local = open(os.path.join(ROOT, f), 'rb').read()
        remote = subprocess.run(['git', 'show', f'urbangrid_ua/main:{f}'], cwd=ROOT, capture_output=True).stdout
        if local != remote:
            log.append(f'Файл {f} є і тут, і в GitHub, але з різним вмістом — потрібна ручна перевірка'); return False
        os.remove(os.path.join(ROOT, f))
    res = git('pull', '-q', '--rebase', '--autostash', 'urbangrid_ua', 'main', check=False)
    if res.returncode:
        git('rebase', '--abort', check=False)
        log.append('Не вдалося підтягнути свіжу версію з GitHub: ' + (res.stderr.strip()[-300:] or res.stdout.strip()[-300:]))
        return False
    conflicts = git('diff', '--name-only', '--diff-filter=U', check=False).stdout.split()
    if conflicts:
        log.append('Свіжа версія з GitHub конфліктує з локальними правками (вони збережені в git stash): ' + ', '.join(conflicts))
        return False
    log.append(f'Підтягнуто з GitHub нових змін: {behind}')
    return True


def cmd_deploy(message):
    log = []
    if not sync_with_github(log):
        return {'ok': False, 'log': log + ['Сайт не змінено — потрібна ручна перевірка репозиторію']}
    v = current_ver() + 1
    ver = f'hn20261017-v{v}'
    for f in ('index.html', '404.html'):
        p = os.path.join(ROOT, f); s = open(p, encoding='utf-8').read()
        open(p, 'w', encoding='utf-8').write(re.sub(r'hn20261017-v\d+', ver, s))
    b = subprocess.run([sys.executable, 'tools/build.py', ver], cwd=ROOT, capture_output=True, text=True)
    log.append(b.stdout.strip() or b.stderr.strip())
    if b.returncode:
        git('checkout', '--', 'index.html', '404.html', check=False)
        return {'ok': False, 'log': log + ['Збірка не вдалась — сайт не змінено']}
    git('add', '-A')
    if not git('status', '--porcelain').stdout.strip():
        return {'ok': True, 'log': log + ['Змін немає — нічого не відправлено'], 'version': ver}
    git('commit', '-q', '-m', f'{message} ({ver})\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>')
    for r in REMOTES:
        res = git('push', '-q', r, 'main', check=False)
        log.append(f'{r}: ' + ('відправлено' if res.returncode == 0 else 'ПОМИЛКА ' + res.stderr.strip()[-200:]))
    ok = wait_live(ver)
    log.append('Живий сайт оновився' if ok else 'Живий сайт ще не оновився за 6 хв — перевірте пізніше')
    if ok:  # новинки — у Telegram-канал @urbangrid_ua, лише коли сторінки вже живі
        try:
            import tg_post
            log += tg_post.run()  # tools/data/tg_posted.json — лише на цьому компʼютері (у .gitignore)
        except Exception as ex:
            log.append(f'Telegram: помилка автопостингу — {ex}')
    return {'ok': ok, 'log': log, 'version': ver}


def wait_live(ver, timeout=360):
    t0 = time.time()
    while time.time() - t0 < timeout:
        try:
            if ver in fetch(f'{SITE}/?nocache={int(time.time())}').decode('utf-8', 'ignore'):
                return True
        except Exception:
            pass
        time.sleep(15)
    return False


def cmd_verify(ids):
    js = fetch(f'{SITE}/assets/products.js?nocache={int(time.time())}').decode('utf-8')
    data = json.loads(js[js.index('window.PRODUCTS = ') + len('window.PRODUCTS = '):].split('\n];')[0] + '\n]') if 'window.PRODUCTS = ' in js else None
    out = {}
    for i in ids:
        rec = next((p for p in data if f'/w-{i}-1.webp' in (p.get('image') or '')), None) if data else None
        page = None
        if rec:
            try:
                page = urllib.request.urlopen(SITE + rec['url'], timeout=30).status
            except Exception as e:
                page = str(e)
        out[i] = {'in_catalog': bool(rec), 'page': page, 'url': SITE + rec['url'] if rec else None,
                  'price': rec.get('price') if rec else None, 'sizes': rec.get('sizes') if rec else None,
                  'sku': rec.get('sku') if rec else None, 'image': SITE + rec['image'] if rec else None}
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(0)
    ids = [int(x) for x in a[1:] if x.isdigit()]
    res = {'check': lambda: cmd_check(ids), 'prepare': lambda: cmd_prepare(ids), 'verify': lambda: cmd_verify(ids),
           'deploy': lambda: cmd_deploy(a[1] if len(a) > 1 else 'Оновлення каталогу з панелі керування')}[a[0]]()
    print(json.dumps(res, ensure_ascii=False, indent=1))
