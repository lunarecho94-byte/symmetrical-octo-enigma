# -*- coding: utf-8 -*-
"""Спільна шапка URBAN (стиль: чорна шапка, великі літери, мінімалізм)."""

NAV = [('/?cat=men-jackets#catalog', 'Куртки'), ('/?cat=leather#catalog', 'Шкіра й дублянки'), ('/?cat=women#catalog', 'Жінкам'),
       ('/?cat=hoodies#catalog', 'Худі'), ('/?cat=pants#catalog', 'Штани'), ('/#catalog', 'Усі товари')]

def header():
    desk = ''.join(f'<a href="{h}" class="u-nav-link">{t}</a>' for h, t in NAV)
    mob = ''.join(f'<a href="{h}" class="u-mnav-link">{t}<i data-lucide="chevron-right" class="w-4 h-4"></i></a>' for h, t in NAV)
    return f'''<header class="u-header sticky top-0 z-40">
    <div class="u-header-row">
      <button id="menuBtn" class="u-icon-btn lg:hidden" aria-label="Меню" aria-expanded="false"><i data-lucide="menu" class="w-6 h-6"></i></button>
      <a href="/" class="u-logo" aria-label="URBAN — зимовий одяг">URBAN</a>
      <nav class="u-nav hidden lg:flex">{desk}</nav>
      <div class="u-header-icons">
        <a href="tel:+380974524435" class="u-icon-btn" aria-label="Зателефонувати: +38 (097) 452-44-35" title="+38 (097) 452-44-35"><i data-lucide="phone" class="w-5 h-5"></i></a>
        <button type="button" class="js-cart-open u-icon-btn relative" aria-label="Кошик" title="Кошик"><i data-lucide="shopping-cart" class="w-5 h-5"></i><span class="js-cart-count u-cart-count hidden">0</span></button>
      </div>
    </div>
    <nav id="mobileMenu" class="u-mnav hidden lg:hidden">
      {mob}
      <a href="tel:+380974524435" class="u-mnav-phone"><i data-lucide="phone" class="w-4 h-4"></i> +38 (097) 452-44-35 <span>щодня 09:00–21:00</span></a>
      <div class="u-mnav-msg"><a href="https://t.me/+380974524435" target="_blank" rel="noopener">Telegram</a><a href="viber://chat?number=%2B380974524435">Viber</a></div>
      <a href="https://t.me/urbangrid_ua" target="_blank" rel="noopener" class="u-mnav-tg"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M9.78 18.65l.28-4.23 7.68-6.92c.34-.31-.07-.46-.52-.19L7.74 13.3 3.64 12c-.88-.25-.89-.86.2-1.3l15.97-6.16c.73-.33 1.43.18 1.15 1.3l-2.72 12.81c-.19.91-.74 1.13-1.5.71L12.6 16.3l-1.99 1.93c-.23.23-.42.42-.83.42z"/></svg><span>Наш Telegram-канал<small>новинки й знижки першими</small></span></a>
    </nav>
  </header>'''

FONT = '<link href="https://fonts.googleapis.com/css2?family=Ubuntu:wght@400;500;700&display=swap" rel="stylesheet">'
