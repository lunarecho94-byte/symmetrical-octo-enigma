# -*- coding: utf-8 -*-
"""Спільна шапка URBAN (з 16.12.2026 — стиль SVIY: біла шапка, великий логотип по центру,
пошук зліва, іконки справа, меню другим рядком; шрифт Unbounded, червоний акцент)."""

NAV = [('/?cat=men-jackets#catalog', 'Куртки'), ('/?cat=leather#catalog', 'Шкіра й дублянки'), ('/?cat=women#catalog', 'Жінкам'),
       ('/?cat=hoodies#catalog', 'Худі'), ('/?cat=pants#catalog', 'Штани'), ('/#catalog', 'Усі товари')]

TG_SVG = '<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M9.78 18.65l.28-4.23 7.68-6.92c.34-.31-.07-.46-.52-.19L7.74 13.3 3.64 12c-.88-.25-.89-.86.2-1.3l15.97-6.16c.73-.33 1.43.18 1.15 1.3l-2.72 12.81c-.19.91-.74 1.13-1.5.71L12.6 16.3l-1.99 1.93c-.23.23-.42.42-.83.42z"/></svg>'

def header():
    desk = ''.join(f'<a href="{h}" class="u-nav-link">{t}</a>' for h, t in NAV)
    mob = ''.join(f'<a href="{h}" class="u-mnav-link">{t}<i data-lucide="chevron-right" class="w-4 h-4"></i></a>' for h, t in NAV)
    return f'''<header class="u-header sticky top-0 z-40">
    <div class="u-header-row">
      <div class="u-header-left">
        <button id="menuBtn" class="u-icon-btn lg:hidden" aria-label="Меню" aria-expanded="false"><i data-lucide="menu" class="w-6 h-6"></i></button>
        <form class="u-search" action="/" method="get" role="search"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg><input type="search" name="q" placeholder="пошук товарів" aria-label="Пошук товарів" autocomplete="off" enterkeyhint="search"></form>
      </div>
      <a href="/" class="u-logo" aria-label="URBAN — зимовий одяг">URBAN</a>
<<<<<<< Updated upstream
=======
      <nav class="u-nav hidden lg:flex">{desk}</nav>
      <form class="u-hsearch" action="/" method="get" role="search"><input type="search" name="q" placeholder="Пошук або артикул" aria-label="Пошук за назвою або артикулом" autocomplete="off"><button type="submit" aria-label="Знайти"><i data-lucide="search" class="w-5 h-5"></i></button></form>
>>>>>>> Stashed changes
      <div class="u-header-icons">
        <a href="https://t.me/urbangrid_ua" target="_blank" rel="noopener" class="u-icon-btn u-hide-sm" aria-label="Telegram-канал URBAN" title="Telegram-канал">{TG_SVG.replace('width="22" height="22"', 'width="20" height="20"')}</a>
        <a href="tel:+380974524435" class="u-icon-btn" aria-label="Зателефонувати: +38 (097) 452-44-35" title="+38 (097) 452-44-35"><i data-lucide="phone" class="w-5 h-5"></i></a>
        <button type="button" id="searchBtn" class="u-icon-btn lg:hidden" aria-label="Пошук" aria-expanded="false" aria-controls="searchBar"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg></button>
        <button type="button" class="js-cart-open u-icon-btn relative" aria-label="Кошик" title="Кошик"><i data-lucide="shopping-cart" class="w-5 h-5"></i><span class="js-cart-count u-cart-count hidden">0</span></button>
      </div>
    </div>
    <div id="searchBar" class="u-searchbar hidden lg:hidden"><form class="u-search u-search-m" action="/" method="get" role="search"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg><input type="search" name="q" placeholder="Пошук: назва або артикул" aria-label="Пошук товарів" autocomplete="off" enterkeyhint="search"></form></div>
    <nav class="u-nav hidden lg:flex">{desk}<span class="u-nav-time"><i data-lucide="clock" class="w-3.5 h-3.5"></i>Щодня 09:00–21:00</span></nav>
    <nav id="mobileMenu" class="u-mnav hidden lg:hidden">
      <form class="u-search u-search-m" action="/" method="get" role="search"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg><input type="search" name="q" placeholder="пошук товарів" aria-label="Пошук товарів" autocomplete="off" enterkeyhint="search"></form>
      {mob}
      <a href="tel:+380974524435" class="u-mnav-phone"><i data-lucide="phone" class="w-4 h-4"></i> +38 (097) 452-44-35 <span>щодня 09:00–21:00</span></a>
      <div class="u-mnav-msg"><a href="https://t.me/+380974524435" target="_blank" rel="noopener">Telegram</a><a href="viber://chat?number=%2B380974524435">Viber</a></div>
      <a href="https://t.me/urbangrid_ua" target="_blank" rel="noopener" class="u-mnav-tg">{TG_SVG}<span>Наш Telegram-канал<small>новинки й знижки першими</small></span></a>
    </nav>
  </header>'''

FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@400;500;700;800&display=swap" rel="stylesheet">'


def footer():
    """Спільний футер у стилі SVIY: великий логотип зліва, колонки праворуч, світлий фон."""
    return f'''<footer class="u-footer">
    <div class="u-footer-in">
      <div class="u-f-brand"><a href="/" class="u-f-logo">URBAN</a><p>Теплий одяг для міста та зими.</p><p class="u-f-copy">© 2026 URBAN</p></div>
      <div><p class="u-f-h">Каталог</p>{''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)}</div>
      <div><p class="u-f-h">Клієнтам</p><a href="/#delivery">Оплата і доставка</a><a href="#returnModal" class="js-open-modal" data-modal="returnModal">Обмін і повернення 14 днів</a><a href="#privacyModal" class="js-open-modal" data-modal="privacyModal">Політика конфіденційності</a><a href="/#faq">Часті запитання</a></div>
      <div><p class="u-f-h">Контактна інформація</p><a href="tel:+380974524435" class="u-f-phone"><i data-lucide="phone" class="w-4 h-4"></i>+38 (097) 452-44-35</a><p>Щодня 09:00–21:00, заявки на сайті — цілодобово</p><p><a href="https://t.me/+380974524435" target="_blank" rel="noopener">Telegram</a> · <a href="viber://chat?number=%2B380974524435">Viber</a></p><a href="https://t.me/urbangrid_ua" target="_blank" rel="noopener" class="u-f-tg">{TG_SVG.replace('width="22" height="22"', 'width="16" height="16"')}Telegram-канал @urbangrid_ua</a></div>
    </div>
    <div class="u-f-note">Колір або відтінок виробу на фото може трохи відрізнятися від реального. Характеристики товару можуть змінюватися виробником без повідомлення.</div>
  </footer>'''
