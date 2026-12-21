# -*- coding: utf-8 -*-
"""Спільна шапка URBAN (з 16.12.2026 — стиль SVIY: біла шапка, великий логотип по центру,
пошук зліва, іконки справа, меню другим рядком; шрифт Unbounded, червоний акцент)."""

NAV = [('/?cat=men-jackets#catalog', 'Куртки'), ('/?cat=leather#catalog', 'Шкіра й дублянки'), ('/?cat=women#catalog', 'Жінкам'),
       ('/?cat=hoodies#catalog', 'Худі'), ('/?cat=pants#catalog', 'Штани'), ('/#catalog', 'Усі товари')]

TG_SVG = '<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M9.78 18.65l.28-4.23 7.68-6.92c.34-.31-.07-.46-.52-.19L7.74 13.3 3.64 12c-.88-.25-.89-.86.2-1.3l15.97-6.16c.73-.33 1.43.18 1.15 1.3l-2.72 12.81c-.19.91-.74 1.13-1.5.71L12.6 16.3l-1.99 1.93c-.23.23-.42.42-.83.42z"/></svg>'

VIBER_SVG = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
HEART_SVG = '''<svg class="vx-heart" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.8 4.5c2.1 0 3.6 1.1 5.2 3 1.6-1.9 3.1-3 5.2-3 3.8 0 5.9 3.9 4.4 7.3C19.5 16.4 12 21 12 21z"/></svg>'''
SEARCH_SVG = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>'

def logo(tag='a'):
    """Логотип: знак «U» + назва + підпис (як у VEXARO, але свій)."""
    return (f'<a href="/" class="vx-logo" aria-label="URBAN — зимовий одяг, на головну"><span class="vx-mark" aria-hidden="true">U{HAT if NY else ""}</span>'
            '<span class="vx-name"><b>URBAN</b><small>Теплий одяг для міста</small></span></a>')

def header():
    """Шапка в стилі VEXARO (22.12.2026): логотип зліва, справа пошук, Viber, Telegram, Обране, Кошик. Рядок пошуку відкриває лупа."""
    return f'''<header class="u-header vx-header sticky top-0 z-40">
    {GARLAND if NY else ''}<div class="vx-hrow">
      {logo()}
      <div class="vx-acts">
        <button type="button" id="searchBtn" class="vx-ib" aria-label="Пошук" aria-expanded="false" aria-controls="searchBar">{SEARCH_SVG}</button>
        <a href="viber://chat?number=%2B380974524435" class="vx-hb vx-vb" aria-label="Написати у Viber">{VIBER_SVG}<span>Viber</span></a>
        <a href="https://t.me/+380974524435" target="_blank" rel="noopener" class="vx-hb vx-tg" aria-label="Написати в Telegram">{TG_SVG.replace('width="22" height="22"', 'width="18" height="18"')}<span>Telegram</span></a>
        <a href="/?fav=1#catalog" class="vx-hb vx-fv js-fav-link" aria-label="Обране">{HEART_SVG}<span>Обране</span><i class="js-fav-n vx-n hidden">0</i></a>
        <button type="button" class="js-cart-open vx-hb vx-ct" aria-label="Кошик"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="6" width="18" height="15" rx="2.5"/><path d="M3 6l2.5-3h13L21 6M16 10a4 4 0 0 1-8 0"/></svg><span>Кошик</span><i class="js-cart-count vx-n hidden">0</i></button>
      </div>
    </div>
    <div id="searchBar" class="vx-sbar hidden"><form class="u-search vx-search" action="/" method="get" role="search">{SEARCH_SVG}<input type="search" name="q" placeholder="Назва або артикул" aria-label="Пошук товарів" autocomplete="off" enterkeyhint="search"></form></div>
  </header>'''

# Новорічне оформлення (з 19.12.2026): гірлянда над шапкою, шапочка на логотипі, нижнє меню на телефоні.
# Після свят: NY = False і перезібрати сайт — святкові елементи зникнуть (сніг вимикається в shop.js: NY_UNTIL).
NY = True
GARLAND = '<div class="u-garland vx-garland" aria-hidden="true"></div>'
HAT = ('<svg class="u-ny-hat" viewBox="0 0 40 34" aria-hidden="true"><path d="M5 26C8 13 17 4 30 3c-5 5-6 12-4 23z" fill="#C92B29"/>'
       '<path d="M30 3c4 2 6 6 6 11" stroke="#C92B29" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="36" cy="17" r="4" fill="#fff" stroke="#e5e5e5"/>'
       '<rect x="2" y="24" width="28" height="8" rx="4" fill="#fff" stroke="#e5e5e5"/></svg>')
# Нижнє меню на телефоні (на сторінці товару ховається — там своя панель «Купити»)
BNAV = ('<nav class="u-bnav" aria-label="Швидке меню">'
        '<a href="/" class="u-bnav-i"><i data-lucide="home" class="w-5 h-5"></i><span>Головна</span></a>'
        '<a href="/#catalog" class="u-bnav-i"><i data-lucide="layout-grid" class="w-5 h-5"></i><span>Каталог</span></a>'
        '<button type="button" class="u-bnav-i js-bnav-search"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg><span>Пошук</span></button>'
        '<a href="https://t.me/+380974524435" target="_blank" rel="noopener" class="u-bnav-i"><i data-lucide="message-circle" class="w-5 h-5"></i><span>Написати</span></a>'
        '<button type="button" class="u-bnav-i js-cart-open"><span class="relative"><i data-lucide="shopping-cart" class="w-5 h-5"></i><span class="js-cart-count u-cart-count hidden">0</span></span><span>Кошик</span></button>'
        '</nav>')

FONT = ''  # 22.12.2026: системний шрифт, як у VEXARO (без завантаження шрифтів Google — швидше)


def footer():
    """Футер у стилі VEXARO: смужка, три переваги, колонки, підпис."""
    return f'''<footer class="u-footer vx-footer">
    <div class="vx-ben"><div class="vx-w">
      <div><i data-lucide="truck"></i><p><b>Доставка 1–3 дні</b>Відправляємо Новою Поштою по всій Україні щодня.</p></div>
      <div><i data-lucide="shield-check"></i><p><b>Оплата після примірки</b>Наперед лише доставка. За товар платите у відділенні, коли приміряли.</p></div>
      <div><i data-lucide="refresh-cw"></i><p><b>Обмін та повернення</b>14 днів на обмін або повернення коштів згідно із законом України.</p></div>
    </div></div>
    <div class="vx-w vx-fcols">
      <div class="vx-fb">{logo()}<p>Зимовий і демісезонний одяг для чоловіків і жінок. Прямі поставки зі складів в Україні.</p><p>Пн–Нд: 09:00 – 21:00 (без вихідних)</p></div>
      <div><p class="vx-fh">Каталог</p>{''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)}</div>
      <div><p class="vx-fh">Умови</p><a href="/#delivery">Доставка й оплата</a><a href="/#faq">Часті запитання</a><a href="#returnModal" class="js-open-modal" data-modal="returnModal">Повернення протягом 14 днів</a><a href="#privacyModal" class="js-open-modal" data-modal="privacyModal">Політика конфіденційності</a></div>
      <div><p class="vx-fh">Контакти</p><a href="tel:+380974524435"><i data-lucide="phone"></i>+38 (097) 452-44-35</a><a href="viber://chat?number=%2B380974524435"><i data-lucide="message-circle"></i>Viber</a><a href="https://t.me/+380974524435" target="_blank" rel="noopener"><i data-lucide="send"></i>Telegram</a><a href="https://t.me/urbangrid_ua" target="_blank" rel="noopener"><i data-lucide="bell"></i>Канал з новинками</a><a href="https://www.instagram.com/urban__ua/" target="_blank" rel="noopener"><i data-lucide="instagram"></i>@urban__ua</a></div>
    </div>
    <div class="vx-w vx-fend">
      {'<span class="vx-holi">❄️ З прийдешніми зимовими святами! ✨</span>' if NY else ''}
      <p>© 2026 URBAN. Всі права захищено.</p>
      <div class="u-f-note vx-fnote"><span>Відтінок на фото може трохи відрізнятися від реального.</span></div>
    </div>
  </footer>'''
