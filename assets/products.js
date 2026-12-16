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

window.PRODUCTS = [
  {
    "slug": "kurtka-ievrozyma-wj79-9000125057",
    "sku": "WJ79",
    "name": "Куртка єврозима WJ79",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2250,
    "oldPrice": null,
    "badge": "❄️ Єврозима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "M",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125057-1.webp",
    "image2": null,
    "url": "/products/kurtka-ievrozyma-wj79-9000125057/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "kurtka-ievrozyma-wj78-9000125056",
    "sku": "WJ78",
    "name": "Куртка єврозима WJ78",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2250,
    "oldPrice": null,
    "badge": "❄️ Єврозима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-9000125056-1.webp",
    "image2": null,
    "url": "/products/kurtka-ievrozyma-wj78-9000125056/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "kurtka-ievrozyma-wj67-9000125076",
    "sku": "WJ67",
    "name": "Куртка єврозима WJ67",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2200,
    "oldPrice": null,
    "badge": "❄️ Єврозима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125076-1.webp",
    "image2": null,
    "url": "/products/kurtka-ievrozyma-wj67-9000125076/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "kurtka-ievrozyma-wj68-9000125077",
    "sku": "WJ68",
    "name": "Куртка єврозима WJ68",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2200,
    "oldPrice": null,
    "badge": "❄️ Єврозима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125077-1.webp",
    "image2": null,
    "url": "/products/kurtka-ievrozyma-wj68-9000125077/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymova-kurtka-wj150-9000198868",
    "sku": "WJ150",
    "name": "Зимова куртка WJ150",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2900,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000198868-1.webp",
    "image2": null,
    "url": "/products/zymova-kurtka-wj150-9000198868/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymova-kurtka-wj151-9000198869",
    "sku": "WJ151",
    "name": "Зимова куртка WJ151",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2900,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000198869-1.webp",
    "image2": null,
    "url": "/products/zymova-kurtka-wj151-9000198869/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymova-kurtka-wj152-9000198870",
    "sku": "WJ152",
    "name": "Зимова куртка WJ152",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2900,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000198870-1.webp",
    "image2": null,
    "url": "/products/zymova-kurtka-wj152-9000198870/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymova-kurtka-wj74-9000125241",
    "sku": "WJ74",
    "name": "Зимова куртка WJ74",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 3200,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125241-1.webp",
    "image2": null,
    "url": "/products/zymova-kurtka-wj74-9000125241/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymova-kurtka-wj143-9000196926",
    "sku": "WJ143",
    "name": "Зимова куртка WJ143",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2700,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "M",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000196926-1.webp",
    "image2": null,
    "url": "/products/zymova-kurtka-wj143-9000196926/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymova-zhyletka-j10-9000125362",
    "sku": "J10",
    "name": "Зимова жилетка J10",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1700,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "S",
      "M",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125362-1.webp",
    "image2": null,
    "url": "/products/zymova-zhyletka-j10-9000125362/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymova-zhyletka-j33-9000125357",
    "sku": "J33",
    "name": "Зимова жилетка J33",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1700,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "S",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125357-1.webp",
    "image2": null,
    "url": "/products/zymova-zhyletka-j33-9000125357/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymova-zhyletka-j09-9000125360",
    "sku": "J09",
    "name": "Зимова жилетка J09",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1700,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "S",
      "M",
      "XXL"
    ],
    "image": "/assets/img/w-9000125360-1.webp",
    "image2": null,
    "url": "/products/zymova-zhyletka-j09-9000125360/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymova-zhyletka-j13-9000125396",
    "sku": "J13",
    "name": "Зимова жилетка J13",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1700,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "S",
      "M",
      "XXL"
    ],
    "image": "/assets/img/w-9000125396-1.webp",
    "image2": null,
    "url": "/products/zymova-zhyletka-j13-9000125396/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-ss76-9000137255",
    "sku": "SS76",
    "name": "Зимовий спортивний костюм SS76",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2800,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000137255-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-ss76-9000137255/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-ss69-9000125814",
    "sku": "SS69",
    "name": "Зимовий спортивний костюм SS69",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2600,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125814-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-ss69-9000125814/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-ss77-9000137257",
    "sku": "SS77",
    "name": "Зимовий спортивний костюм SS77",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2800,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000137257-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-ss77-9000137257/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-ss81-9000137264",
    "sku": "SS81",
    "name": "Зимовий спортивний костюм SS81",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2800,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000137264-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-ss81-9000137264/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-ss68-9000125812",
    "sku": "SS68",
    "name": "Зимовий спортивний костюм SS68",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2600,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "XXL"
    ],
    "image": "/assets/img/w-9000125812-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-ss68-9000125812/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-ss74-9000137249",
    "sku": "SS74",
    "name": "Зимовий спортивний костюм SS74",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2800,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "M",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000137249-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-ss74-9000137249/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-ss75-9000137254",
    "sku": "SS75",
    "name": "Зимовий спортивний костюм SS75",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2800,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "M",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000137254-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-ss75-9000137254/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-ss70-9000138054",
    "sku": "SS70",
    "name": "Зимовий спортивний костюм SS70",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2800,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "XXL"
    ],
    "image": "/assets/img/w-9000138054-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-ss70-9000138054/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f105-9000125864",
    "sku": "F105",
    "name": "Утеплена кофта F105",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1500,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125864-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f105-9000125864/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f106-9000125865",
    "sku": "F106",
    "name": "Утеплена кофта F106",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1500,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125865-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f106-9000125865/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f99-9000125925",
    "sku": "F99",
    "name": "Утеплена кофта F99",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1550,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125925-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f99-9000125925/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f107-9000125866",
    "sku": "F107",
    "name": "Утеплена кофта F107",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1500,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125866-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f107-9000125866/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f108-9000125867",
    "sku": "F108",
    "name": "Утеплена кофта F108",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1500,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125867-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f108-9000125867/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f75-9000125874",
    "sku": "F75",
    "name": "Утеплена кофта F75",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1750,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125874-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f75-9000125874/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f97-9000125923",
    "sku": "F97",
    "name": "Утеплена кофта F97",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1550,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XXL"
    ],
    "image": "/assets/img/w-9000125923-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f97-9000125923/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f81-9000125887",
    "sku": "F81",
    "name": "Утеплена кофта F81",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1750,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125887-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f81-9000125887/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f83-9000125889",
    "sku": "F83",
    "name": "Утеплена кофта F83",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1750,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000125889-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f83-9000125889/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f87-9000125896",
    "sku": "F87",
    "name": "Утеплена кофта F87",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1750,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "XXL"
    ],
    "image": "/assets/img/w-9000125896-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f87-9000125896/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f98-9000125924",
    "sku": "F98",
    "name": "Утеплена кофта F98",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1550,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-9000125924-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f98-9000125924/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f100-9000125927",
    "sku": "F100",
    "name": "Утеплена кофта F100",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1550,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-9000125927-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f100-9000125927/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f34-9000125956",
    "sku": "F34",
    "name": "Утеплена кофта F34",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1500,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "XL"
    ],
    "image": "/assets/img/w-9000125956-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f34-9000125956/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f36-9000126043",
    "sku": "F36",
    "name": "Утеплена кофта F36",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1550,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "L",
      "XXL"
    ],
    "image": "/assets/img/w-9000126043-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f36-9000126043/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-f37-9000126044",
    "sku": "F37",
    "name": "Утеплена кофта F37",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1550,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000126044-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-f37-9000126044/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovi-sportyvni-shtany-sp28-9000126179",
    "sku": "SP28",
    "name": "Зимові спортивні штани SP28",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1400,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "pants",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000126179-1.webp",
    "image2": null,
    "url": "/products/zymovi-sportyvni-shtany-sp28-9000126179/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovi-sportyvni-shtany-sp26-9000126194",
    "sku": "SP26",
    "name": "Зимові спортивні штани SP26",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1400,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "pants",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000126194-1.webp",
    "image2": null,
    "url": "/products/zymovi-sportyvni-shtany-sp26-9000126194/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovi-sportyvni-shtany-sp44-9000126198",
    "sku": "SP44",
    "name": "Зимові спортивні штани SP44",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1400,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "pants",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000126198-1.webp",
    "image2": null,
    "url": "/products/zymovi-sportyvni-shtany-sp44-9000126198/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovi-sportyvni-shtany-sp45-9000126209",
    "sku": "SP45",
    "name": "Зимові спортивні штани SP45",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1400,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "pants",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000126209-1.webp",
    "image2": null,
    "url": "/products/zymovi-sportyvni-shtany-sp45-9000126209/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovi-sportyvni-shtany-sp06-9000126131",
    "sku": "SP06",
    "name": "Зимові спортивні штани SP06",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1400,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "pants",
    "sizes": [
      "S",
      "M",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000126131-1.webp",
    "image2": null,
    "url": "/products/zymovi-sportyvni-shtany-sp06-9000126131/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovi-sportyvni-shtany-sp48-9000126196",
    "sku": "SP48",
    "name": "Зимові спортивні штани SP48",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1400,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "pants",
    "sizes": [
      "S",
      "M",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000126196-1.webp",
    "image2": null,
    "url": "/products/zymovi-sportyvni-shtany-sp48-9000126196/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovi-sportyvni-shtany-sp46-9000126211",
    "sku": "SP46",
    "name": "Зимові спортивні штани SP46",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1400,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "pants",
    "sizes": [
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000126211-1.webp",
    "image2": null,
    "url": "/products/zymovi-sportyvni-shtany-sp46-9000126211/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovi-sportyvni-shtany-sp07-9000126132",
    "sku": "SP07",
    "name": "Зимові спортивні штани SP07",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1400,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "pants",
    "sizes": [
      "S",
      "M",
      "XXL"
    ],
    "image": "/assets/img/w-9000126132-1.webp",
    "image2": null,
    "url": "/products/zymovi-sportyvni-shtany-sp07-9000126132/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "zymovi-sportyvni-shtany-sp27-9000126195",
    "sku": "SP27",
    "name": "Зимові спортивні штани SP27",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1400,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "pants",
    "sizes": [
      "M",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9000126195-1.webp",
    "image2": null,
    "url": "/products/zymovi-sportyvni-shtany-sp27-9000126195/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-2666-9100084105",
    "sku": "2666",
    "name": "Утеплена кофта 2666",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1039,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9100084105-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-2666-9100084105/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-3557-9100084109",
    "sku": "3557",
    "name": "Утеплена кофта 3557",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1039,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9100084109-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-3557-9100084109/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-3884-9100084112",
    "sku": "3884",
    "name": "Утеплена кофта 3884",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1039,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9100084112-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-3884-9100084112/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "vitrovka-7078-9100084018",
    "sku": "7078",
    "name": "Вітровка 7078",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1699,
    "oldPrice": null,
    "badge": "🍂 Демісезон",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9100084018-1.webp",
    "image2": null,
    "url": "/products/vitrovka-7078-9100084018/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "vitrovka-2882-9100084022",
    "sku": "2882",
    "name": "Вітровка 2882",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1699,
    "oldPrice": null,
    "badge": "🍂 Демісезон",
    "cat": "men-jackets",
    "sizes": [
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9100084022-1.webp",
    "image2": null,
    "url": "/products/vitrovka-2882-9100084022/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-2137-9100084103",
    "sku": "2137",
    "name": "Утеплена кофта 2137",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1039,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-9100084103-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-2137-9100084103/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kofta-1205-9100084108",
    "sku": "1205",
    "name": "Утеплена кофта 1205",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1039,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9100084108-1.webp",
    "image2": null,
    "url": "/products/uteplena-kofta-1205-9100084108/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kurtka-1866-9200194863",
    "sku": "1866",
    "name": "Утеплена куртка 1866",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2000,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9200194863-1.webp",
    "image2": null,
    "url": "/products/uteplena-kurtka-1866-9200194863/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kurtka-1861-9200194647",
    "sku": "1861",
    "name": "Утеплена куртка 1861",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2200,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-9200194647-1.webp",
    "image2": null,
    "url": "/products/uteplena-kurtka-1861-9200194647/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kurtka-1862-9200194653",
    "sku": "1862",
    "name": "Утеплена куртка 1862",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2200,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-9200194653-1.webp",
    "image2": null,
    "url": "/products/uteplena-kurtka-1862-9200194653/",
    "brand": null,
    "brandName": "",
    "origin": null
  },
  {
    "slug": "uteplena-kurtka-1869-9200194901",
    "sku": "1869",
    "name": "Утеплена куртка 1869",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2300,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-9200194901-1.webp",
    "image2": null,
    "url": "/products/uteplena-kurtka-1869-9200194901/",
    "brand": null,
    "brandName": "",
    "origin": null
  }
];
