/* ==========================================================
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
window.BRANDS = {"nike": "Nike", "adidas": "Adidas", "puma": "Puma", "new-balance": "New Balance", "the-north-face": "The North Face", "columbia": "Columbia", "tommy-hilfiger": "Tommy Hilfiger", "calvin-klein": "Calvin Klein", "lacoste": "Lacoste", "hugo-boss": "Hugo Boss", "jordan": "Jordan", "reebok": "Reebok", "champion": "Champion", "ea7": "EA7"};
window.CATEGORIES = {
  "men-jackets": "Чоловічі куртки",
  "leather": "Шкіра й дублянки",
  "women": "Жінкам",
  "vests": "Жилети",
  "knit": "Костюми й кофти",
  "pants": "Утеплені штани",
  "hoodies": "Худі й світшоти",
  "acc": "Аксесуари"
};

window.PRODUCTS = [];
