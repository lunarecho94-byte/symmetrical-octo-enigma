/* URBAN — логіка сторінки товару (галерея, замовлення в 1 клік, Нова Пошта, відгуки/запитання, модалки).
   Дані сторінки — window.PRODUCT (вбудовано в HTML сторінки). Розмір — assets/size.js. */
(function () {
  const LEADS_URL = 'https://script.google.com/macros/s/AKfycbxV8jAtsjSV5_v5c-Ut88A3b4ymgJSWugq5SjGMv-I1SX_I65oECgysxCKZsab6ERq4/exec';
  const NP_API_KEY = '';
  const CODES = ['050','066','095','099','075','067','068','096','097','098','077','063','073','093','091','092','094'];
  const PRODUCT = window.PRODUCT || {};
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = (t) => String(t ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const icons = () => { if (window.lucide) lucide.createIcons(); };

  /* Відправка заявки в той самий сервіс, що й кошик: {text, page, fields}. Відповідь перевіряємо —
     якщо сервіс не прийняв заявку, покупець бачить помилку, а не фальшиве «Дякуємо». */
  /* Копія заявки в Telegram власнику: через сервер сайту (/api/tg), ключ бота лише на сервері. Не блокує оформлення. */
  const toTelegram = (text) => { try { fetch('/api/tg', { method: 'POST', keepalive: true, body: new URLSearchParams({ text: String(text).slice(0, 4000) }) }).catch(() => {}); } catch (e) {} };
  async function sendLead(text, fields) {
    toTelegram(text);
    const r = await fetch(LEADS_URL, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ text, page: location.href, fields }) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok || !j.ok) throw new Error(j.error || 'send');
  }
  const kyivTime = () => new Date().toLocaleString('uk-UA', { timeZone: 'Europe/Kyiv' });

  /* Текст замовлення для Telegram — у форматі як у VEXARO */
  const orderText = (o) => {
    const d = String(o.phone || '').replace(/\D/g, ''); const n = d.startsWith('380') ? d : ('38' + d).replace(/^3838/, '38');
    const op = ({ '67': 'Київстар', '68': 'Київстар', '96': 'Київстар', '97': 'Київстар', '98': 'Київстар', '77': 'Київстар', '50': 'Vodafone', '66': 'Vodafone', '95': 'Vodafone', '99': 'Vodafone', '75': 'Vodafone', '63': 'lifecell', '73': 'lifecell', '93': 'lifecell' })[n.slice(3, 5)];
    const shown = n.length === 12 ? `+380 (${n.slice(3, 5)}) ${n.slice(5, 8)}-${n.slice(8, 10)}-${n.slice(10)}` : '+' + n;
    const money = (v) => Number(v).toLocaleString('uk-UA') + ' ₴';
    const src = (k) => { try { return k ? atob(k).split('').reverse().join('') : ''; } catch (e) { return ''; } };
    const items = o.items.map(i => `• ${i.url ? `<a href="${i.url}">${esc(i.name)}</a>` : `<b>${esc(i.name)}</b>`}\n  Розмір: <b>${esc(i.size || '—')}</b> | Арт: <code>${esc(i.art || i.sku)}</code> | К-сть: ${i.qty} шт. | <b>${money(i.price * i.qty)}</b>` +
      (src(i.k) ? `\n  🏷 Постачальник: <a href="${src(i.k)}">відкрити в MyDrop</a>` : '')).join('\n\n');
    return `🔥 <b>НОВЕ ЗАМОВЛЕННЯ #${o.id}</b>\n\n` +
      `👤 <b>Клієнт:</b> ${esc(o.name)}\n` +
      `📞 <b>Телефон:</b> <a href="tel:+${n}">${shown}</a>${op ? ` (${op})` : ''}\n` +
      `💬 <b>Швидкий зв'язок:</b> <a href="https://t.me/+${n}">Telegram</a> • <a href="viber://chat?number=%2B${n}">Viber</a>\n` +
      (o.noCall ? `🔕 <b>Дзвінок:</b> <b>НЕ ТЕЛЕФОНУВАТИ</b> (відправляти без підтвердження)\n` : `🔔 <b>Дзвінок:</b> Потрібен дзвінок для підтвердження\n`) +
      `📍 <b>Місто:</b> ${esc(o.city)}\n` +
      `📦 <b>Нова Пошта:</b> ${esc(o.wh)}\n` +
      (o.comment ? `💬 <b>Коментар:</b> <i>${esc(o.comment)}</i>\n` : '') +
      `\n🛒 <b>Товари (${o.items.length}):</b>\n${items}\n\n` +
      `💰 <b>РАЗОМ ДО СПЛАТИ:</b> <b>${money(o.sum)}</b>\n` +
      window.UrbanPay.tgLine(o.pay, o.sum, o.id) +
      `🕒 <b>Час:</b> ${new Date().toLocaleString('uk-UA', { timeZone: 'Europe/Kyiv' })}`;
  };
  const orderId = () => 'UG-' + Date.now().toString().slice(-6);

  /* ---------- Галерея ---------- */
  const track = $('#galleryTrack'), dots = $('#galleryDots');
  if (track) {
    const slides = $$('.u-g-slide', track);
    if (dots) dots.innerHTML = slides.map((_, i) => `<span class="${i ? '' : 'on'}"></span>`).join('');
    const dotEls = dots ? $$('span', dots) : [];
    const cur = () => Math.round(track.scrollLeft / Math.max(1, track.clientWidth));
    track.addEventListener('scroll', () => { const i = cur(); dotEls.forEach((d, k) => d.classList.toggle('on', k === i)); }, { passive: true });
    $$('[data-thumb]').forEach(t => t.addEventListener('click', () => {
      const i = +t.dataset.thumb;
      track.scrollTo({ left: i * track.clientWidth, behavior: 'smooth' });
      $$('[data-thumb]').forEach(x => x.classList.toggle('on', x === t));
    }));
    $('#gPrev')?.addEventListener('click', () => track.scrollBy({ left: -track.clientWidth, behavior: 'smooth' }));
    $('#gNext')?.addEventListener('click', () => track.scrollBy({ left: track.clientWidth, behavior: 'smooth' }));
  }

  /* ---------- Збільшення фото на весь екран (етап 4) ---------- */
  (function lightbox() {
    const srcs = $$('.u-g-slide img').map(i => i.getAttribute('src')); if (!srcs.length) return;
    const box = document.createElement('div');
    box.className = 'u-lb'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', 'Фото товару'); box.hidden = true;
    box.innerHTML = `<div class="u-lb-track">${srcs.map((u, i) => `<div class="u-lb-slide"><img src="${u}" alt="Фото ${i + 1}" draggable="false"></div>`).join('')}</div>
      <button type="button" class="u-lb-x" aria-label="Закрити">×</button><span class="u-lb-n"></span>
      ${srcs.length > 1 ? '<button type="button" class="u-lb-arr l" aria-label="Попереднє">‹</button><button type="button" class="u-lb-arr r" aria-label="Наступне">›</button>' : ''}
      <p class="u-lb-hint">Натисніть на фото, щоб наблизити</p>`;
    document.body.appendChild(box);
    const tr = $('.u-lb-track', box), n = $('.u-lb-n', box);
    const idx = () => Math.round(tr.scrollLeft / Math.max(1, tr.clientWidth));
    const num = () => { n.textContent = (idx() + 1) + ' / ' + srcs.length; };
    const unzoom = () => $$('.u-lb-slide.z', box).forEach(s => { s.classList.remove('z'); $('img', s).style.transformOrigin = ''; });
    tr.addEventListener('scroll', () => { num(); }, { passive: true });
    let last = null;
    const open = (i) => { last = document.activeElement; box.hidden = false; document.body.style.overflow = 'hidden'; requestAnimationFrame(() => { tr.scrollLeft = i * tr.clientWidth; num(); }); $('.u-lb-x', box).focus(); };
    const close = () => { unzoom(); box.hidden = true; document.body.style.overflow = ''; if (last) last.focus({ preventScroll: true }); };
    const go = (d) => { unzoom(); tr.scrollTo({ left: (idx() + d) * tr.clientWidth, behavior: 'smooth' }); };
    const cur = () => track ? Math.round(track.scrollLeft / Math.max(1, track.clientWidth)) : 0;
    $$('.u-g-slide img').forEach(img => { img.style.cursor = 'zoom-in'; img.addEventListener('click', () => open(cur())); });
    $('#gZoom')?.addEventListener('click', () => open(cur()));
    $('.u-lb-x', box).addEventListener('click', close);
    $('.u-lb-arr.l', box)?.addEventListener('click', () => go(-1));
    $('.u-lb-arr.r', box)?.addEventListener('click', () => go(1));
    box.addEventListener('click', e => {
      const sl = e.target.closest('.u-lb-slide'); if (!sl || e.target.tagName !== 'IMG') { if (e.target === box || e.target.classList.contains('u-lb-slide')) close(); return; }
      const img = e.target, r = img.getBoundingClientRect();
      if (sl.classList.contains('z')) { unzoom(); return; }
      img.style.transformOrigin = `${((e.clientX - r.left) / r.width) * 100}% ${((e.clientY - r.top) / r.height) * 100}%`; sl.classList.add('z');
    });
    box.addEventListener('mousemove', e => { const sl = e.target.closest('.u-lb-slide.z'); if (!sl) return; const img = $('img', sl), r = sl.getBoundingClientRect(); img.style.transformOrigin = `${((e.clientX - r.left) / r.width) * 100}% ${((e.clientY - r.top) / r.height) * 100}%`; });
    document.addEventListener('keydown', e => { if (box.hidden) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowRight') go(1); if (e.key === 'ArrowLeft') go(-1); });
  })();

  /* ---------- Орієнтовна дата отримання: відправка сьогодні/завтра + 1–3 дні Новою Поштою ---------- */
  (function eta() {
    const el = $('.js-eta'); if (!el) return;
    const now = new Date(), add = (d) => { const x = new Date(now); x.setDate(x.getDate() + d); return x; };
    const a = add(1), b = add(now.getHours() >= 18 ? 4 : 3);
    const day = (d) => d.toLocaleDateString('uk-UA', { day: 'numeric', month: 'long' });
    el.textContent = a.getMonth() === b.getMonth() ? `${a.getDate()}–${day(b)}` : `${day(a)} – ${day(b)}`;
  })();

  /* ---------- Нещодавно переглянуті (зберігаються в браузері покупця) ---------- */
  (function seen() {
    if (!window.UrbanSeen) return;
    window.UrbanSeen.add(PRODUCT.slug);
    const items = window.UrbanSeen.items().filter(p => p.slug !== PRODUCT.slug).slice(0, 12);
    const box = $('#seenGrid');
    if (box && items.length && window.renderProducts && renderProducts(box, { items })) $('#seen').classList.remove('hidden');
  })();

  /* ---------- Мобільне меню ---------- */
  const menuBtn = $('#menuBtn'), mobileMenu = $('#mobileMenu');
  if (menuBtn && mobileMenu) {
    const setMenu = (open) => { mobileMenu.classList.toggle('hidden', !open); menuBtn.setAttribute('aria-expanded', String(open)); menuBtn.innerHTML = `<i data-lucide="${open ? 'x' : 'menu'}" class="w-6 h-6"></i>`; icons(); };
    menuBtn.addEventListener('click', () => setMenu(mobileMenu.classList.contains('hidden')));
    $$('a', mobileMenu).forEach(a => a.addEventListener('click', () => setMenu(false)));
  }

  /* ---------- Модалки ---------- */
  const openModal = (id) => { const m = $(id); if (m) { m.classList.remove('hidden'); m.classList.add('flex'); } };
  const closeModal = (m) => { m.classList.add('hidden'); m.classList.remove('flex'); };
  $$('.js-open-modal').forEach(a => a.addEventListener('click', e => { e.preventDefault(); openModal(a.getAttribute('href')); }));
  $$('.js-close-modal').forEach(b => b.addEventListener('click', () => closeModal(b.closest('.modal'))));
  $$('.modal').forEach(m => m.addEventListener('click', e => { if (e.target === m) closeModal(m); }));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') $$('.modal.flex').forEach(closeModal); });

  /* ---------- Відгуки (лише справжні) ---------- */
  const REVIEWS = window.REVIEWS || [];
  if (REVIEWS.length && $('#reviews')) {
    $('#reviews').classList.remove('hidden');
    const avg = (REVIEWS.reduce((s, r) => s + r.rating, 0) / REVIEWS.length).toFixed(1);
    $('#ratingValue').textContent = avg;
    $('#ratingCount').textContent = `${REVIEWS.length} відгуків`;
    $('#reviewsGrid').innerHTML = REVIEWS.map(r => `<div class="u-review"><div class="u-review-top"><b>${esc(r.name)}</b><span>${esc(r.date)}</span></div><div class="u-stars">${'★'.repeat(r.rating)}${'☆'.repeat(5 - r.rating)}</div><p>${esc(r.text)}</p><small>${esc(r.city)}</small></div>`).join('');
  }

  /* ---------- Маска телефону ---------- */
  function applyPhoneMask(input) {
    input.addEventListener('input', () => {
      let v = input.value.replace(/\D/g, '');
      if (v.startsWith('38')) v = v.slice(2); v = v.replace(/^0+/, '0').replace(/^0?380/, '0'); if (v && v[0] !== '0') v = '0' + v;
      v = v.slice(0, 10);
      let f = '+38 (';
      if (v.length > 0) f += v.slice(0, 3);
      if (v.length >= 3) f += ') ' + v.slice(3, 6);
      if (v.length >= 6) f += '-' + v.slice(6, 8);
      if (v.length >= 8) f += '-' + v.slice(8, 10);
      input.value = v.length === 0 ? '' : f;
    });
  }
  $$('.js-phone-mask').forEach(applyPhoneMask);

  /* ---------- Відгук / запитання ---------- */
  const fbTabs = $$('.fb-tab'), fbForms = $$('.fb-form');
  fbTabs.forEach(t => t.addEventListener('click', () => {
    fbTabs.forEach(b => { const on = b === t; b.classList.toggle('on', on); b.setAttribute('aria-selected', String(on)); });
    fbForms.forEach(f => f.classList.toggle('hidden', f.dataset.type !== t.dataset.tab));
  }));
  const starPicker = $('#starPicker'), ratingInput = $('#reviewForm input[name="rating"]');
  if (starPicker && ratingInput) {
    starPicker.innerHTML = [1, 2, 3, 4, 5].map(v => `<button type="button" class="star-btn" data-v="${v}" aria-label="${v} з 5">★</button>`).join('');
    const paint = (v) => $$('.star-btn', starPicker).forEach((b, i) => b.classList.toggle('on', i < v));
    $$('.star-btn', starPicker).forEach(b => b.addEventListener('click', () => { ratingInput.value = b.dataset.v; paint(+b.dataset.v); $('.fb-error[data-for="rating"]')?.classList.add('hidden'); }));
  }
  fbForms.forEach(f => f.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (f.website && f.website.value) return;
    const type = f.dataset.type; let ok = true;
    const showErr = (n) => { $(`.fb-error[data-for="${n}"]`, f)?.classList.remove('hidden'); ok = false; };
    $$('.fb-error', f).forEach(el => el.classList.add('hidden'));
    const name = f.name?.value.trim() || '', text = f.text?.value.trim() || '';
    if (!name) showErr('name');
    if (type === 'review' && text.length < 10) showErr('text');
    if (type === 'question' && text.length < 5) showErr('text');
    if (type === 'review') { const r = +(f.rating?.value || 0); if (r < 1 || r > 5) showErr('rating'); }
    let phoneClean = '';
    if (type === 'question') { phoneClean = (f.phone?.value || '').replace(/\D/g, ''); if (phoneClean.length !== 12 || !phoneClean.startsWith('380')) showErr('phone'); }
    if (!ok) return;
    const btn = $('.fb-submit', f); btn.disabled = true;
    const contact = type === 'question' ? '+' + phoneClean : (f.contact?.value.trim() || '');
    const city = f.city?.value.trim() || '';
    const rating = type === 'review' ? +f.rating.value : 0;
    const msg = [type === 'review' ? '⭐ <b>Новий відгук</b>' : '❓ <b>Нове запитання</b>', '', `🛍 ${esc(PRODUCT.name)} (арт. ${esc(PRODUCT.art || PRODUCT.sku)})`,
      type === 'review' ? `Оцінка: ${'★'.repeat(rating)}${'☆'.repeat(5 - rating)}` : '', `👤 ${esc(name)}${city ? ', ' + esc(city) : ''}`, contact ? `📞 ${esc(contact)}` : '',
      '', esc(f.text.value.trim()), '', `🕒 ${kyivTime()}`].filter((x, i, a) => x !== '' || a[i - 1] !== '').join('\n');
    try {
      await sendLead(msg, { type: type === 'review' ? 'Відгук' : 'Запитання', name, phone: contact, city, message: f.text.value.trim() + (rating ? ` (оцінка ${rating}/5)` : ''), product: `${PRODUCT.name} (арт. ${PRODUCT.art || PRODUCT.sku})`, price: '' });
      f.reset(); if (starPicker) $$('.star-btn', starPicker).forEach(b => b.classList.remove('on'));
      $('#feedbackModalText').textContent = type === 'review' ? 'Ваш відгук надіслано. Він зʼявиться на сайті після перевірки.' : 'Запитання отримано! Менеджер звʼяжеться з вами найближчим часом.';
      openModal('#feedbackModal');
    } catch (err) { alert('Не вдалося надіслати. Спробуйте пізніше або зателефонуйте нам.'); }
    finally { btn.disabled = false; }
  }));

  /* ---------- Нова Пошта ---------- */
  const npCity = $('#fCity'), npWh = $('#fWarehouse');
  let cityRef = '', whRef = '';
  const debounce = (fn, ms) => { let t; return (...a) => { clearTimeout(t); t = setTimeout(() => fn(...a), ms); }; };
  async function np(modelName, calledMethod, methodProperties) {
    const r = await fetch('https://api.novaposhta.ua/v2.0/json/', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ apiKey: NP_API_KEY, modelName, calledMethod, methodProperties }) });
    return r.json();
  }
  async function searchCities(q) {
    if (!q || q.length < 2) return [];
    try { const d = await np('Address', 'searchSettlements', { CityName: q, Limit: '7' }); if (d.success && d.data?.[0]?.Addresses) return d.data[0].Addresses.map(a => ({ present: a.Present, ref: a.DeliveryCity })); } catch (e) {}
    return [];
  }
  async function searchWarehouses(q = '') {
    if (!cityRef) return [];
    try { const d = await np('AddressGeneral', 'getWarehouses', { CityRef: cityRef, FindByString: q, Limit: '500' }); if (d.success && Array.isArray(d.data)) return d.data.filter(w => (w.CategoryOfWarehouse ? w.CategoryOfWarehouse === 'Branch' : true) && !/поштомат|почтомат/i.test(w.Description || '')).slice(0, 60).map(w => ({ present: w.Description, ref: w.Ref })); } catch (e) {}
    return [];
  }
  function auto(input, list, search, pick) {
    if (!input || !list) return;
    const run = debounce(async () => {
      const items = await search(input.value.trim());
      if (!items.length) { list.classList.add('hidden'); return; }
      list.innerHTML = items.map(it => `<li>${esc(typeof it === 'string' ? it : it.present)}</li>`).join('');
      list.classList.remove('hidden');
      $$('li', list).forEach((li, i) => li.addEventListener('click', () => { pick(items[i]); list.classList.add('hidden'); }));
    }, 250);
    input.addEventListener('input', run);
    document.addEventListener('click', (e) => { if (!input.contains(e.target) && !list.contains(e.target)) list.classList.add('hidden'); });
  }
  auto(npCity, $('[data-for="npCity"]'), searchCities, (it) => { npCity.value = it.present; cityRef = it.ref; whRef = ''; npWh.disabled = false; npWh.value = ''; npWh.placeholder = 'Номер або адреса відділення'; npWh.focus(); });
  auto(npWh, $('[data-for="npWarehouse"]'), searchWarehouses, (it) => { npWh.value = typeof it === 'string' ? it : it.present; whRef = (it && it.ref) || ''; });
  npWh?.addEventListener('input', () => { whRef = ''; });  // вписане вручну відділення — без довідникового коду
  // Якщо довідник НП недоступний — дозволяємо ввести відділення вручну
  npCity?.addEventListener('blur', () => setTimeout(() => { if (npCity.value.trim().length >= 2 && npWh.disabled && !cityRef) { npWh.disabled = false; npWh.placeholder = 'Номер відділення або адреса'; } }, 400));

  /* ---------- Замовлення в 1 клік ---------- */
  const form = $('#orderFormEl');
  const payBox = $('#payChoice1'); if (payBox && window.UrbanPay) { payBox.innerHTML = window.UrbanPay.choice('pay1'); window.UrbanPay.fill(payBox, PRODUCT.price); }
  form?.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (form.website && form.website.value) return;
    let valid = true;
    const showErr = (n) => { $(`.js-error[data-for="${n}"]`)?.classList.remove('hidden'); valid = false; };
    $$('.js-error').forEach(el => el.classList.add('hidden'));
    const size = window.getSelectedSize ? window.getSelectedSize() : '';
    if (!size) showErr('size');
    const firstName = $('#fFirstName').value.trim(); if (firstName.length < 2) showErr('firstName');
    const lastName = $('#fLastName').value.trim(); if (lastName.length < 2) showErr('lastName');
    const name = `${firstName} ${lastName}`;
    const digits = $('#fPhone').value.replace(/\D/g, '');
    if (digits.length !== 12 || !digits.startsWith('380') || !CODES.includes(digits.slice(2, 5))) showErr('phone');
    const city = npCity.value.trim(), wh = npWh.value.trim();
    if (!city || !wh || /поштомат|почтомат/i.test(wh)) showErr('npCity');
    if (window.UrbanPay && !window.UrbanPay.agreed($('#payChoice1') || document)) valid = false;
    if (!valid) return;
    const btn = $('#submitBtn'); btn.disabled = true; $('.btn-text', btn).classList.add('hidden'); $('.btn-loader', btn).classList.remove('hidden');
    const comment = $('#fComment').value.trim();
    const utm = window.getStoredUTM ? window.getStoredUTM() : '';
    const line = `• ${PRODUCT.name}, розмір ${size} (арт. ${PRODUCT.art || PRODUCT.sku}) × 1 = ${PRODUCT.price} грн`;
    const pay = (form.querySelector('input[name=pay1]:checked') || {}).value || 'prepay', oid = orderId();
    const text = orderText({ id: oid, pay, name, phone: digits, city, wh, comment, noCall: false, sum: PRODUCT.price,
      items: [{ name: PRODUCT.name, size, sku: PRODUCT.sku, art: PRODUCT.art, k: PRODUCT.k, qty: 1, price: PRODUCT.price, url: location.origin + location.pathname }] });
    try {
      await sendLead(text, { type: 'Замовлення (1 клік)', name, phone: '+' + digits, city, warehouse: wh, message: line + '\n' + (pay === 'full' ? 'ТОВАР ОНЛАЙН ' + PRODUCT.price + ' грн, доставка при отриманні' : 'Передоплата за доставку ' + window.UrbanPay.prepay + ' грн, товар ' + PRODUCT.price + ' грн при отриманні') + ' (' + oid + ')' + (comment ? '\nКоментар: ' + comment : ''),
        product: `${PRODUCT.name} (розмір ${size}) × 1`, price: PRODUCT.price, utm });
      if (typeof fbq === 'function') {
        const eid = 'oneclick_' + Date.now();
        const data = { content_name: PRODUCT.name, content_ids: [PRODUCT.sku], content_type: 'product', value: PRODUCT.price, currency: 'UAH', num_items: 1 };
        fbq('track', 'Lead', data, { eventID: 'lead_' + eid });
        // Замовлення в 1 клік — справжнє замовлення, як і з кошика: рахуємо його покупкою для реклами.
        fbq('track', 'Purchase', data, { eventID: 'purchase_' + eid });
      }
      if (window.UrbanCRM) window.UrbanCRM.send({ order_id: oid, name, phone: '+' + digits, city, city_ref: cityRef, warehouse: wh, warehouse_ref: whRef, comment, utm, website: form.website ? form.website.value : '',
        items: [{ sku: PRODUCT.sku, art: PRODUCT.art, k: PRODUCT.k, name: PRODUCT.name, size, qty: 1, price: PRODUCT.price }] });
      form.reset(); cityRef = ''; whRef = ''; npWh.disabled = true; npWh.placeholder = 'Спершу оберіть місто';
      const sp = $('#successPay'); if (sp) sp.innerHTML = window.UrbanPay.doneHtml(pay, PRODUCT.price, oid);
      openModal('#successModal');
      if (window.UrbanAI) window.UrbanAI.send({ order_id: oid, name, phone: '+' + digits, city, warehouse: wh, comment, utm, page: location.href,
        items: [{ slug: PRODUCT.slug, name: PRODUCT.name, article: PRODUCT.art || PRODUCT.sku, size, qty: 1, price: PRODUCT.price }] })
        .then(res => { const h = window.UrbanAI.html(res); if (h && sp) sp.insertAdjacentHTML('beforeend', h); });
    } catch (err) { console.error(err); alert('Не вдалося надіслати замовлення. Спробуйте ще раз або зателефонуйте нам: +38 (097) 452-44-35'); }
    finally { btn.disabled = false; $('.btn-text', btn).classList.remove('hidden'); $('.btn-loader', btn).classList.add('hidden'); }
  });

  /* ---------- Meta Pixel ---------- */
  let checkoutTracked = false;
  $('#orderForm')?.addEventListener('focusin', () => {
    if (checkoutTracked || typeof fbq !== 'function') return; checkoutTracked = true;
    fbq('track', 'InitiateCheckout', { content_ids: [PRODUCT.sku], content_type: 'product', value: PRODUCT.price, currency: 'UAH' });
  });
  document.addEventListener('click', e => { if (e.target.closest('a[href^="tel:"], a[href*="t.me/"], a[href^="viber://"]') && typeof fbq === 'function') fbq('track', 'Contact'); });

  /* ---------- Вам може сподобатись ---------- */
  const rel = $('#related');
  // 25.12.2026: «Схожі товари» вже в HTML (сусідні моделі тієї ж категорії, tools/build.py) — лише перемальовуємо ті самі картки (сердечка «Обране»)
  const relGrid = $('#relatedGrid'), relSlugs = relGrid ? [...relGrid.querySelectorAll('.vx-card')].map(c => c.dataset.slug) : [];
  const relItems = relSlugs.map(sl => (window.PRODUCTS || []).find(p => p.slug === sl)).filter(Boolean);
  if (rel && window.renderProducts && renderProducts(relGrid, relItems.length ? { items: relItems } : { exclude: PRODUCT.slug, limit: 8 })) rel.classList.remove('hidden');

  /* ---------- Стікі-бар і кнопка «Вгору» ---------- */
  const bar = $('#stickyBar'), buy = $('#buyBox'), orderSec = $('#orderForm'), toTop = $('#toTop');
  let buyVisible = true, orderVisible = false, typing = false;
  const update = () => {
    const hide = buyVisible || orderVisible || (window.innerWidth < 768 && typing);
    bar?.classList.toggle('translate-y-full', hide);
    if (toTop) { const show = window.scrollY > 600; toTop.classList.toggle('opacity-0', !show); toTop.classList.toggle('pointer-events-none', !show); toTop.style.bottom = (!hide && window.innerWidth < 768) ? (bar.offsetHeight + 12) + 'px' : ''; }
  };
  if (buy) new IntersectionObserver(([e]) => { buyVisible = e.isIntersecting; update(); }).observe(buy);
  if (orderSec) new IntersectionObserver(([e]) => { orderVisible = e.isIntersecting; update(); }, { threshold: 0.15 }).observe(orderSec);
  ['focusin', 'focusout'].forEach(ev => document.addEventListener(ev, e => { if (e.target.matches?.('input, textarea')) { typing = ev === 'focusin'; update(); } }));
  window.addEventListener('scroll', update, { passive: true });
  toTop?.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
  update();

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', icons); else icons();
})();
