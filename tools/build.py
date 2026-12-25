# -*- coding: utf-8 -*-
"""Генерує сторінки товарів URBAN, products.js, sitemap і XML-фід із catalog.py."""
import html, json, re, sys, os, datetime
sys.path.insert(0, os.path.dirname(__file__))
from catalog import P, CATS
from layout import header, FONT
import brands as BR
import seo as SEO
SHOWN = [p for p in P if not p.get('hidden')]  # сховані (немає в наявності / вручну) — не в каталозі, фіді й sitemap; сторінка лишається

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = sys.argv[1] if len(sys.argv) > 1 else 'hn20261017-v88'
TPL = open(os.path.join(os.path.dirname(__file__), 'template.html'), encoding='utf-8').read()
TODAY = datetime.date.today().isoformat()
NIMG = {}  # id -> кількість фото
IMG_DIR = os.path.join(ROOT, 'assets/img')
for f in os.listdir(IMG_DIR):
    m = re.match(r'w-(\d+)-(\d+)\.webp$', f)
    if m:
        NIMG[int(m.group(1))] = max(NIMG.get(int(m.group(1)), 0), int(m.group(2)))

e = lambda s: html.escape(str(s), quote=True)
fmt = lambda n: f'{n:,}'.replace(',', ' ')
J = lambda o: json.dumps(o, ensure_ascii=False, indent=2)

LOGO_HDR = '''<a href="/" class="inline-flex items-center gap-2 sm:gap-2.5 font-display font-extrabold text-graphite whitespace-nowrap group shrink-0" aria-label="URBAN — зимовий одяг">
        <span class="homenest-logo-badge urban-mark w-9 h-9 shrink-0" aria-hidden="true">U</span>
        <span class="inline-flex items-center text-lg sm:text-xl font-extrabold tracking-[0.18em] leading-none">URBAN</span>
      </a>'''

PHOTO_V = 2  # версія фото: підняти, якщо фото замінено під тими самими іменами (інакше телефони добу показують старі)

def img(p, n=1):
    return f'/assets/img/w-{p["id"]}-{n}.webp?p={PHOTO_V}'

def short(p):
    return ' • '.join(p['feats'][:2])

def is_jacket(p):
    return p['cat'] in ('men-jackets', 'leather') or ('куртк' in p['name'].lower() or 'косух' in p['name'].lower())

def benefits(p):
    b = []
    if p['fill'] not in ('—', ''):
        b.append(['thermometer-snowflake', 'Тепло: ' + p['fill'], 'Утеплення підібране під наш клімат: ' + p['season'].lower() + '.'])
    b.append(['shirt', 'Матеріал', p['material'] + '.'])
    for i, f in enumerate(p['feats'][:3]):
        icon = ['sparkles', 'zap', 'shield-check'][i]
        b.append([icon, f, {
            0: 'Продумана деталь, яка робить річ зручною щодня.',
            1: 'Практичність, яку відчуваєш з першого дня носіння.',
            2: 'Акуратне пошиття та якісна фурнітура.'}[i]])
    b.append(['ruler', 'Розмір', p['fit'] + '. Не впевнені — напишіть нам, підберемо.'])
    return b[:6]

def use_cases(p):
    if p['cat'] in ('pants',):
        return [['building-2', 'Місто', 'Щоденні справи, офіс у стилі casual, прогулянки.'],
                ['snowflake', 'Мороз і вітер', 'Флісова підкладка тримає тепло навіть на зупинці.'],
                ['car', 'Дорога', 'Зручно в машині й у транспорті, не сковує рухи.'],
                ['tent-tree', 'Вихідні', 'Поїздки за місто, прогулянки парком, риболовля.']]
    if p['cat'] == 'acc':
        return [['building-2', 'Місто', 'Щоденний вихід у холодну погоду.'],
                ['snowflake', 'Мороз', 'Щільна вʼязка з вовною гріє вуха й голову.'],
                ['shirt', 'Образ', 'Пасує до курток, пуховиків і дублянок.'],
                ['gift', 'Подарунок', 'Практичний подарунок на свята.']]
    if p['cat'] in ('knit', 'sweaters'):
        return [['house', 'Дім', 'Тепло та комфорт у прохолодній квартирі.'],
                ['building-2', 'Місто', 'Повсякденний образ на прогулянку чи навчання.'],
                ['layers', 'Під куртку', 'Додатковий теплий шар у сильний мороз.'],
                ['dumbbell', 'Активність', 'Ранкова пробіжка, спортзал, вихідні.']]
    return [['building-2', 'Місто', 'Робота, навчання, щоденні справи у холодну пору.'],
            ['snowflake', 'Мороз і вітер', 'Тримає тепло там, де звичайна куртка вже не рятує.'],
            ['car', 'Дорога', 'Зручно за кермом і в громадському транспорті.'],
            ['tent-tree', 'Вихідні', 'Прогулянки, поїздки за місто, свята.']]

def specs(p):
    extra = [['Бренд', BR.name(p['brand'])], ['Походження', 'Оригінал, підтверджено постачальником']] if p.get('brand') and p.get('origin') == 'original' else []
    return extra + [['Артикул', p['art']], ['Категорія', CATS[p['cat']][0]], ['Розміри в наявності', ', '.join(p['sizes'])],
            ['Розмірна сітка', p['fit']], ['Матеріал', p['material']], ['Утеплювач', p['fill']],
            ['Підкладка', p['lining']], ['Сезон', p['season']], ['Країна виробництва', p['made']]]

def faq(p):
    return [['Як підібрати розмір?', f'{e(p["fit"])}. Напишіть нам у Telegram або Viber свій зріст і вагу — підкажемо розмір за кілька хвилин.'],
            ['Чи можна приміряти перед оплатою?', 'Так. Ви оглядаєте та приміряєте річ у відділенні Нової Пошти й оплачуєте лише якщо все підійшло.'],
            ['Що робити, якщо розмір не підійшов?', 'Обміняємо на інший розмір або повернемо гроші протягом 14 днів, якщо річ не була у вжитку та збережено бирки.'],
            ['Скільки йде доставка?', 'Відправляємо в день замовлення або наступного дня. Нова Пошта доставляє за 1–3 дні по всій Україні.'],
            ['Чи відрізняється колір від фото?', 'Ми використовуємо реальні фото, але відтінок може трохи відрізнятися через налаштування екрана.']]

def hero(p):
    n = NIMG.get(p['id'], 1)
    sizes = ''.join(f'<button type="button" class="size-btn" data-size="{e(s)}" aria-pressed="false">{e(s)}</button>' for s in p['sizes'])
    bullets = ''.join(f'''
            <li class="flex gap-3 items-start"><span class="shrink-0 w-9 h-9 rounded-xl bg-orange-100 text-fire-600 grid place-items-center"><i data-lucide="{ic}" class="w-5 h-5"></i></span><span class="pt-1.5">{e(t)}</span></li>''' for ic, t in zip(['snowflake', 'shirt', 'ruler'], [
        (('Утеплювач ' + p['fill'] + '. ') if p['fill'] != '—' else '') + 'Сезон: ' + p['season'] + '.',
        p['material'] + '. ' + p['feats'][0] + '.',
        p['fit'] + '.']))
    return f'''<section class="bg-gradient-to-b from-orange-50 to-white">
      <div class="max-w-6xl mx-auto px-4 pt-6 pb-12 md:py-16 grid md:grid-cols-2 gap-8 md:gap-12 items-center">

        <div class="relative fire-glow order-1 md:order-2">
          <div class="absolute top-3 left-3 z-10 flex flex-col items-start gap-2">
            <span class="bg-fire-600 text-white text-xs font-bold px-3 py-1 rounded-full shadow">{e(p['badge'])}</span>
            <span class="bg-buy-600 text-white text-xs font-bold px-3 py-1 rounded-full shadow">✅ Приміряйте перед оплатою</span>
          </div>
          <div class="relative z-[1] w-full max-w-sm sm:max-w-md mx-auto rounded-3xl shadow-xl aspect-square overflow-hidden bg-slate-100">
            <img src="{img(p)}"
                 alt="{e(p['name'])}" width="1000" height="1000"
                 fetchpriority="high"
                 class="w-full h-full object-cover">
          </div>
        </div>

        <div class="order-2 md:order-1">
          <p class="text-xs font-bold uppercase tracking-wider text-slate-500">{e(CATS[p['cat']][0])} • Арт. {e(p['art'])}</p>
          <h1 class="mt-2 font-display font-extrabold text-[1.75rem] leading-tight sm:text-4xl lg:text-5xl text-graphite">
            {e(p['name'].split(',')[0])}{(', <span class="text-fire-600">' + e(p['name'].split(',', 1)[1].strip()) + '</span>') if ',' in p['name'] else ''}
          </h1>

          <ul class="mt-6 space-y-3">{bullets}
          </ul>

          <div id="sizes" class="mt-6 p-4 sm:p-5 rounded-2xl bg-white border border-orange-100 shadow-sm scroll-mt-24">
            <div class="flex items-center justify-between gap-3">
              <span class="text-sm font-semibold text-slate-700">Оберіть розмір</span>
              <span class="text-xs text-slate-500">в наявності</span>
            </div>
            <div class="size-grid mt-3" role="radiogroup" aria-label="Розмір">{sizes}</div>
            <p class="js-size-error hidden text-sm text-red-600 mt-2">Будь ласка, оберіть розмір</p>
            <div class="mt-5 flex items-end gap-3 flex-wrap">
              <span class="font-display font-extrabold text-4xl text-fire-600">{fmt(p['price'])} грн</span>
              <span class="text-xs font-bold bg-buy-600/10 text-buy-700 px-2 py-1 rounded-md">Оплата після примірки</span>
            </div>
            <a href="#orderForm" class="js-need-size cta-pulse mt-5 flex items-center justify-center gap-2 w-full bg-buy-600 hover:bg-buy-700 text-white font-bold text-base sm:text-lg leading-tight text-center px-4 py-4 rounded-xl transition">
              <i data-lucide="zap" class="w-5 h-5"></i> Замовити зараз
            </a>
            <button type="button" data-add-to-cart="{e(p['slug'])}" class="mt-3 flex items-center justify-center gap-2 w-full min-h-[52px] rounded-xl border-2 border-slate-200 text-graphite font-bold hover:border-fire-500 hover:text-fire-600 transition"><i data-lucide="shopping-cart" class="w-5 h-5"></i> Додати в кошик</button>
            <p class="mt-3 text-center text-sm text-slate-500">Примірка перед оплатою товару • Обмін 14 днів</p>
          </div>
        </div>
      </div>
    </section>'''

def js_block(name, val):
    return f'const {name} = {J(val)};'

def page(p):
    s = TPL
    old_slug = 'nastilnyy-hodynnyk-meteostantsiya-z-proektsiyeyu-chasu-ds-8190'
    url = f'https://urbangrid.com.ua/products/{p["slug"]}/'
    desc = f'{p["name"]}. {p["material"]}. Утеплювач: {p["fill"]}. {fmt(p["price"])} грн, товар оплачуєте після примірки, доставка Новою Поштою.'
    s = re.sub(r'<title>.*?</title>', f'<title>{e(p["name"])} — {fmt(p["price"])} грн | URBAN</title>', s)
    s = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{e(desc)}">', s)
    s = s.replace('<meta name="theme-color" content="#1D4ED8">', '<meta name="theme-color" content="#0F172A">')
    s = re.sub(r'<link rel="canonical" href=".*?">', f'<link rel="canonical" href="{url}">', s)
    s = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{e(p["name"])} — {fmt(p["price"])} грн">', s)
    s = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{e(short(p))}. Примірка перед оплатою.">', s)
    s = re.sub(r'<meta property="og:image" content=".*?">', f'<meta property="og:image" content="https://urbangrid.com.ua{img(p)}">', s)
    s = re.sub(r'<meta property="og:url" content=".*?">', f'<meta property="og:url" content="{url}">', s)
    s = re.sub(r"fbq\('track', 'ViewContent', \{.*?\}\);",
               "fbq('track', 'ViewContent', " + json.dumps({'content_ids': [p['sku']], 'content_type': 'product', 'content_name': p['name'], 'value': p['price'], 'currency': 'UAH'}, ensure_ascii=False) + ");", s)
    s = re.sub(r'hn20261017-v\d+', VER, s)
    # корінь помилки шаблону: другий аргумент $() має бути елементом, а не рядком — інакше скрипт сторінки падає і форма замовлення не працює
    s = s.replace("$('input[name=\"rating\"]', '#reviewForm')", "$('input[name=\"rating\"]', $('#reviewForm'))")
    # Шапка в стилі URBAN (спільна з головною)
    s = re.sub(r'(<!-- =+ БЛОК 1: HEADER =+ -->\s*)<header.*?</header>', lambda m: m.group(1) + header(), s, count=1, flags=re.S)
    s = s.replace('<body class="bg-white text-slate-800 font-sans antialiased">', '<body class="u-theme bg-white text-slate-800 font-sans antialiased">')
    s = s.replace('<link rel="stylesheet" href="/assets/tw.css', FONT + '\n  <link rel="stylesheet" href="/assets/tw.css', 1)
    # Hero
    s = re.sub(r'<section class="bg-gradient-to-b from-orange-50 to-white">.*?</section>', hero(p), s, count=1, flags=re.S)
    # Заголовки секцій
    s = re.sub(r'(<section id="benefits".*?<h2[^>]*>).*?(</h2>\s*<p[^>]*>).*?(</p>)',
               lambda m: m.group(1) + 'Чому варто обрати цю модель' + m.group(2) + 'Коротко про те, що важливо взимку: тепло, матеріали, посадка.' + m.group(3), s, count=1, flags=re.S)
    s = re.sub(r'(<!-- ===================== БЛОК 4: ГАЛЕРЕЯ.*?<h2[^>]*>).*?(</h2>)', lambda m: m.group(1) + 'Фото товару' + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'(<!-- ===================== БЛОК 5: СЦЕНАРІЇ.*?<h2[^>]*>).*?(</h2>)', lambda m: m.group(1) + 'Для яких ситуацій' + m.group(2), s, count=1, flags=re.S)
    s = s.replace('Технічні характеристики', 'Характеристики')
    kit = ''.join(f'''
            <li class="flex items-center gap-3 p-4 rounded-xl bg-cream border border-slate-100"><i data-lucide="{ic}" class="w-6 h-6 text-fire-600"></i> {e(t)}</li>''' for ic, t in [
        ('shirt', p['name']), ('tag', f'Артикул {p["art"]}, фабричні бирки'), ('package', 'Акуратне пакування для відправки')])
    s = re.sub(r'(<h3[^>]*>)Комплектація товару(</h3>\s*<ul class="mt-4 space-y-3">).*?(</ul>)', lambda m: m.group(1) + 'Що ви отримаєте' + m.group(2) + kit + '\n          ' + m.group(3), s, count=1, flags=re.S)
    s = re.sub(r'(<a href="#orderForm" class="mt-6 flex[^>]*>)Замовити за .*? грн(</a>)', lambda m: m.group(1).replace('<a ', '<a ').replace('class="', 'class="js-need-size ', 1) + f'Замовити за {fmt(p["price"])} грн' + m.group(2), s, count=1)
    s = re.sub(r'<p id="feedbackLead"[^>]*>.*?</p>', '<p id="feedbackLead" class="text-center text-slate-500 mt-3">Вже носите цю річ? Поділіться враженнями. Маєте запитання щодо розміру чи доставки — ми швидко відповімо.</p>', s, count=1, flags=re.S)
    # Картка товару у формі замовлення + вибір розміру
    card = f'''<div class="mt-6 p-4 rounded-2xl bg-cream border border-slate-100 flex items-center gap-4">
            <img src="{img(p)}" alt="{e(p['name'])}" class="w-16 h-16 rounded-xl object-cover shrink-0">
            <div class="flex-1 min-w-0">
              <h3 class="font-display font-bold text-sm text-graphite truncate">{e(p['name'])}</h3>
              <p class="text-xs text-slate-500">Артикул: {e(p['art'])} • Розмір: <span class="js-size-label font-semibold text-graphite">не обрано</span></p>
            </div>
            <div class="text-right shrink-0">
              <span class="font-display font-extrabold text-xl sm:text-2xl text-fire-600">{fmt(p['price'])} грн</span>
            </div>
          </div>'''
    i0 = s.index('<!-- Картка товару у формі -->'); i1 = s.index('<form id="orderFormEl"')
    s = s[:i0] + '<!-- Картка товару у формі -->\n          ' + card + '\n\n          ' + s[i1:]
    size_field = '''<div>
              <span class="block text-sm font-semibold text-slate-700">Розмір <span class="text-fire-600">*</span></span>
              <div class="size-grid mt-2" role="radiogroup" aria-label="Розмір">''' + ''.join(f'<button type="button" class="size-btn" data-size="{e(x)}" aria-pressed="false">{e(x)}</button>' for x in p['sizes']) + '''</div>
              <p class="js-error hidden text-xs text-red-600 mt-1" data-for="size">Оберіть розмір</p>
            </div>

            <div>
              <label for="fName"'''
    s = s.replace('<div>\n              <label for="fName"', size_field, 1)
    s = re.sub(r'(<i data-lucide="check-circle" class="w-5 h-5"></i> Підтвердити замовлення — ).*? грн', lambda m: m.group(1) + f'{fmt(p["price"])} грн', s, count=1)
    s = s.replace('Замовте зараз зі знижкою', 'Оформити замовлення')
    # Дивіться також
    s = s.replace(f'data-current="{old_slug}"', f'data-current="{p["slug"]}"')
    s = s.replace(f'data-add-to-cart="{old_slug}"', f'data-add-to-cart="{p["slug"]}"')
    s = s.replace('{ excludeSlug: "' + old_slug + '" }', '{ exclude: "' + p['slug'] + '", limit: 8 }')
    s = s.replace('Усі товари каталогу', 'Увесь каталог')
    # Футер
    s = s.replace('<span class="font-display font-extrabold text-[28vw] md:text-[22vw] tracking-tighter text-white">HomeNest</span>',
                  '<span class="font-display font-extrabold text-[28vw] md:text-[22vw] tracking-tighter text-white">URBAN</span>')
    s = re.sub(r'<span class="homenest-logo-badge w-10 h-10 p-1 shrink-0">.*?</span>', '<span class="homenest-logo-badge urban-mark w-10 h-10 shrink-0" aria-hidden="true">U</span>', s, count=1, flags=re.S)
    s = s.replace('<div class="font-display font-extrabold text-xl text-white">HomeNest <span class="text-fire-600">UA</span></div>',
                  '<div class="font-display font-extrabold text-xl text-white tracking-[0.18em]">URBAN</div>')
    s = s.replace('Товари для затишку та комфорту вашої оселі', 'Теплий одяг для міста та зими')
    s = s.replace('© 2026 HomeNest UA. Всі права захищені.', '© 2026 URBAN. Всі права захищені.')
    s = s.replace('Товар не був у вжитку і не має слідів використання (подряпин, потертостей, сколів).', 'Річ не була у вжитку, не має слідів носіння, збережено бирки.')
    s = s.replace('Збережено повну комплектацію товару та документацію.', 'Збережено повну комплектацію товару.')
    # Стікі-бар
    s = re.sub(r'(<div id="stickyBar".*?<div>\s*)<span class="text-xs text-slate-400 line-through">.*?</span>\s*(<div class="font-display font-extrabold text-2xl text-fire-600 leading-none">).*? грн(</div>)',
               lambda m: m.group(1) + '<span class="text-xs text-slate-500 js-size-label-sticky">Розмір не обрано</span>\n        ' + m.group(2) + f'{fmt(p["price"])} грн' + m.group(3), s, count=1, flags=re.S)
    s = s.replace('<a href="#orderForm" class="cta-pulse flex-1 inline-flex', '<a href="#orderForm" class="js-need-size cta-pulse flex-1 inline-flex')
    # Дані сторінки
    gallery = [[img(p, i), f'{p["name"]} — фото {i}'] for i in range(1, NIMG.get(p['id'], 1) + 1)]
    data = {'PRODUCT': {'name': p['name'], 'sku': p['sku'], 'price': p['price'], 'oldPrice': None, 'sizes': p['sizes'], 'art': p['art'], 'k': src_key(p)},
            'REVIEWS': [], 'BENEFITS': benefits(p), 'GALLERY': gallery, 'USE_CASES': use_cases(p), 'SPECS': specs(p), 'FAQ': faq(p)}
    for k, v in data.items():
        s = re.sub(rf'const {k} = [\[{{].*?\n *[\]}}];', lambda m, k=k, v=v: js_block(k, v), s, count=1, flags=re.S)
    # Розмір у замовленні
    s = s.replace("['name', 'phone', 'npCity'].forEach(hideErr);", "['name', 'phone', 'npCity', 'size'].forEach(hideErr);\n\n    const size = window.getSelectedSize ? window.getSelectedSize() : '';\n    if (!size) showErr('size');")
    s = s.replace("      product_name: PRODUCT.name,\n      product_sku: PRODUCT.sku,\n      price: PRODUCT.price,",
                  "      product_name: PRODUCT.name + ' — розмір ' + size,\n      product_sku: PRODUCT.sku,\n      size,\n      price: PRODUCT.price,")
    s = s.replace("      comment: $('#fComment').value.trim(),", "      comment: ('Розмір: ' + size + '. ' + $('#fComment').value.trim()).trim(),")
    s = s.replace('<script src="/assets/cart.js?v=' + VER + '" defer></script>', '<script src="/assets/cart.js?v=' + VER + '" defer></script>\n  <script src="/assets/size.js?v=' + VER + '" defer></script>')
    s = s.replace('/* Meta Pixel: подія Contact */', '/* Meta Pixel: подія Contact */')
    assert 'HomeNest' not in s.replace('homenest-logo', ''), p['slug']
    assert old_slug not in s, p['slug']
    assert 'Перевірена покупка' in s  # шаблон відгуків лишається, але REVIEWS порожній
    return s

def is_new(p):
    """Позначка «Новинка»: товар додано на сайт за останні 7 днів (поле added / imported)."""
    d = (p.get('added') or p.get('imported') or '')[:10]
    try:
        return (datetime.date.today() - datetime.date.fromisoformat(d)).days <= 7
    except ValueError:
        return False

def seasons(p):
    """Сезон для фільтра каталогу: winter / demi (річ «осінь / зима» потрапляє в обидва)."""
    t = f"{p.get('season') or ''} {p.get('badge') or ''}".lower()
    out = (['winter'] if re.search(r'зим|фліс', t) else []) + (['demi'] if re.search(r'демі|осін|весн', t) else [])
    return out or ['demi']

_CHARTS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'size_charts.json'), encoding='utf-8'))['charts']
_SLUGS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'mydrop_slugs.json'), encoding='utf-8'))['slugs']

def src_key(p):
    """Посилання на товар у MyDrop для замовлення в Telegram (закодоване, щоб у коді сайту не читалося відкритим текстом)."""
    import base64
    sl = _SLUGS.get(p.get('supplier') or '')
    if not sl or not str(p.get('id', '')).isdigit():
        return None
    return base64.b64encode(f"https://mydrop.com.ua/{sl}/p/{p['id']}"[::-1].encode()).decode()

def vsku(p):
    v = str(p.get('vsku') or '').strip()
    return v if v and v != str(p['id']) else None

def items():
    """Записи для products.js (і для готових карток у HTML — tools/seo.py) — у порядку каталогу."""
    _PINSET = {str(x).upper() for x in json.load(open(os.path.join(ROOT, 'tools/data/settings.json'), encoding='utf-8')).get('pinned', [])}
    items = []
    for p in SHOWN:
        items.append({'slug': p['slug'], 'sku': p['sku'], 'name': p['name'], 'short': short(p), 'price': p['price'], 'oldPrice': None,
                      'badge': p['badge'], 'cat': p['cat'], 'sizes': p['sizes'], 'image': img(p), 'image2': img(p, 2) if NIMG.get(p['id'], 1) > 1 else None, 'url': f'/products/{p["slug"]}/',
                      'brand': p.get('brand'), 'brandName': BR.name(p.get('brand')), 'origin': p.get('origin'),
                      'isNew': is_new(p), 'seasons': seasons(p), 'art': p['art'], 'k': src_key(p), 'pinned': str(p['sku']).upper() in _PINSET})
    return items

ITEMS = None
def get_items():
    global ITEMS
    if ITEMS is None:
        ITEMS = items()
    return ITEMS

def products_js():
    items = get_items()
    head = '''/* ==========================================================
   КАТАЛОГ ТОВАРІВ URBAN (зимовий одяг)
   Один блок = один товар. З цього списку автоматично будуються
   головна сторінка (каталог), блок «Дивіться також» і кошик.

   slug     — коротка унікальна назва латиницею (= папка сторінки в /products/)
   sku      — артикул постачальника (MyDrop, R.A drop)
   name     — назва товару
   short    — 1 рядок про головні переваги
   price    — ціна продажу, грн (рекомендована ціна постачальника)
   oldPrice — стара ціна, грн (лише якщо справді була; інакше null)
   badge    — коротка позначка на фото
   cat      — категорія (див. window.CATEGORIES)
   sizes    — розміри в наявності
   image    — головне фото
   url      — адреса сторінки товару
   ========================================================== */
'''
    cats = {k: v[1] for k, v in CATS.items()}
    _st = json.load(open(os.path.join(ROOT, 'tools/data/settings.json'), encoding='utf-8'))
    head += 'window.URBAN_PAY = ' + json.dumps({'prepay': int(_st.get('prepay', 150)), 'jar': _st.get('pay_jar', '')}, ensure_ascii=False) + ';\n'
    head += 'window.HERO_SLUGS = ' + json.dumps(_st.get('hero', []), ensure_ascii=False) + ';  // фото банера головної (settings.json → hero), не залежать від закріплення\n'
    head += 'window.CAT_BANNERS = ' + json.dumps(_st.get('cat_banners', {}), ensure_ascii=False) + ';  // фото банерів категорій (settings.json → cat_banners), вибрані вручну без чужих логотипів\n'
    head += 'window.CAT_URLS = ' + json.dumps({k: SEO.cat_url(k) for k in CATS if k in SEO.CAT_SLUG}, ensure_ascii=False) + ';  // окремі сторінки категорій (tools/seo.py)\n'
    head += 'window.BRANDS = ' + json.dumps({k: v[0] for k, v in BR.BRANDS.items()}, ensure_ascii=False) + ';\n'
    # Компактно (19.12.2026, швидкість): без відступів, без порожніх полів і без url — url відновлюється нижче з slug.
    slim = [{k: v for k, v in it.items() if k != 'url' and v not in (None, False, '', [])} for it in items]
    tail = 'window.PRODUCTS.forEach(function(p){p.url=p.url||"/products/"+p.slug+"/";if(p.oldPrice===undefined)p.oldPrice=null;if(!p.sizes)p.sizes=[];});\n'
    return head + 'window.CATEGORIES = ' + json.dumps(cats, ensure_ascii=False, separators=(',', ':')) + ';\nwindow.PRODUCTS = ' + json.dumps(slim, ensure_ascii=False, separators=(',', ':')) + ';\n' + tail

def sitemap():
    # 25.12.2026: + сторінки категорій і умов; сторінки брендів — лише ті, де є товари (порожні закриті від індексації)
    used = [k for k in CATS if k in SEO.CAT_SLUG and any(p['cat'] == k for p in SHOWN)]
    urls = ['https://urbangrid.com.ua/'] + [SEO.SITE + SEO.cat_url(k) for k in used] + \
        [f'{SEO.SITE}/{x}/' for x in SEO.INFO] + [f'https://urbangrid.com.ua/products/{p["slug"]}/' for p in SHOWN] + \
        [f'https://urbangrid.com.ua/brands/{b}/' for b in BR.BRANDS if any(p.get('brand') == b for p in SHOWN)]
    body = ''.join(f'''  <url>
    <loc>{u}</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>{'daily' if i == 0 else 'weekly'}</changefreq>
    <priority>{'1.0' if i == 0 else '0.9'}</priority>
  </url>
''' for i, u in enumerate(urls))
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + '</urlset>\n'

def feed():
    """XML-фід для каталогу Meta / Google Merchant (формат RSS 2.0 + g:)."""
    items = ''
    for p in SHOWN:
        items += f'''    <item>
      <g:id>{e(p['sku'])}</g:id>
      <g:title>{e(p['name'])}</g:title>
      <g:description>{e(p['name'] + '. ' + p['material'] + '. Утеплювач: ' + p['fill'] + '. Сезон: ' + p['season'] + '. Артикул: ' + p['art'] + '. Розміри: ' + ', '.join(p['sizes']) + '.')}</g:description>
      <g:link>https://urbangrid.com.ua/products/{p['slug']}/</g:link>
      <g:image_link>https://urbangrid.com.ua{img(p)}</g:image_link>
{''.join(f'      <g:additional_image_link>https://urbangrid.com.ua{img(p, i)}</g:additional_image_link>' + chr(10) for i in range(2, NIMG.get(p['id'], 1) + 1))}      <g:availability>in stock</g:availability>
      <g:price>{p['price']}.00 UAH</g:price>
      <g:condition>new</g:condition>
      <g:brand>{e(BR.name(p['brand'])) if p.get('brand') else 'URBAN'}</g:brand>
      <g:mpn>{e(p['art'])}</g:mpn>
      <g:product_type>{e(CATS[p['cat']][0])}</g:product_type>
      <g:google_product_category>1604</g:google_product_category>
      <g:gender>{'female' if p['cat'] == 'women' else 'male'}</g:gender>
      <g:age_group>adult</g:age_group>
      <g:size>{e('/'.join(p['sizes']))}</g:size>
    </item>
'''
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0">
  <channel>
    <title>URBAN — зимовий одяг</title>
    <link>https://urbangrid.com.ua/</link>
    <description>Каталог зимового одягу URBAN</description>
{items}  </channel>
</rss>
'''

def page2(p):
    import page as PG
    faq_items = [[q, a] for q, a in faq(p)]
    import sizes as SZ
    p['_k'], p['_vsku'] = src_key(p), vsku(p)
    p['_chart'] = _CHARTS.get(str(p['id']))
    p['_nimg'] = NIMG.get(p['id'], 1)
    p['_related'] = related_html(p)
    return PG.head(TPL, p, VER, img, CATS, short(p)) + PG.body(p, NIMG.get(p['id'], 1), img, CATS, specs(p), faq_items, SZ.chart(p))

def related_html(p, n=8):
    """«Схожі товари» прямо в HTML (25.12.2026): сусідні за каталогом моделі тієї ж категорії —
    так кожен товар посилається на різні товари, і Google/AI-боти знаходять увесь каталог за посиланнями."""
    its = get_items()
    same = [it for it in its if it['cat'] == p['cat']]
    if p.get('hidden') or not same:
        pick = [it for it in same if it['slug'] != p['slug']][:n]
    else:
        i = next((k for k, it in enumerate(same) if it['slug'] == p['slug']), 0)
        pick = [same[(i + d) % len(same)] for d in range(1, len(same))][:n]
        pick = [it for it in pick if it['slug'] != p['slug']]
    if len(pick) < 4:
        pick += [it for it in its if it['cat'] != p['cat']][:n - len(pick)]
    return ''.join(SEO.card(it, {k: v[1] for k, v in CATS.items()}) for it in pick)

BRAND_ABOUT = {
    'nike': 'Американський спортивний бренд: худі, спортивні костюми, куртки й пуховики для міста та спорту.',
    'adidas': 'Німецький спортивний бренд із фірмовими трьома смужками: костюми, худі, вітрівки.',
    'puma': 'Німецький бренд спортивного та повсякденного одягу.',
    'new-balance': 'Американський бренд, відомий кросівками та спортивним одягом у стилі casual.',
    'the-north-face': 'Американський бренд одягу для активного відпочинку: пуховики, парки, флісові кофти.',
    'columbia': 'Американський бренд одягу для активного відпочинку: куртки, термоодяг, фліс.',
    'tommy-hilfiger': 'Американський бренд у класичному преппі-стилі: светри, худі, куртки.',
    'calvin-klein': 'Американський бренд мінімалістичного одягу: худі, світшоти, джинси.',
    'lacoste': 'Французький бренд із фірмовим крокодилом: поло, светри, спортивні костюми.',
    'hugo-boss': 'Німецький бренд чоловічого одягу: светри, костюми, куртки.',
    'jordan': 'Лінія Nike, присвячена баскетболу: худі, костюми, куртки.',
    'reebok': 'Спортивний бренд: тренувальний і повсякденний одяг.',
    'champion': 'Американський бренд спортивного одягу: худі та світшоти.',
    'ea7': 'Спортивна лінія Emporio Armani: костюми, пуховики, худі.',
}

def brand_pages():
    """Сторінки /brands/<slug>/ — з головної сторінки: шапка, каталог (лише цей бренд), доставка, FAQ, футер."""
    src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    dbp = os.path.join(ROOT, 'tools', 'data', 'mydrop_db.json')
    queue = {}
    if os.path.exists(dbp):
        for r in json.load(open(dbp, encoding='utf-8'))['items'].values():
            if r['group'] == 'brand' and r['status'] in ('unconfirmed', 'replica', 'confirmed'):
                queue[r['brand']] = queue.get(r['brand'], 0) + 1
    for slug, (name, _) in BR.BRANDS.items():
        n = sum(1 for p in SHOWN if p.get('brand') == slug)
        s = src
        title = f'{name} — оригінальний одяг {name} в Україні | URBAN'
        s = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', s, count=1, flags=re.S)
        s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(name)} в магазині URBAN: лише оригінальні речі з підтвердженим походженням. Оплата при отриманні, примірка у відділенні Нової Пошти.">\n  <link rel="canonical" href="https://urbangrid.com.ua/brands/{slug}/">', s, count=1)
        note = (f'{n} ' + ('товар' if n % 10 == 1 and n % 100 != 11 else 'товари' if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else 'товарів') + ' в наявності — оригінал, походження підтверджено постачальником') if n else \
               'Скоро: товари зʼявляться, щойно постачальник підтвердить їхню оригінальність документами'
        hero = f'''<section class="u-bhero"><div class="u-bhero-in">
      <div class="u-bhero-crumbs"><a href="/">Головна</a> / {e(name)}</div>
      <h1>{e(name)}</h1>
      <p>{e(BRAND_ABOUT.get(slug, ''))} У URBAN брендові речі продаються лише з підтвердженим походженням: ми не видаємо копії за оригінал.</p>
      <span class="u-bhero-note">{e(note)}</span>
    </div></section>'''
        s = s.replace('<link rel="canonical" href="https://urbangrid.com.ua/">', '', 1)  # у сторінки бренду своя адреса (вище), без другої
        s = re.sub(r'<!--ld-->.*?<!--/ld-->', '<!--ld--><!--/ld-->', s, count=1, flags=re.S)
        if not n:  # порожня сторінка бренду — не показувати в Google (25.12.2026)
            s = s.replace('<link rel="canonical"', '<meta name="robots" content="noindex, follow">\n  <link rel="canonical"', 1)
        s = s[:s.index('<!-- ============ ГОЛОВНИЙ БАНЕР')] + hero + '\n\n    ' + s[s.index('<!-- КАТАЛОГ -->'):]
        s = s.replace('<h2 class="u-section-title">Бренди</h2>', '<h2 class="u-section-title">Інші бренди</h2>', 1)
        soon = f'''<section id="brandSoon" class="u-bsoon hidden"><h2>Поки товари {e(name)} на перевірці — подивіться наш одяг</h2><div id="brandSoonGrid" class="grid grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-3 sm:gap-6"></div></section>'''
        s = s.replace('<!-- КАТАЛОГ -->', soon + '\n\n    <!-- КАТАЛОГ -->', 1)
        boot = f'''<script>window.URBAN_BRAND = {json.dumps(slug)};
  window.URBAN_BRAND_EMPTY = function (total) {{ var b = document.getElementById('brandSoon'); if (!b || total) return; b.classList.remove('hidden'); document.getElementById('catalog').classList.add('hidden'); if (window.renderProducts) renderProducts(document.getElementById('brandSoonGrid'), {{ brand: 'none', limit: 12 }}); }};</script>
  '''
        s = s.replace('<script src="/assets/products.js', boot + '<script src="/assets/products.js', 1)
        d = os.path.join(ROOT, 'brands', slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)

def sync_nav():
    """Меню шапки й футера = категорії, у яких зараз є товари (оновлюється при кожній збірці),
    плюс та сама шапка/футер на головній (index.html)."""
    import layout
    used = [k for k in CATS if any(p['cat'] == k for p in SHOWN)]
    if used:
        layout.NAV[:] = [(SEO.cat_url(k) if k in SEO.CAT_SLUG else f'/?cat={k}#catalog', CATS[k][1]) for k in used] + [('/#catalog', 'Усі товари')]
    else:
        layout.NAV[:] = [('/#catalog', 'Каталог')]
    f = os.path.join(ROOT, 'index.html'); s = open(f, encoding='utf-8').read()
    s = re.sub(r'<header class="u-header.*?</header>', lambda m: layout.header(), s, count=1, flags=re.S)
    s = re.sub(r'<footer class="u-footer[^"]*">.*?</footer>', lambda m: layout.footer(), s, count=1, flags=re.S)
    open(f, 'w', encoding='utf-8').write(s)

if __name__ == '__main__':
    sync_nav()
    missing = [p['id'] for p in P if p['id'] not in NIMG]
    if missing:
        print('НЕМАЄ ФОТО:', missing); sys.exit(1)
    for p in P:
        d = os.path.join(ROOT, 'products', p['slug']); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page2(p))
    open(os.path.join(ROOT, 'assets/products.js'), 'w', encoding='utf-8').write(products_js())
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sitemap())
    open(os.path.join(ROOT, 'feed.xml'), 'w', encoding='utf-8').write(feed())
    # SEO / AI (25.12.2026): готові картки й FAQ у HTML головної, сторінки категорій і умов, llms.txt, robots.txt
    _prepay = int(json.load(open(os.path.join(ROOT, 'tools/data/settings.json'), encoding='utf-8')).get('prepay', 150))
    _f = os.path.join(ROOT, 'index.html')
    _idx = SEO.home(open(_f, encoding='utf-8').read(), get_items(), {k: v[1] for k, v in CATS.items()}, _prepay)
    open(_f, 'w', encoding='utf-8').write(_idx)
    brand_pages()
    SEO.category_pages(ROOT, _idx, get_items(), CATS, _prepay)
    _cl = [(SEO.cat_url(k), CATS[k][0]) for k in CATS if k in SEO.CAT_SLUG and any(p['cat'] == k for p in SHOWN)]
    SEO.info_pages(ROOT, _idx, _prepay, _cl)
    open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8').write(SEO.llms_txt(get_items(), CATS, _prepay))
    open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf-8').write(SEO.robots_txt())
    print('OK', len(P), 'товарів', VER)
