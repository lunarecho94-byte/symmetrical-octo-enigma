/* URBAN — картки товарів для каталогу і блоку «Дивіться також» */
/* Сайт має одну (світлу) тему оформлення в стилі URBAN */
try { document.documentElement.classList.remove('dark'); localStorage.setItem('theme', 'light'); } catch (e) {}
(function () {
  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const fmt = (n) => Number(n).toLocaleString('uk-UA').replace(/ /g, ' ');

  function productCard(p) {
    const discount = p.oldPrice && p.oldPrice > p.price ? Math.round((1 - p.price / p.oldPrice) * 100) : 0;
    const tags = [p.isNew ? '<span class="u-tag u-tag-new">Новинка</span>' : '', p.badge && !(p.isNew && /Новинка/.test(p.badge)) ? `<span class="u-tag u-tag-cat">${esc(String(p.badge).replace(/^[^\p{L}\p{N}]+/u, ''))}</span>` : '', discount ? `<span class="u-tag u-tag-sale">-${discount}%</span>` : ''].join('');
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

  // Пошук: назва, артикул, категорія, опис. Розуміє різні форми слова (куртка/куртки/куртку, штани/штанів).
  function norm(t) { return String(t || '').toLowerCase().replace(/ё/g, 'е').replace(/[’'`ʼ]/g, '').replace(/[^\p{L}\p{N}]+/gu, ' ').trim(); }
  function stem(w) { return w.length >= 5 ? w.replace(/(ами|ями|ові|еві|ах|ях|ів|їв|ом|ем|ою|ею|ий|ій|а|я|и|і|ї|у|ю|е|о)$/u, '') : w; }
  // Артикул: без пробілів, дефісів і «#»; кириличні літери, схожі на латинські, прирівнюються (С02 = C02, WJ 150 = wj-150).
  const LOOK = { 'а': 'a', 'в': 'b', 'е': 'e', 'і': 'i', 'к': 'k', 'м': 'm', 'н': 'h', 'о': 'o', 'р': 'p', 'с': 'c', 'т': 't', 'у': 'y', 'х': 'x' };
  const skuKey = t => String(t || '').toLowerCase().replace(/[авеікмнорстух]/g, c => LOOK[c]).replace(/[^\p{L}\p{N}]+/gu, '');
  const hay = x => x._hay || (x._hay = ' ' + norm([x.name, x.sku, x.art, x.badge, (window.CATEGORIES || {})[x.cat], x.short, (x.sizes || []).join(' ')].join(' ')) + ' ');
  const sku = x => x._sku || (x._sku = skuKey(x.sku) + ' ' + skuKey(x.art));
  const hasWord = (x, w) => hay(x).includes(w) || (/\d/.test(w) && w.length > 1 && sku(x).includes(skuKey(w)));
  const matchProduct = window.matchProduct = function (p, q) {
    if (matchProduct._q !== q) {
      // Слова, яких немає в жодному товарі (наприклад, колір), не обнуляють пошук — враховуємо решту. Артикули (з цифрами) не відкидаємо.
      const words = norm(q).split(' ').filter(Boolean).map(stem), all = window.PRODUCTS || [];
      const known = words.filter(w => /\d/.test(w) || all.some(x => hay(x).includes(w)));
      const key = skuKey(q);
      matchProduct._q = q; matchProduct._w = known.length ? known : words; matchProduct._k = /\d/.test(key) && key.length > 1 ? key : '';
    }
    if (matchProduct._k && sku(p).includes(matchProduct._k)) return true;
    return matchProduct._w.every(w => hasWord(p, w));
  };
  // Знайдені товари: точний артикул — перший, далі артикули, що так починаються, потім решта
  window.searchProducts = function (list, q) {
    const key = skuKey(q), rank = p => { if (!key) return 2; const ks = sku(p).split(' '); return ks.includes(key) ? 0 : ks.some(k => k.startsWith(key)) ? 1 : 2; };
    return list.filter(p => matchProduct(p, q)).map((p, i) => [rank(p), i, p]).sort((a, b) => a[0] - b[0] || a[1] - b[1]).map(x => x[2]);
  };

  // Підказки під рядком пошуку: показуються одразу під час набору (на всіх сторінках)
  function initSearch() {
    const forms = document.querySelectorAll('.u-search');
    if (!forms.length) return;
    forms.forEach(form => {
      const input = form.querySelector('input'); if (!input) return;
      const box = document.createElement('div'); box.className = 'u-sugg hidden'; box.setAttribute('role', 'listbox');
      form.appendChild(box);
      let t;
      const draw = () => {
        const q = input.value.trim();
        if (q.length < 2) { box.classList.add('hidden'); box.innerHTML = ''; return; }
        const hits = window.searchProducts(window.PRODUCTS || [], q);
        box.innerHTML = hits.length
          ? hits.slice(0, 6).map(p => `<a href="${esc(p.url)}" class="u-sugg-item" role="option"><img src="${esc(p.image)}" alt="" width="48" height="48" loading="lazy"><span><b>${esc(p.name)}</b><small>${esc(p.sku || '')}</small></span><em>${fmt(p.price)} грн</em></a>`).join('') +
            `<a href="/?q=${encodeURIComponent(q)}#catalog" class="u-sugg-all" data-all>Усі результати (${hits.length})</a>`
          : `<p class="u-sugg-none">Нічого не знайдено за запитом «${esc(q)}». Спробуйте інше слово або артикул.</p>`;
        box.classList.remove('hidden');
      };
      input.addEventListener('input', () => { clearTimeout(t); t = setTimeout(draw, 120); });
      input.addEventListener('focus', draw);
      input.addEventListener('keydown', e => { if (e.key === 'Escape') { box.classList.add('hidden'); input.blur(); } });
      document.addEventListener('click', e => { if (!form.contains(e.target)) box.classList.add('hidden'); });
      box.addEventListener('click', e => { if (e.target.closest('[data-all]') && form.dataset.local) { e.preventDefault(); form.requestSubmit(); } });
      form.addEventListener('submit', () => box.classList.add('hidden'));
      // Порожній запит не відправляємо
      form.addEventListener('submit', e => { if (!input.value.trim()) { e.preventDefault(); e.stopImmediatePropagation(); input.focus(); } }, true);
    });
    // Кнопка-лупа в шапці на телефоні відкриває рядок пошуку
    const btn = document.getElementById('searchBtn'), bar = document.getElementById('searchBar');
    if (btn && bar) btn.addEventListener('click', () => {
      const open = bar.classList.toggle('hidden') === false;
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (open) setTimeout(() => bar.querySelector('input').focus(), 30);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initSearch); else initSearch();


  // Вивести картки в контейнер; повертає кількість показаних товарів
  window.renderProducts = function (container, { exclude = null, limit = 0, cat = '', brand = '', q = '', items = null } = {}) {
    if (!container) return 0;
    let list = items ? items.slice() : (window.PRODUCTS || []).filter(p => p.slug !== exclude && (!cat || p.cat === cat) && (!brand || (brand === 'none' ? !p.brand : p.brand === brand)) && (!q || window.matchProduct(p, q)));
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


// ===== Новорічне оформлення (з 19.12.2026): сніг з перемикачем, пошук і висота шапки для нижнього меню =====
(function () {
  var NY_UNTIL = new Date(2027, 0, 15); // після цієї дати сніг сам вимикається
  function ready(f) { document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', f) : f(); }
  // Кнопка «Пошук» у нижньому меню: відкриває рядок пошуку в шапці
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.js-bnav-search')) return;
    window.scrollTo({ top: 0, behavior: 'smooth' });
    var bar = document.getElementById('searchBar'), btn = document.getElementById('searchBtn');
    if (bar && bar.classList.contains('hidden') && btn) btn.click();
    setTimeout(function () { var i = bar && bar.querySelector('input'); if (i) i.focus(); }, 250);
  });
  ready(function () {
    // висота шапки — щоб рядок категорій каталогу прилипав одразу під нею
    var h = document.querySelector('.u-header');
    var setH = function () { if (h) document.documentElement.style.setProperty('--u-hdr', h.offsetHeight + 'px'); };
    setH(); window.addEventListener('resize', setH);
    if (new Date() > NY_UNTIL || !document.querySelector('.u-garland')) return;
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    var on = !reduce; try { var v = localStorage.getItem('u_snow'); if (v) on = v === '1'; } catch (e) {}
    var btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'u-snow-btn'; btn.textContent = '❄';
    btn.setAttribute('aria-label', 'Сніг на сторінці'); btn.title = 'Увімкнути або вимкнути сніг';
    document.body.appendChild(btn);
    var cv = null, ctx, flakes = [], raf = 0, W = 0, H = 0, dpr = 1;
    function size() { dpr = Math.min(window.devicePixelRatio || 1, 2); W = innerWidth; H = innerHeight; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
    function make(top) { return { x: Math.random() * W, y: top ? -10 : Math.random() * H, r: 1 + Math.random() * 2.6, s: .35 + Math.random() * .9, d: Math.random() * 6.28, o: .5 + Math.random() * .45 }; }
    function tick() {
      ctx.clearRect(0, 0, W, H);
      ctx.fillStyle = '#ffffff'; ctx.shadowColor = 'rgba(80,130,190,.75)'; ctx.shadowBlur = 4; // колір задаємо щокадру: зміна розміру полотна скидає його на чорний
      for (var i = 0; i < flakes.length; i++) {
        var f = flakes[i]; f.y += f.s; f.d += .01; f.x += Math.sin(f.d) * .4;
        if (f.y > H + 5) flakes[i] = make(true);
        ctx.globalAlpha = f.o; ctx.beginPath(); ctx.arc(f.x, f.y, f.r, 0, 6.283); ctx.fill();
      }
      raf = requestAnimationFrame(tick);
    }
    function start() {
      if (!cv) { cv = document.createElement('canvas'); cv.className = 'u-snow'; cv.setAttribute('aria-hidden', 'true'); document.body.appendChild(cv); ctx = cv.getContext('2d'); window.addEventListener('resize', function () { if (cv.style.display !== 'none') size(); }); }
      cv.style.display = ''; size();
      var n = W < 768 ? 35 : 70; flakes = []; for (var i = 0; i < n; i++) flakes.push(make(false));
      cancelAnimationFrame(raf); tick();
    }
    function stop() { cancelAnimationFrame(raf); if (cv) cv.style.display = 'none'; }
    function apply() { btn.setAttribute('aria-pressed', on ? 'true' : 'false'); on ? start() : stop(); }
    document.addEventListener('visibilitychange', function () { if (!on) return; document.hidden ? cancelAnimationFrame(raf) : (cancelAnimationFrame(raf), tick()); });
    btn.addEventListener('click', function () { on = !on; try { localStorage.setItem('u_snow', on ? '1' : '0'); } catch (e) {} apply(); });
    apply();
  });
})();
