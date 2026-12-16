/* URBAN — картки товарів для каталогу і блоку «Дивіться також» */
/* Сайт має одну (світлу) тему оформлення в стилі URBAN */
try { document.documentElement.classList.remove('dark'); localStorage.setItem('theme', 'light'); } catch (e) {}
(function () {
  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const fmt = (n) => Number(n).toLocaleString('uk-UA').replace(/ /g, ' ');

  function productCard(p) {
    const discount = p.oldPrice && p.oldPrice > p.price ? Math.round((1 - p.price / p.oldPrice) * 100) : 0;
    const tags = [p.isNew ? '<span class="u-tag u-tag-new">Новинка</span>' : '', p.badge ? `<span class="u-tag u-tag-cat">${esc(String(p.badge).replace(/^[^\p{L}\p{N}]+/u, ''))}</span>` : '', discount ? `<span class="u-tag u-tag-sale">-${discount}%</span>` : ''].join('');
    return `
      <a href="${esc(p.url)}" class="u-card group">
        <span class="u-card-img">
          <img src="${esc(p.image)}" alt="${esc(p.name)}" width="600" height="600" loading="lazy" class="u-card-img1">
          ${p.image2 ? `<img src="${esc(p.image2)}" alt="" width="600" height="600" loading="lazy" class="u-card-img2" aria-hidden="true">` : ''}
          ${tags ? `<span class="u-tags">${tags}</span>` : ''}
        </span>
        ${p.brand ? `<span class="u-card-brand">${esc(p.brandName)}${p.origin === 'original' ? ' · оригінал' : ''}</span>` : ''}
        <span class="u-card-name">${esc(p.name)}</span>
        <span class="u-card-price">${fmt(p.price)} грн${discount ? ` <s>${fmt(p.oldPrice)} грн</s>` : ''}</span>
        ${(p.sizes && p.sizes.length) ? `<span class="u-card-sizes">${p.sizes.map(esc).join(' · ')}</span>` : ''}
      </a>`;
  }

  // Пошук: назва, артикул, категорія (без урахування регістру)
  window.matchProduct = function (p, q) {
    const words = String(q || '').toLowerCase().split(/\s+/).filter(Boolean);
    const hay = [p.name, p.sku, p.badge, (window.CATEGORIES || {})[p.cat]].join(' ').toLowerCase();
    return words.every(w => hay.includes(w));
  };

  // Вивести картки в контейнер; повертає кількість показаних товарів
  window.renderProducts = function (container, { exclude = null, limit = 0, cat = '', brand = '', q = '' } = {}) {
    if (!container) return 0;
    let list = (window.PRODUCTS || []).filter(p => p.slug !== exclude && (!cat || p.cat === cat) && (!brand || (brand === 'none' ? !p.brand : p.brand === brand)) && (!q || window.matchProduct(p, q)));
    if (exclude && !cat) {
      // «Дивіться також»: спершу товари з тієї ж категорії
      const cur = (window.PRODUCTS || []).find(p => p.slug === exclude);
      if (cur) list = [...list.filter(p => p.cat === cur.cat), ...list.filter(p => p.cat !== cur.cat)];
    }
    if (limit) list = list.slice(0, limit);
    container.innerHTML = list.map(productCard).join('');
    if (window.lucide) lucide.createIcons();
    return list.length;
  };

  /* ==========================================================
     ГЛОБАЛЬНА ПІДТРИМКА ТЕМИ (СВІТЛА / СИНЯ)
     ========================================================== */
  window.applyTheme = function (isDark) {
    document.documentElement.classList.toggle('dark', isDark);
    try { localStorage.setItem('theme', isDark ? 'dark' : 'light'); } catch (e) {}
    const m = document.querySelector('meta[name="theme-color"]');
    if (m) m.content = isDark ? '#070D1E' : '#FFFFFF';
    const metaScheme = document.querySelector('meta[name="color-scheme"]');
    if (metaScheme) metaScheme.content = isDark ? 'dark' : 'only light';
    document.querySelectorAll('.js-theme-btn').forEach(btn => {
      const isThisDark = (btn.dataset.theme === 'dark');
      btn.setAttribute('aria-pressed', String(isThisDark === isDark));
    });
    if (window.lucide) lucide.createIcons();
  };

  function syncThemeUi() {
    const isDark = document.documentElement.classList.contains('dark');
    document.querySelectorAll('.js-theme-btn').forEach(btn => {
      const isThisDark = (btn.dataset.theme === 'dark');
      btn.setAttribute('aria-pressed', String(isThisDark === isDark));
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', syncThemeUi);
  } else {
    syncThemeUi();
  }

  document.addEventListener('click', function (e) {
    const btn = e.target.closest('.js-theme-btn');
    if (btn) {
      window.applyTheme(btn.dataset.theme === 'dark');
      return;
    }
    const sw = e.target.closest('.theme-switch');
    if (sw) {
      window.applyTheme(!document.documentElement.classList.contains('dark'));
    }
  });
})();

