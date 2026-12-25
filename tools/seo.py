# -*- coding: utf-8 -*-
"""SEO, AI-пошук (AIO) і GEO для URBAN (25.12.2026).

Що робить (викликається з build.py при кожній збірці, тож усе оновлюється само разом із каталогом):
- сторінки категорій /catalog/<адреса>/ — окрема адреса, заголовок, опис і перші 48 товарів прямо в HTML;
- готові картки товарів у HTML головної (Google і AI-боти бачать товари без JavaScript);
- запитання й кроки доставки на головній — у HTML, плюс розмітка FAQPage і OnlineStore;
- сторінки «Доставка та оплата», «Обмін і повернення», «Про магазин», «Політика конфіденційності»;
- llms.txt (короткий довідник магазину для ChatGPT, Perplexity, Gemini, Claude) і robots.txt.
Усі тексти — лише справжні умови магазину (без вигаданих відгуків, рейтингів, знижок).
"""
import html, json, os, re

e = lambda s: html.escape(str(s), quote=True)
fmt = lambda n: f'{n:,}'.replace(',', ' ')
SITE = 'https://urbangrid.com.ua'
PHONE, PHONE_H = '+380974524435', '+38 (097) 452-44-35'
TG_CHANNEL, INSTAGRAM, TG_CHAT = 'https://t.me/urbangrid_ua', 'https://www.instagram.com/urban__ua/', 'https://t.me/+380974524435'
J = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')

# Адреси категорій (латиницею, як вимовляється українською). Ключ категорії в catalog.py не змінюється.
CAT_SLUG = {
    'men-jackets': 'cholovichi-zymovi-kurtky',
    'leather': 'shkiriani-kurtky-ta-dublianky',
    'women': 'zhinochyi-odiah',
    'vests': 'cholovichi-zhylety',
    'knit': 'kostiumy-ta-komplekty',
    'sweaters': 'svetry-dzhempery-ta-kofty',
    'pants': 'utepleni-dzhynsy-ta-shtany',
    'hoodies': 'khudi-ta-svitshoty-na-flisi',
    'acc': 'aksesuary',
}
cat_url = lambda k: f'/catalog/{CAT_SLUG[k]}/'

# Короткий опис категорії (1–2 речення): що в ній є. Лише загальні факти без обіцянок.
CAT_ABOUT = {
    'men-jackets': 'Чоловічі зимові та демісезонні куртки: стьобані, парки, пуховики, бомбери, зокрема великих розмірів.',
    'leather': 'Чоловічі шкіряні куртки, куртки з еко-шкіри й замші, косухи, бомбери та дублянки, є моделі на хутрі.',
    'women': 'Жіночий теплий одяг на осінь і зиму: костюми, куртки, светри, худі та штани.',
    'vests': 'Чоловічі утеплені жилети й жилетки на осінь і зиму, є великі розміри.',
    'knit': 'Теплі костюми та комплекти: флісові худі зі штанами, набори з жилеткою, вітрівкою чи кепкою.',
    'sweaters': 'Светри, джемпери, гольфи, лонгсліви та кофти, зокрема новорічні светри з орнаментом.',
    'pants': 'Утеплені штани, джинси й брюки: на флісі, спортивні та класичні моделі на холодну погоду.',
    'hoodies': 'Худі, зіп-худі та світшоти на флісі: базові однотонні та з принтами.',
    'acc': 'Теплі аксесуари: шапки, кепки, рукавички та комплекти з шапкою, бафом і рукавичками.',
}

SIZE_ORDER = ['XXXS', 'XXS', 'XS', 'S', 'M', 'L', 'XL', '2XL', '3XL', '4XL', '5XL', '6XL', '7XL', '8XL', '9XL', '10XL', '11XL', '12XL', '13XL']

def plural(n, one, few, many):
    return one if n % 10 == 1 and n % 100 != 11 else few if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else many

def size_span(lst):
    """«від S до 5XL» з літерних розмірів; якщо їх немає — None."""
    have = {str(s).upper().replace('XXXL', '3XL').replace('XXL', '2XL') for p in lst for s in p['sizes']}
    lett = [s for s in SIZE_ORDER if s in have]
    if len(lett) >= 2:
        return f'від {lett[0]} до {lett[-1]}'
    return None

# ---------- Умови магазину (одне джерело для FAQ, сторінок, llms.txt) ----------
def facts(prepay):
    return {
        'delivery': f'Доставка Новою Поштою по всій Україні, лише у відділення (поштомати недоступні). Відправляємо в день замовлення або наступного дня, доставка займає 1–3 дні.',
        'payment': f'Доставку ({prepay} грн) оплачуєте наперед — реквізити надішле менеджер після підтвердження замовлення. За товар платите тільки після огляду й примірки у відділенні Нової Пошти (накладений платіж).',
        'returns': 'Обмін і повернення протягом 14 днів з моменту отримання згідно із Законом України «Про захист прав споживачів», якщо річ не була у вжитку, збережено товарний вигляд, бирки й комплектацію.',
        'hours': 'Менеджер на звʼязку щодня з 09:00 до 21:00, без вихідних.',
        'contacts': f'Телефон, Viber і Telegram: {PHONE_H}.',
    }

def faq(prepay):
    return [
        ('Чи потрібна передоплата?', f'Лише за доставку — {prepay} грн. Так ми впевнені, що посилку заберуть, і можемо тримати низькі ціни. Реквізити надішле менеджер після підтвердження замовлення. За сам товар платите тільки після огляду й примірки у відділенні Нової Пошти.'),
        ('Чи можна приміряти перед оплатою?', 'Так. Ви приміряєте річ у відділенні Нової Пошти й оплачуєте товар, лише якщо все підійшло.'),
        ('Як підібрати розмір?', 'На кожній сторінці товару є розмірна сітка та підказки. Не впевнені — напишіть у Telegram або Viber свій зріст і вагу, підкажемо за кілька хвилин.'),
        ('Скільки йде доставка?', 'Відправляємо в день замовлення або наступного дня. Доставка Новою Поштою займає 1–3 дні.'),
        ('Чи можна повернути товар?', 'Так, протягом 14 днів згідно із Законом України «Про захист прав споживачів», якщо товар зберіг вигляд і комплектацію.'),
        ('Як замовити кілька товарів одразу?', 'Оберіть розмір на сторінці товару, додайте в кошик і оформіть одне замовлення.'),
        ('Куди доставляєте?', 'По всій Україні у відділення Нової Пошти. У поштомати доставки немає.'),
        ('Як звʼязатися з магазином?', f'Телефон, Viber і Telegram: {PHONE_H}. Менеджер відповідає щодня з 09:00 до 21:00.'),
    ]

STEPS_ICONS = [('shopping-cart', 'Замовлення', 'Додаєте товари в кошик або замовляєте в 1 клік зі сторінки товару.'),
               ('phone-call', 'Підтвердження', 'Менеджер підтвердить замовлення, надішле реквізити для оплати доставки й відповість на запитання в зручному месенджері.'),
               ('truck', 'Швидка відправка', 'Доставка Новою Поштою за 1–3 дні по всій Україні.'),
               ('wallet', 'Оплата після примірки', 'Доставку оплачуєте наперед, а за товар — тільки у відділенні Нової Пошти після огляду. Обмін та повернення — 14 днів.')]

def faq_html(items):
    """Та сама розмітка, що й у JS головної (index.html), щоб нічого не «стрибало»."""
    return ''.join(f'''
    <div class="faq-item bg-white rounded-2xl border border-slate-200">
      <button type="button" class="faq-btn w-full flex items-center justify-between gap-4 text-left p-5 font-semibold text-graphite" aria-expanded="false">
        {e(q)}<i data-lucide="plus" class="faq-icon w-5 h-5 shrink-0 text-fire-600 transition-transform"></i>
      </button>
      <div class="faq-body"><div class="overflow-hidden"><p class="px-5 pb-5 text-slate-600">{e(a)}</p></div></div>
    </div>''' for q, a in items)

def steps_html():
    return ''.join(f'''
    <div class="relative flex gap-4 sm:block bg-cream rounded-2xl p-5 sm:p-6 border border-slate-100">
      <span class="absolute top-3 right-4 font-display font-extrabold text-3xl sm:text-4xl text-slate-200">{i + 1}</span>
      <div class="shrink-0 w-12 h-12 rounded-xl bg-buy-600 text-white grid place-items-center"><i data-lucide="{icon}" class="w-6 h-6"></i></div>
      <div class="pr-6 sm:pr-0">
        <h3 class="sm:mt-4 font-display font-bold text-base sm:text-lg text-graphite">{e(t)}</h3>
        <p class="mt-1 sm:mt-2 text-slate-600 text-sm">{e(x)}</p>
      </div>
    </div>''' for i, (icon, t, x) in enumerate(STEPS_ICONS))

def faq_ld(items):
    return {'@context': 'https://schema.org', '@type': 'FAQPage',
            'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}

def return_policy():
    return {'@type': 'MerchantReturnPolicy', 'applicableCountry': 'UA', 'returnPolicyCountry': 'UA',
            'returnPolicyCategory': 'https://schema.org/MerchantReturnFiniteReturnWindow', 'merchantReturnDays': 14,
            'returnMethod': 'https://schema.org/ReturnByMail', 'merchantReturnLink': SITE + '/obmin-ta-povernennia/'}

def shipping(prepay):
    """Доставка для розмітки товару: Нова Пошта по Україні, {prepay} грн, обробка 0–1 день, у дорозі 1–3 дні."""
    return {'@type': 'OfferShippingDetails',
            'shippingRate': {'@type': 'MonetaryAmount', 'value': str(prepay), 'currency': 'UAH'},
            'shippingDestination': {'@type': 'DefinedRegion', 'addressCountry': 'UA'},
            'deliveryTime': {'@type': 'ShippingDeliveryTime',
                             'handlingTime': {'@type': 'QuantitativeValue', 'minValue': 0, 'maxValue': 1, 'unitCode': 'DAY'},
                             'transitTime': {'@type': 'QuantitativeValue', 'minValue': 1, 'maxValue': 3, 'unitCode': 'DAY'}}}

def store_ld(prepay):
    return {'@context': 'https://schema.org', '@type': 'OnlineStore', '@id': SITE + '/#store', 'name': 'URBAN',
            'alternateName': 'URBAN — зимовий одяг', 'url': SITE + '/',
            'description': 'Інтернет-магазин зимового й демісезонного одягу для чоловіків і жінок з доставкою Новою Поштою по Україні та оплатою товару після примірки.',
            'logo': SITE + '/assets/img/favicon.png', 'image': SITE + '/assets/img/og-urban.jpg',
            'telephone': PHONE, 'areaServed': {'@type': 'Country', 'name': 'Україна'}, 'currenciesAccepted': 'UAH',
            'sameAs': [TG_CHANNEL, INSTAGRAM],
            'contactPoint': {'@type': 'ContactPoint', 'telephone': PHONE, 'contactType': 'customer service',
                             'availableLanguage': ['uk', 'ru'], 'areaServed': 'UA',
                             'hoursAvailable': {'@type': 'OpeningHoursSpecification',
                                                'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
                                                'opens': '09:00', 'closes': '21:00'}},
            'hasMerchantReturnPolicy': return_policy()}

def website_ld():
    return {'@context': 'https://schema.org', '@type': 'WebSite', '@id': SITE + '/#website', 'name': 'URBAN', 'url': SITE + '/',
            'inLanguage': 'uk', 'publisher': {'@id': SITE + '/#store'},
            'potentialAction': {'@type': 'SearchAction', 'target': SITE + '/?q={search_term_string}', 'query-input': 'required name=search_term_string'}}

# ---------- Картка товару (точна копія productCard із shop.js) ----------
HEART = '<svg class="vx-heart" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.8 4.5c2.1 0 3.6 1.1 5.2 3 1.6-1.9 3.1-3 5.2-3 3.8 0 5.9 3.9 4.4 7.3C19.5 16.4 12 21 12 21z"/></svg>'

def card(it, cats_short, eager=False):
    """it — запис із products.js (build.items()). eager — перші фото без відкладеного завантаження."""
    sz = it.get('sizes') or []
    cat = it.get('brandName') if it.get('brand') else cats_short.get(it['cat'], '')
    lz = ('fetchpriority="high"' if eager == 'first' else 'decoding="async"') if eager else 'loading="lazy"'
    tags = '<span class="vx-tags"><i class="vx-new">Новинка</i></span>' if it.get('isNew') else ''
    img2 = f'<img src="{e(it["image2"])}" alt="" width="600" height="600" loading="lazy" class="vx-ph2">' if it.get('image2') else ''
    more = f'<em>+{len(sz) - 4}</em>' if len(sz) > 4 else ''
    return (f'<div class="vx-card" data-slug="{e(it["slug"])}"><div class="vx-ph">'
            f'<a href="{e(it["url"])}" tabindex="-1" aria-hidden="true"><img src="{e(it["image"])}" alt="{e(it["name"])}" width="600" height="600" {lz}>{img2}</a>'
            f'{tags}<button type="button" class="vx-fav js-fav" data-fav="{e(it["slug"])}" aria-pressed="false" aria-label="Додати в обране">{HEART}</button>'
            f'<button type="button" class="vx-qv js-qv" data-qv="{e(it["slug"])}">Швидкий перегляд</button></div>'
            f'<a href="{e(it["url"])}" class="vx-cb"><span class="vx-meta"><b>{e(cat)}</b><small>арт. {e(it.get("art") or it["sku"])}</small></span>'
            f'<span class="vx-nm">{e(it["name"])}</span><span class="vx-szs">{"".join(f"<i>{e(x)}</i>" for x in sz[:4])}{more}</span>'
            f'<span class="vx-pr">{fmt(it["price"])} ₴</span></a></div>')

def cards(items, cats_short, n=48):
    return ''.join(card(it, cats_short, eager='first' if i == 0 else i < 4) for i, it in enumerate(items[:n]))

def put(s, marker, inner):
    """Вставити вміст між <!--marker--> і <!--/marker-->."""
    a, b = f'<!--{marker}-->', f'<!--/{marker}-->'
    if a not in s:
        raise SystemExit(f'seo.py: немає маркера {a} в index.html')
    i, j = s.index(a) + len(a), s.index(b)
    return s[:i] + inner + s[j:]

def item_list_ld(items, name):
    return {'@type': 'ItemList', 'name': name, 'numberOfItems': len(items),
            'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': SITE + it['url'], 'name': it['name']} for i, it in enumerate(items[:48])]}

def crumbs_ld(pairs):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList',
            'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(pairs)]}

def ld_tag(o):
    return f'<script type="application/ld+json">{J(o)}</script>'

# ---------- Головна ----------
def home(s, items, cats_short, prepay):
    s = put(s, 'ssr', cards(items, cats_short))
    s = put(s, 'ssr-faq', faq_html(faq(prepay)))
    s = put(s, 'ssr-steps', steps_html())
    lds = [store_ld(prepay), website_ld(), faq_ld(faq(prepay)),
           {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Каталог одягу URBAN', 'url': SITE + '/', 'inLanguage': 'uk',
            'isPartOf': {'@id': SITE + '/#website'}, 'mainEntity': item_list_ld(items, 'Каталог одягу URBAN')}]
    s = put(s, 'ld', '\n  ' + '\n  '.join(ld_tag(o) for o in lds) + '\n  ')
    return s

def _head_meta(s, title, desc, url, og_image=None):
    s = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(desc)}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{SITE}{url}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(title)}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(desc)}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{SITE}{url}">', s, count=1)
    if og_image:
        s = re.sub(r'<meta property="og:image" content="[^"]*">\s*<meta property="og:image:width" content="\d+">\s*<meta property="og:image:height" content="\d+">',
                   f'<meta property="og:image" content="{SITE}{og_image}">', s, count=1)
    return s

# ---------- Сторінки категорій ----------
def category_pages(root, index_html, items, CATS, prepay):
    cats_short = {k: v[1] for k, v in CATS.items()}
    out = []
    for k, (long_name, short_name) in CATS.items():
        lst = [it for it in items if it['cat'] == k]
        if not lst:
            continue
        n, lo, hi = len(lst), min(it['price'] for it in lst), max(it['price'] for it in lst)
        span = size_span(lst)
        url = cat_url(k)
        title = f'{long_name} — купити в Україні від {fmt(lo)} грн | URBAN'
        desc = (f'{long_name} в інтернет-магазині URBAN: {n} {plural(n, "модель", "моделі", "моделей")} в наявності, ціни {fmt(lo)}–{fmt(hi)} грн'
                + (f', розміри {span}' if span else '') + '. Примірка перед оплатою, доставка Новою Поштою 1–3 дні, обмін 14 днів.')
        intro = (f'<div class="vx-cintro"><p>{e(CAT_ABOUT.get(k, ""))} Зараз у наявності {n} {plural(n, "модель", "моделі", "моделей")} '
                 f'за цінами від {fmt(lo)} до {fmt(hi)} грн' + (f', розміри {e(span)}' if span else '') + '.</p>'
                 f'<p>Доставка Новою Поштою по всій Україні за 1–3 дні. Наперед оплачуєте лише доставку ({prepay} грн), за річ — після огляду й примірки у відділенні. Обмін і повернення — 14 днів.</p></div>')
        s = _head_meta(index_html, title, desc, url, og_image=lst[0]['image'].split('?')[0])
        s = put(s, 'ssr', cards(lst, cats_short))
        s = s.replace('<h1 id="catalogTitle">Каталог одягу</h1>', f'<h1 id="catalogTitle">{e(long_name)}</h1>', 1)
        crumbs_nav = f'<nav class="vx-crumbs vx-ccrumbs" aria-label="Навігація"><a href="/">Головна</a><i data-lucide="chevron-right"></i><b>{e(long_name)}</b></nav>'
        s = s.replace('<div class="vx-title">', crumbs_nav + '\n        <div class="vx-title">', 1)
        s = s.replace('<div id="catFilter"', intro + '\n        <div id="catFilter"', 1)
        lds = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': long_name, 'description': desc, 'url': SITE + url, 'inLanguage': 'uk',
                'isPartOf': {'@id': SITE + '/#website'}, 'mainEntity': item_list_ld(lst, long_name)},
               crumbs_ld([('Головна', '/'), (long_name, url)])]
        s = put(s, 'ld', '\n  ' + '\n  '.join(ld_tag(o) for o in lds) + '\n  ')
        boot = f'<script>window.URBAN_CAT = {json.dumps(k)}; window.URBAN_CAT_H1 = {json.dumps(long_name, ensure_ascii=False)};</script>\n  '
        s = s.replace('<script src="/assets/products.js', boot + '<script src="/assets/products.js', 1)
        d = os.path.join(root, 'catalog', CAT_SLUG[k]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
        out.append(url)
    # /catalog/ без категорії — на головну (каталог там)
    d = os.path.join(root, 'catalog'); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(
        '<!DOCTYPE html><html lang="uk"><head><meta charset="UTF-8"><title>Каталог — URBAN</title>'
        f'<link rel="canonical" href="{SITE}/"><meta name="robots" content="noindex, follow"><meta http-equiv="refresh" content="0; url=/"></head>'
        '<body><a href="/">Каталог одягу URBAN</a></body></html>')
    return out

# ---------- Інформаційні сторінки ----------
INFO = {
    'dostavka-ta-oplata': 'Доставка та оплата',
    'obmin-ta-povernennia': 'Обмін і повернення',
    'pro-nas': 'Про магазин URBAN',
    'polityka-konfidentsiinosti': 'Політика конфіденційності',
}

def info_body(slug, prepay, cat_links):
    F = facts(prepay)
    if slug == 'dostavka-ta-oplata':
        return f'''<p class="vx-lead">Коротко: доставка Новою Поштою по Україні за 1–3 дні, наперед оплачуєте лише доставку ({prepay} грн), а за товар — після огляду й примірки у відділенні.</p>
      <h2>Доставка</h2>
      <ul><li>Доставляємо Новою Поштою по всій Україні.</li><li>Лише у відділення Нової Пошти — у поштомати доставки немає.</li><li>Відправляємо в день замовлення або наступного дня.</li><li>Посилка йде 1–3 дні.</li><li>Вартість доставки — {prepay} грн.</li></ul>
      <h2>Оплата</h2>
      <ul><li>Доставку ({prepay} грн) оплачуєте наперед: так ми впевнені, що посилку заберуть, і можемо тримати низькі ціни.</li><li>Реквізити для оплати доставки надішле менеджер після підтвердження замовлення.</li><li>За товар платите повну ціну у відділенні Нової Пошти (накладений платіж) — тільки після огляду й примірки.</li></ul>
      <h2>Як оформити замовлення</h2>
      <ol><li>Оберіть розмір на сторінці товару й натисніть «Оформити замовлення» або додайте річ у кошик.</li><li>Вкажіть імʼя, прізвище, телефон, місто й відділення Нової Пошти.</li><li>Менеджер підтвердить замовлення в Telegram або Viber і надішле реквізити для оплати доставки.</li><li>Отримайте посилку, приміряйте й оплатіть товар у відділенні.</li></ol>
      <h2>Питання</h2>
      <p>{e(F['contacts'])} {e(F['hours'])}</p>'''
    if slug == 'obmin-ta-povernennia':
        return f'''<p class="vx-lead">Обміняти або повернути річ можна протягом 14 днів з моменту отримання — згідно із Законом України «Про захист прав споживачів».</p>
      <h2>Примірка до оплати</h2>
      <p>Річ можна оглянути й приміряти у відділенні Нової Пошти. Якщо не підійшла — не платите за товар і не забираєте посилку.</p>
      <h2>Умови обміну й повернення</h2>
      <ul><li>Строк — 14 днів з моменту отримання.</li><li>Річ не була у вжитку, збережено товарний вигляд, бирки й комплектацію.</li><li>Можна обміняти на інший розмір або повернути гроші.</li></ul>
      <h2>Як оформити</h2>
      <p>Напишіть менеджеру в Telegram або Viber ({PHONE_H}) — підкажемо всі кроки й адресу для відправки Новою Поштою. {e(F['hours'])}</p>'''
    if slug == 'pro-nas':
        cats = ''.join(f'<li><a href="{u}">{e(t)}</a></li>' for u, t in cat_links)
        return f'''<p class="vx-lead">URBAN — український інтернет-магазин зимового й демісезонного одягу для чоловіків і жінок. Прямі поставки зі складів в Україні.</p>
      <h2>Що продаємо</h2>
      <ul>{cats}</ul>
      <p>Дитячого одягу в URBAN немає. Каталог оновлюється кілька разів на день: на сайті лише речі, які є в наявності.</p>
      <h2>Умови</h2>
      <ul><li>{e(F['delivery'])} <a href="/dostavka-ta-oplata/">Детальніше про доставку й оплату</a>.</li><li>{e(F['payment'])}</li><li>{e(F['returns'])} <a href="/obmin-ta-povernennia/">Умови обміну й повернення</a>.</li></ul>
      <h2>Контакти</h2>
      <ul><li>Телефон, Viber, Telegram: <a href="tel:{PHONE}">{PHONE_H}</a></li><li>Telegram-канал з новинками: <a href="{TG_CHANNEL}" target="_blank" rel="noopener">@urbangrid_ua</a></li><li>Instagram: <a href="{INSTAGRAM}" target="_blank" rel="noopener">@urban__ua</a></li><li>{e(F['hours'])}</li></ul>'''
    if slug == 'polityka-konfidentsiinosti':
        return '''<p class="vx-lead">Ми збираємо лише імʼя, номер телефону та дані для доставки, які ви залишаєте у формі замовлення.</p>
      <p>Ці дані використовуються виключно для обробки та доставки вашого замовлення. Для прийому заявок ми використовуємо сервіси Google і Telegram, для доставки — Нову Пошту. Іншим третім особам дані не передаються.</p>
      <p>Ви можете попросити видалити ваші дані, звернувшись до нашого менеджера.</p>'''
    return ''

def info_pages(root, index_html, prepay, cat_links):
    """Окремі сторінки з умовами: шапка й футер сайту, текст по центру. Скрипти — як на головній, але відкладені."""
    hd = index_html[:index_html.index('</head>')]
    hd = re.sub(r'<!--ld-->.*?<!--/ld-->', '<!--ld--><!--/ld-->', hd, flags=re.S)
    m_header = re.search(r'<header class="u-header.*?</header>', index_html, re.S).group(0)
    m_footer = re.search(r'<footer class="u-footer[^"]*">.*?</footer>', index_html, re.S).group(0)
    out = []
    for slug, title in INFO.items():
        url = f'/{slug}/'
        body = info_body(slug, prepay, cat_links)
        lead = re.sub(r'<[^>]+>', '', re.search(r'<p class="vx-lead">(.*?)</p>', body, re.S).group(1))
        s = _head_meta(hd, f'{title} — URBAN', html.unescape(lead)[:300], url)
        lds = [{'@context': 'https://schema.org', '@type': 'AboutPage' if slug == 'pro-nas' else 'WebPage', 'name': title, 'url': SITE + url, 'inLanguage': 'uk',
                'isPartOf': {'@id': SITE + '/#website'}, 'about': {'@id': SITE + '/#store'}},
               crumbs_ld([('Головна', '/'), (title, url)])]
        if slug == 'pro-nas':
            lds.append(store_ld(prepay))
        if slug == 'dostavka-ta-oplata':
            lds.append(faq_ld([q for q in faq(prepay) if q[0] in ('Чи потрібна передоплата?', 'Скільки йде доставка?', 'Куди доставляєте?', 'Чи можна приміряти перед оплатою?')]))
        s = put(s, 'ld', '\n  ' + '\n  '.join(ld_tag(o) for o in lds) + '\n  ')
        page = (s + '</head>\n\n<body class="u-theme vx bg-white text-slate-800 font-sans antialiased">\n\n  ' + m_header +
                f'''\n\n  <main id="top" class="vx-w vx-info">
    <nav class="vx-crumbs" aria-label="Навігація"><a href="/">Головна</a><i data-lucide="chevron-right"></i><b>{e(title)}</b></nav>
    <article class="vx-doc">
      <h1>{e(title)}</h1>
      {body}
      <p class="vx-doc-more"><a href="/" class="u-btn u-btn-dark">Перейти до каталогу</a></p>
    </article>
  </main>\n\n  ''' + m_footer +
                '\n  <script>document.addEventListener("DOMContentLoaded",function(){window.lucide&&lucide.createIcons();});</script>\n</body>\n</html>\n')
        d = os.path.join(root, slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page)
        out.append(url)
    return out

# ---------- llms.txt і robots.txt ----------
def llms_txt(items, CATS, prepay):
    F = facts(prepay)
    n = len(items)
    lo, hi = min(it['price'] for it in items), max(it['price'] for it in items)
    cats = []
    for k, (long_name, _) in CATS.items():
        lst = [it for it in items if it['cat'] == k]
        if lst:
            cats.append(f'- [{long_name}]({SITE}{cat_url(k)}): {len(lst)} в наявності, {fmt(min(i["price"] for i in lst))}–{fmt(max(i["price"] for i in lst))} грн. {CAT_ABOUT.get(k, "")}')
    return f'''# URBAN — інтернет-магазин зимового одягу (urbangrid.com.ua)

> Український інтернет-магазин зимового й демісезонного одягу для чоловіків і жінок: куртки, шкіряні куртки й дублянки, худі та світшоти на флісі, костюми, светри, утеплені штани й джинси, жилети, аксесуари. Доставка Новою Поштою по Україні за 1–3 дні, наперед оплачується лише доставка ({prepay} грн), за товар покупець платить після огляду й примірки у відділенні. Обмін і повернення 14 днів.

Зараз у каталозі {n} товарів у наявності, ціни від {fmt(lo)} до {fmt(hi)} грн (ціни в гривнях, UAH). Каталог і наявність розмірів оновлюються кілька разів на день; актуальна ціна й розміри — на сторінці товару. Дитячого одягу немає. Згадка бренду в назві моделі не означає, що це оригінальна продукція бренду: магазин не продає такі речі як оригінал.

## Категорії

{chr(10).join(cats)}

## Умови

- Доставка: {F['delivery']}
- Оплата: {F['payment']}
- Обмін і повернення: {F['returns']}
- Підтримка: {F['contacts']} {F['hours']}

## Сторінки

- [Доставка та оплата]({SITE}/dostavka-ta-oplata/)
- [Обмін і повернення]({SITE}/obmin-ta-povernennia/)
- [Про магазин і контакти]({SITE}/pro-nas/)
- [Політика конфіденційності]({SITE}/polityka-konfidentsiinosti/)

## Дані

- [Карта сайту (усі товари)]({SITE}/sitemap.xml)
- [Товарний фід з цінами й розмірами (XML)]({SITE}/feed.xml)
- [Telegram-канал з новинками]({TG_CHANNEL})
- [Instagram]({INSTAGRAM})
'''

AI_BOTS = ['Googlebot', 'Bingbot', 'OAI-SearchBot', 'ChatGPT-User', 'GPTBot', 'Claude-SearchBot', 'Claude-User', 'ClaudeBot',
           'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot', 'Applebot-Extended', 'DuckAssistBot',
           'meta-externalagent', 'MistralAI-User', 'Amzn-SearchBot']
DISALLOW = ['/cart', '/checkout', '/thank-you', '/thank-you.html', '/api/', '/*?search=*', '/*&search=*', '/*?q=*', '/*&q=*']

def robots_txt():
    rules = ''.join(f'Disallow: {d}\n' for d in DISALLOW)
    return ('# URBAN — urbangrid.com.ua. Пошуковим системам і AI-пошуку (ChatGPT, Claude, Perplexity, Gemini, Copilot) сайт відкритий.\n'
            '# Закрито лише кошик, оформлення, службові адреси й сторінки пошуку.\n'
            'User-agent: *\n' + rules + '\n' +
            ''.join(f'User-agent: {b}\n' for b in AI_BOTS) + 'Allow: /\n' + rules +
            f'\nSitemap: {SITE}/sitemap.xml\n')
