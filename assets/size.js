/* URBAN — вибір розміру на сторінці товару.
   Усі кнопки .size-btn на сторінці синхронізовані між собою (герой і форма замовлення).
   Кошик і форма замовлення беруть розмір через window.getSelectedSize(). */
(function () {
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const sizes = [...new Set($$('.size-btn').map(b => b.dataset.size))];
  let selected = sizes.length === 1 ? sizes[0] : '';

  function paint() {
    $$('.size-btn').forEach(b => {
      const on = b.dataset.size === selected;
      b.classList.toggle('is-active', on);
      b.setAttribute('aria-pressed', String(on));
    });
    $$('.js-size-label').forEach(el => { el.textContent = selected || 'не обрано'; });
    $$('.js-size-label-sticky').forEach(el => { el.textContent = selected ? 'Розмір ' + selected : 'Розмір не обрано'; });
    $$('.js-size-big').forEach(el => { el.textContent = selected || '—'; });
    if (selected) {
      $$('.js-size-error').forEach(el => el.classList.add('hidden'));
      $$('.js-error[data-for="size"]').forEach(el => el.classList.add('hidden'));
    }
  }

  window.getSelectedSize = () => selected;
  window.requireSize = function () {
    if (selected) return true;
    $$('.js-size-error').forEach(el => el.classList.remove('hidden'));
    const box = document.getElementById('sizes');
    if (box) box.scrollIntoView({ behavior: 'smooth', block: 'center' });
    return false;
  };

  document.addEventListener('click', e => {
    const b = e.target.closest('.size-btn');
    if (b) { selected = b.dataset.size; paint(); return; }
    // «Замовити» без розміру — спершу просимо обрати розмір
    const need = e.target.closest('.js-need-size');
    if (need && !selected) { e.preventDefault(); window.requireSize(); }
  });

  paint();
})();
