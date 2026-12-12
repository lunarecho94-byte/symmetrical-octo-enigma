# -*- coding: utf-8 -*-
"""Імпорт товарів MyDrop у каталог URBAN.

  python3 tools/import_mydrop.py mydrop-export.json                 # розкласти товари, скласти список потрібних фото
  python3 tools/import_mydrop.py mydrop-export.json --photos a.zip  # додати фото й опублікувати готові товари

Правила (рішення власника 12–13.12.2026):
  • ціна = дроп-ціна постачальника + 500 грн;
  • без бренду / власний бренд постачальника → публікується;
  • бренд зі списку tools/brands.py + запис у tools/data/brand_proofs.json → публікується як оригінал цього бренду;
  • бренд без підтвердження (або інший сторонній бренд) → tools/data/pending_brand.json, НЕ публікується;
  • лише одяг у наявності; взуття, сумки, білизна тощо — пропускаються.
Результат: tools/data/imported.json (його читає tools/catalog.py), фото — assets/img/w-<id>-<n>.webp.
"""
import json, os, re, sys, zipfile, io, datetime
sys.path.insert(0, os.path.dirname(__file__))
import brands

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'tools', 'data')
IMG = os.path.join(ROOT, 'assets', 'img')
MARKUP = 500

def load(name, default):
    p = os.path.join(DATA, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default

def dump(name, obj):
    json.dump(obj, open(os.path.join(DATA, name), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

TR = dict(zip('абвгґдеєжзиіїйклмнопрстуфхцчшщьюяё', ['a','b','v','h','g','d','e','ie','zh','z','y','i','i','i','k','l','m','n','o','p','r','s','t','u','f','kh','ts','ch','sh','shch','','iu','ia','e']))
def slugify(t):
    t = t.lower().replace('ʼ', '').replace("'", '').replace('’', '')
    s = ''.join(TR.get(c, c) for c in t)
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', s)).strip('-')[:80]

EMOJI = re.compile(r'[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍‼️✔️]')
def clean(s):
    return re.sub(r'\s+', ' ', EMOJI.sub('', s or '')).strip(' -•:;')

SKIP = re.compile(r'кросівк|кросовк|черевик|ботинк|уггі|угги|чоботи|кеди|сумк|рюкзак|окуляр|годинник|білизн|трус|шкарпет|носки|піжам|футболк|шорт|сукн|плаття|купальник|база для індивід', re.I)
def category(title, cats):
    t = (title + ' ' + ' '.join(cats)).lower()
    women = bool(re.search(r'жіноч|жін\b|женск|\bжін ', t))
    if re.search(r'шапк|шарф|снуд|рукавиц|рукавич|балаклав|бафф|кепк', t): return 'acc'
    if re.search(r'дублянк|шкір|косух|еко-шкір|екошкір|замш', t): return 'women' if women else 'leather'
    if re.search(r'худі|світшот|зіп|толстовк|кенгуру', t): return 'women' if women else 'hoodies'
    if re.search(r'жилет|безрукав', t): return 'women' if women else 'vests'
    if re.search(r'штани|джинс|брюки|карго|джогер', t): return 'pants'
    if re.search(r'пуховик|куртк|парк|бомбер|анорак|вітрівк|ветровк|softshell|софтшел|пальто|плащ', t): return 'women' if women else 'men-jackets'
    if re.search(r'костюм|кофт|фліс|флис|светр|гольф|лонгслів', t): return 'women' if women else 'knit'
    return None

def field(desc, *keys):
    for line in (desc or '').split('\n'):
        l = clean(line)
        for k in keys:
            m = re.match(rf'{k}\s*[:\-–]\s*(.+)', l, re.I)
            if m: return m.group(1).strip()
    return ''

def build_item(x, brand=None, proof=None):
    title = clean(x['title']); title = title[:1].upper() + title[1:]
    cat = category(title, x.get('category', []))
    sizes = [s['title'] for s in x['sizes'] if s['count'] > 0 or x.get('alwaysInStock')] or (['Єдиний'] if x.get('alwaysInStock') else [])
    desc = x.get('description', '')
    lines = [clean(l) for l in desc.split('\n')]
    feats = [l for l in lines if 8 < len(l) < 110 and not re.match(r'(артикул|розмір|виробник|матеріал|склад|сезон|утеплювач|ціна)', l, re.I)][:4]
    while len(feats) < 4:
        feats.append(['Якісне пошиття', 'Зручна посадка', 'Тепло в холодну пору', 'Легко поєднується з іншим одягом'][len(feats)])
    material = field(desc, 'матеріал', 'склад', 'тканина') or 'Див. фото та опис'
    item = {
        'id': x['id'], 'sku': (x.get('sku') or str(x['id'])).strip(), 'slug': f"{slugify(title)}-{x['id']}", 'cat': cat,
        'name': title, 'price': int(round(x['dropPrice'])) + MARKUP,
        'badge': '✅ Оригінал' if brand else {'acc': '🧶 Аксесуар', 'pants': '🔥 Тепло', 'hoodies': '🔥 На флісі'}.get(cat, '❄️ Зима'),
        'sizes': sizes, 'material': material[:120], 'fill': field(desc, 'утеплювач', 'наповнювач') or '—',
        'season': field(desc, 'сезон') or 'Осінь / зима', 'lining': field(desc, 'підкладка') or '—',
        'made': field(desc, 'виробник', 'країна') or '—', 'feats': feats,
        'fit': field(desc, 'розміри', 'розмір', 'посадка') or 'Стандартна розмірна сітка',
        'brand': brand, 'origin': 'original' if brand else None,
        'supplier': x.get('vendor'), 'imported': datetime.date.today().isoformat(),
    }
    if proof: item['proof'] = {k: proof.get(k) for k in ('supplier', 'proof', 'checked')}
    return item

def classify(export):
    proofs = {p['mydrop_id']: p for p in load('brand_proofs.json', {'proofs': []})['proofs']}
    existing = set()
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    from catalog import P
    existing = {p['id'] for p in P}
    ready, pending, skipped = [], [], {'вже на сайті': 0, 'не одяг / не сезон': 0, 'немає в наявності': 0, 'бренд без підтвердження': 0}
    for x in export['products']:
        if x['id'] in existing: skipped['вже на сайті'] += 1; continue
        text = f"{x['title']} {x.get('description','')} {' '.join(x.get('category', []))}"
        if SKIP.search(x['title']) or not category(x['title'], x.get('category', [])): skipped['не одяг / не сезон'] += 1; continue
        if not (x.get('alwaysInStock') or any(s['count'] > 0 for s in x['sizes'])): skipped['немає в наявності'] += 1; continue
        b, other = brands.detect(text)
        proof = proofs.get(x['id'])
        if (b or other) and not (b and proof and proof.get('brand') == b):
            skipped['бренд без підтвердження'] += 1
            pending.append({'id': x['id'], 'brand': b or 'інший бренд', 'title': clean(x['title']), 'supplier': x.get('vendor'), 'sku': x.get('sku'),
                            'drop': x['dropPrice'], 'claims_original': bool(re.search(r'оригінал|original', text, re.I)),
                            'in_stock': sum(max(0, s['count']) for s in x['sizes']), 'link': f"https://mydrop.com.ua/dropshipper/products?search={x['id']}"})
            continue
        ready.append(build_item(x, b, proof))
    return ready, pending, skipped

def main():
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    export = json.load(open(sys.argv[1], encoding='utf-8'))
    photos = sys.argv[sys.argv.index('--photos') + 1] if '--photos' in sys.argv else None
    ready, pending, skipped = classify(export)
    # черга брендових без підтвердження (оновлюємо, не дублюємо)
    pb = load('pending_brand.json', {'items': []}); have = {i['id'] for i in pb['items']}
    pb['items'] += [p for p in pending if p['id'] not in have]; dump('pending_brand.json', pb)
    if photos:
        z = zipfile.ZipFile(photos); got = {}
        from PIL import Image
        for n in z.namelist():
            m = re.match(r'(\d+)-(\d+)\.webp$', os.path.basename(n))
            if not m: continue
            data = z.read(n); im = Image.open(io.BytesIO(data))
            if im.size != (1000, 1000): print('пропущено фото не 1000×1000:', n); continue
            open(os.path.join(IMG, f'w-{m.group(1)}-{m.group(2)}.webp'), 'wb').write(data); got[int(m.group(1))] = True
        imp = load('imported.json', {'products': []}); ids = {p['id'] for p in imp['products']}
        add = [r for r in ready if r['id'] in got and r['id'] not in ids]
        imp['products'] += add; dump('imported.json', imp)
        print(f'Опубліковано (додано в imported.json): {len(add)}')
    need = [r['id'] for r in ready if not os.path.exists(os.path.join(IMG, f"w-{r['id']}-1.webp"))]
    dump('need_photos.json', need)
    print(f'Готові до публікації: {len(ready)} (без фото: {len(need)} → tools/data/need_photos.json)')
    print(f'Брендові без підтвердження (черга, не публікуються): {len(pending)}')
    print('Пропущено:', skipped)

if __name__ == '__main__':
    main()
