"""Покращення й доповнення фото товарів (19.12.2026, «Улучши фото и добавь больше фото»).

Джерело — оригінали постачальника в MyDrop (список файлів: urban-photo-list.json, який вивантажує браузер
у кабінеті MyDrop: {"vendors": {id: vendorId}, "photos": {id: [файли за порядком, до 6]}}).

  python3 tools/photo_refresh.py <urban-photo-list.json> [--dry] [--only ID,ID]

Що робить для кожного товару:
  • фото, яке вже є на сайті, і в MyDrop на тій самій позиції те саме фото → перезбирає з оригіналу якісніше
    (WebP q86 замість q80, легке підвищення різкості, особливо для маленьких оригіналів);
    якщо на сайті інше фото (його колись замінили вручну) — не чіпає;
  • нові фото (до 6 на товар) додає в кінець, якщо це не дубль наявного і на ньому немає чужого
    водяного знака/напису (розпізнавання тексту tesseract) — підозрілі відкладає в tools/reports/photo_review.json.
Фото завжди 1000×1000 WebP: розмитий фон + фото цілком (як URBAN_PHOTOS / site_sync.square), білі смуги прибираються.
"""
import io, json, os, re, sys, subprocess, concurrent.futures as cf, urllib.request
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, 'assets', 'img')
CACHE = '/tmp/urban-orig'
URL = 'https://backend.mydrop.com.ua/vendor/products/uploads/'
MAX = 6
sys.path.insert(0, os.path.join(ROOT, 'tools'))


def fetch(f):
    p = os.path.join(CACHE, f)
    if os.path.exists(p) and os.path.getsize(p) > 0:
        return p
    for _ in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(URL + f, headers={'User-Agent': 'urban-catalog/1.0'}), timeout=40) as r:
                data = r.read()
            open(p, 'wb').write(data); return p
        except Exception:
            pass
    return None


def square(path):
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    try:
        from photo_fix import trim_bars
        im = trim_bars(im)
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
    # різкість: маленький оригінал розтягнуто сильніше — підтягуємо більше; великий — ледь-ледь
    fg = fg.filter(ImageFilter.UnsharpMask(radius=1.2, percent=70, threshold=2) if s2 > 1.15 else ImageFilter.UnsharpMask(radius=0.8, percent=35, threshold=3))
    bg.paste(fg, ((1000 - fg.width) // 2, (1000 - fg.height) // 2))
    return bg


def sig(im):
    return list(im.convert('L').resize((24, 24), Image.BILINEAR).getdata())


def same(a, b, thr=14):
    return sum(abs(x - y) for x, y in zip(a, b)) / len(a) < thr


WORD = re.compile(r'[A-Za-zА-Яа-яІіЇїЄєҐґ@]{4,}')
OK_WORDS = {'urban'}


def text_on(path):
    """Чужий напис / водяний знак: tesseract знаходить слова ≥4 літер з високою впевненістю."""
    try:
        out = subprocess.run(['tesseract', path, '-', '-l', 'rus+eng', '--psm', '11', 'tsv'], capture_output=True, text=True, timeout=60).stdout
    except Exception:
        return []
    words = []
    for line in out.splitlines()[1:]:
        c = line.split('\t')
        if len(c) >= 12 and c[11].strip():
            try: conf = float(c[10])
            except ValueError: continue
            w = c[11].strip()
            if conf >= 80 and WORD.search(w) and w.lower() not in OK_WORDS:
                words.append(w)
    return words


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    dry = '--dry' in sys.argv
    only = None
    for a in sys.argv:
        if a.startswith('--only='): only = set(a.split('=', 1)[1].split(','))
    data = json.load(open(args[0], encoding='utf-8'))
    plan = {k: v[:MAX] for k, v in data['photos'].items() if (not only or k in only)}
    os.makedirs(CACHE, exist_ok=True)
    files = sorted({f for v in plan.values() for f in v})
    with cf.ThreadPoolExecutor(16) as ex:
        got = dict(zip(files, ex.map(fetch, files)))
    print('оригіналів завантажено', sum(1 for v in got.values() if v), 'з', len(files))

    cur = {}
    for f in os.listdir(IMG):
        m = re.match(r'w-(\d+)-(\d+)\.webp$', f)
        if m: cur.setdefault(m.group(1), []).append(int(m.group(2)))

    global G
    G = dict(plan=plan, got=got, cur=cur, dry=dry)
    stats = dict(improved=0, kept=0, added=0, dup=0, review=0, failed=0)
    review = {}
    import multiprocessing as mp
    with cf.ProcessPoolExecutor(max(2, os.cpu_count() or 2), mp_context=mp.get_context('fork')) as ex:
        for pid, out, rv in ex.map(work, list(plan), chunksize=8):
            for k, v in out.items(): stats[k] += v
            if rv: review[pid] = rv
    os.makedirs(os.path.join(ROOT, 'tools', 'reports'), exist_ok=True)
    json.dump(review, open(os.path.join(ROOT, 'tools', 'reports', 'photo_review.json'), 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(stats, ensure_ascii=False))


G = {}


def work(pid):
        plan, got, cur, dry = G['plan'], G['got'], G['cur'], G['dry']
        out = dict(improved=0, kept=0, added=0, dup=0, review=0, failed=0); rv = []; writes = []
        have = sorted(cur.get(pid, []))
        n_have = len(have)
        cur_sigs = []
        for k in range(1, n_have + 1):
            try: cur_sigs.append(sig(Image.open(os.path.join(IMG, f'w-{pid}-{k}.webp'))))
            except Exception: cur_sigs.append(None)
        nxt = n_have
        for pos, f in enumerate(plan[pid], 1):
            p = got.get(f)
            if not p: out['failed'] += 1; continue
            try: im = square(p)
            except Exception: out['failed'] += 1; continue
            s = sig(im)
            if pos <= n_have:
                if cur_sigs[pos - 1] and same(s, cur_sigs[pos - 1]):
                    writes.append((pos, im)); out['improved'] += 1
                else:
                    out['kept'] += 1
                continue
            if any(c and same(s, c) for c in cur_sigs):
                out['dup'] += 1; continue
            tmp = f'/tmp/urban-ocr-{pid}-{pos}.png'; im.save(tmp)
            words = text_on(tmp); os.remove(tmp)
            if words:
                out['review'] += 1; rv.append({'file': f, 'words': words[:8]}); continue
            nxt += 1; writes.append((nxt, im)); cur_sigs.append(s); out['added'] += 1
        if not dry:
            for k, im in writes:
                im.save(os.path.join(IMG, f'w-{pid}-{k}.webp'), 'WEBP', quality=86, method=6)
        return pid, out, rv


if __name__ == '__main__':
    main()
