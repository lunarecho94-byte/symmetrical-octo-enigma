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
_SET = os.path.join(DATA, 'settings.json')
MARKUP = int(json.load(open(_SET, encoding='utf-8')).get('markup', 500)) if os.path.exists(_SET) else 500  # націнка, грн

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

SKIP = re.compile(r'кросівк|кросовк|черевик|ботинк|уггі|угги|чоботи|кеди|сумк|рюкзак|окуляр|годинник|білизн|трус|шкарпет|носки|піжам|футболк|шорт|сукн|плаття|купальник|база для індивід|льон|summer|літн|зажим|затискач|ремін|гаманец|брелок', re.I)
CLOTH = r'худі|худи|світшот|свитшот|зіп|зип|толстовк|кенгуру|штан|джинс|брюк|карго|джогер|жилет|жилетк|безрукав|куртк|ветровк|вітрівк|пуховик|парк[аи]|бомбер|анорак|костюм|кофт|светр|гольф|лонгслів'
def category(title, cats):
    t = (title + ' ' + ' '.join(cats)).lower()
    try:
        from categorize import guess
        g = guess(title)
        if g: return g
    except ImportError:
        pass
    women = bool(re.search(r'жіноч|жін\b|женск|\bжін ', t))
    tl = (title or '').lower()
    # Одяг у назві важливіший за аксесуар в описі чи комплекті (18.12.2026): «Комплект худі+штани+кепка» — костюм,
    # «Худі з принтом військовий у балаклаві» — худі, а не аксесуар.
    cloth = re.search(CLOTH, tl)
    if cloth and re.search(r'комплект|набір|набор|\d\s*в\s*1|\+', tl): return 'women' if women else 'knit'
    if re.search(r'шапк|шарф|снуд|рукавиц|рукавич|бафф|\bбаф|кепк|перчат|мітенк', tl) or (not cloth and re.search(r'шапк|шарф|снуд|рукавиц|рукавич|балаклав|бафф|\bбаф|кепк|перчат|мітенк', t)): return 'acc'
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

# Рядки опису, які не можна показувати покупцю: ціни/дроп, службові примітки постачальника, контакти, заміри.
JUNK = re.compile(r'дроп|drop|ціна|цена|грн|опт|поповнен|оновил|фото|відео|наявн|постачальн|http|@|instagram|telegram|viber|\+?380|\d+\s*см\b|^\W*\d|розмір|замір|заміри|відправ|оплат|накладен|повернен|обмін', re.I)

WARM = re.compile(r'утепл|зим|фліс|флис|пух|хутр|синтепон|холлоф|хутро|термо', re.I)
SUMMER = re.compile(r'літн|на літо|\bлітo\b|\bлето\b|летн|\bліто\b|весну або літо|весну или лето', re.I)
RU = re.compile(r'[ыэъё]', re.I)
DEFECT = re.compile(r'брак|нюанс|уцін|дефект|пляма', re.I)  # розмір з приміткою про брак — не продається

def badge(title, desc, cat):
    t = title + ' ' + desc
    if cat == 'acc': return '🧶 Аксесуар'
    if re.search(r'фліс|флис', t, re.I): return '🔥 На флісі'
    if WARM.search(t): return '❄️ Зима'
    if re.search(r'демі|деми', t, re.I): return '🍂 Демісезон'
    return '🆕 Новинка'

def build_item(x, brand=None, proof=None):
    title = clean(x['title']); title = title[:1].upper() + title[1:]
    cat = category(title, x.get('category', []))
    sizes = [s['title'] for s in x['sizes'] if (s['count'] > 0 or x.get('alwaysInStock')) and not DEFECT.search(s['title'])] or (['Єдиний'] if x.get('alwaysInStock') else [])
    desc = x.get('description', '')
    lines = [clean(l) for l in desc.split('\n')]
    tnorm = clean(x['title']).lower()
    feats = [l for l in lines if 8 < len(l) < 110 and not re.match(r'(артикул|розмір|виробник|матеріал|склад|сезон|утеплювач|ціна)', l, re.I)
             and not JUNK.search(l) and not RU.search(l) and l.lower() != tnorm][:4]
    while len(feats) < 4:
        feats.append(['Якісне пошиття', 'Зручна посадка', 'Тепло в холодну пору', 'Легко поєднується з іншим одягом'][len(feats)])
    material = field(desc, 'матеріал', 'склад', 'тканина')
    if not material or JUNK.search(material) and not re.search(r'\d+\s*%', material): material = 'Уточнюйте в менеджера'
    item = {
        'id': x['id'], 'sku': (x.get('sku') or str(x['id'])).strip(), 'slug': f"{slugify(title)}-{x['id']}", 'cat': cat,
        'name': title, 'price': int(round(x['dropPrice'])) + MARKUP,
        'badge': '✅ Оригінал' if brand else badge(title, desc, cat),
        'sizes': sizes, 'material': material[:120], 'fill': field(desc, 'утеплювач', 'наповнювач') or '—',
        'season': field(desc, 'сезон') or ('Демісезон' if re.search(r'демі|деми|осінь|весна|весн', title + ' ' + desc, re.I) and not re.search(r'утепл|зим|пух|хутр', title + ' ' + desc, re.I) else 'Осінь / зима'), 'lining': field(desc, 'підкладка') or '—',
        'made': field(desc, 'виробник', 'країна') or '—', 'feats': feats,
        'fit': (lambda f: f if f and not re.search(r'дроп|грн|ціна|фото|опт', f, re.I) else 'Стандартна розмірна сітка')(field(desc, 'посадка')),
        'brand': brand, 'origin': 'original' if brand else None,
        'supplier': x.get('vendor'), 'imported': datetime.date.today().isoformat(), 'added': datetime.datetime.now().isoformat(timespec='seconds'),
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
