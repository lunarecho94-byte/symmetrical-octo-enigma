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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "uteplena-kurtka-203ku-9900190069",
    "sku": "203KU",
    "name": "Утеплена куртка 203KU",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1360,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "48",
      "50",
      "52"
    ],
    "image": "/assets/img/w-9900190069-1.webp",
    "image2": null,
    "url": "/products/uteplena-kurtka-203ku-9900190069/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "uteplena-kurtka-204ku-9900190070",
    "sku": "204KU",
    "name": "Утеплена куртка 204KU",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1360,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "48",
      "50",
      "52"
    ],
    "image": "/assets/img/w-9900190070-1.webp",
    "image2": null,
    "url": "/products/uteplena-kurtka-204ku-9900190070/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "svitshot-na-flisi-s2015-9800131796",
    "sku": "S2015",
    "name": "Світшот на флісі S2015",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1450,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-9800131796-1.webp",
    "image2": null,
    "url": "/products/svitshot-na-flisi-s2015-9800131796/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "svitshot-na-flisi-s2002-9800131712",
    "sku": "S2002",
    "name": "Світшот на флісі S2002",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1050,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-9800131712-1.webp",
    "image2": null,
    "url": "/products/svitshot-na-flisi-s2002-9800131712/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "kofta-na-flisi-s2003-9800131716",
    "sku": "S2003",
    "name": "Кофта на флісі S2003",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1050,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-9800131716-1.webp",
    "image2": null,
    "url": "/products/kofta-na-flisi-s2003-9800131716/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "kofta-na-flisi-s2004-9800131720",
    "sku": "S2004",
    "name": "Кофта на флісі S2004",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1050,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-9800131720-1.webp",
    "image2": null,
    "url": "/products/kofta-na-flisi-s2004-9800131720/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "kofta-na-flisi-s2011-9800131748",
    "sku": "S2011",
    "name": "Кофта на флісі S2011",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1050,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-9800131748-1.webp",
    "image2": null,
    "url": "/products/kofta-na-flisi-s2011-9800131748/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "svitshot-na-flisi-s2013-9800131793",
    "sku": "S2013",
    "name": "Світшот на флісі S2013",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1450,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "XL"
    ],
    "image": "/assets/img/w-9800131793-1.webp",
    "image2": null,
    "url": "/products/svitshot-na-flisi-s2013-9800131793/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "svitshot-na-flisi-s2014-9800131795",
    "sku": "S2014",
    "name": "Світшот на флісі S2014",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1450,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "XL"
    ],
    "image": "/assets/img/w-9800131795-1.webp",
    "image2": null,
    "url": "/products/svitshot-na-flisi-s2014-9800131795/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "zymova-kurtka-0093-9700186263",
    "sku": "0093",
    "name": "Зимова куртка 0093",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1499,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9700186263-1.webp",
    "image2": null,
    "url": "/products/zymova-kurtka-0093-9700186263/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "uteplene-khudi-9692-9700245494",
    "sku": "9692",
    "name": "Утеплене худі 9692",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1070,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-9700245494-1.webp",
    "image2": null,
    "url": "/products/uteplene-khudi-9692-9700245494/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "zhyletka-nf08d-9600021117",
    "sku": "Nf08d",
    "name": "Жилетка Nf08d",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1400,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "S",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9600021117-1.webp",
    "image2": null,
    "url": "/products/zhyletka-nf08d-9600021117/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "zhyletka-nf01-9600019742",
    "sku": "Nf01",
    "name": "Жилетка Nf01",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1390,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "S",
      "M",
      "XL"
    ],
    "image": "/assets/img/w-9600019742-1.webp",
    "image2": null,
    "url": "/products/zhyletka-nf01-9600019742/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "zhyletka-nf02-9600019745",
    "sku": "Nf02",
    "name": "Жилетка Nf02",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1390,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "S",
      "M",
      "XL"
    ],
    "image": "/assets/img/w-9600019745-1.webp",
    "image2": null,
    "url": "/products/zhyletka-nf02-9600019745/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "uteplena-kurtka-nf11-9600022131",
    "sku": "Nf11",
    "name": "Утеплена куртка Nf11",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1500,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9600022131-1.webp",
    "image2": null,
    "url": "/products/uteplena-kurtka-nf11-9600022131/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-7202-9500023465",
    "sku": "7202",
    "name": "Зимовий спортивний костюм 7202",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2240,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9500023465-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-7202-9500023465/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-7203-9500023466",
    "sku": "7203",
    "name": "Зимовий спортивний костюм 7203",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2240,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9500023466-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-7203-9500023466/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-7215-9500024887",
    "sku": "7215",
    "name": "Зимовий спортивний костюм 7215",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2190,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-9500024887-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-7215-9500024887/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-7307-9500077015",
    "sku": "7307",
    "name": "Зимовий спортивний костюм 7307",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2490,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-9500077015-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-7307-9500077015/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-7308-9500077016",
    "sku": "7308",
    "name": "Зимовий спортивний костюм 7308",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2490,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-9500077016-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-7308-9500077016/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-7205-9500023468",
    "sku": "7205",
    "name": "Зимовий спортивний костюм 7205",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2240,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9500023468-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-7205-9500023468/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-7208-9500023613",
    "sku": "7208",
    "name": "Зимовий спортивний костюм 7208",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2390,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "XL"
    ],
    "image": "/assets/img/w-9500023613-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-7208-9500023613/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-7217-9500024889",
    "sku": "7217",
    "name": "Зимовий спортивний костюм 7217",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2190,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-9500024889-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-7217-9500024889/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "zymovyi-sportyvnyi-kostium-7309-9500077017",
    "sku": "7309",
    "name": "Зимовий спортивний костюм 7309",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2490,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "XL"
    ],
    "image": "/assets/img/w-9500077017-1.webp",
    "image2": null,
    "url": "/products/zymovyi-sportyvnyi-kostium-7309-9500077017/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "zhyletka-7248-9500039215",
    "sku": "7248",
    "name": "Жилетка 7248",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1540,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9500039215-1.webp",
    "image2": null,
    "url": "/products/zhyletka-7248-9500039215/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "zhyletka-7362-9500213920",
    "sku": "7362",
    "name": "Жилетка 7362",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2140,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-9500213920-1.webp",
    "image2": null,
    "url": "/products/zhyletka-7362-9500213920/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "zhyletka-7363-9500213921",
    "sku": "7363",
    "name": "Жилетка 7363",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2140,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-9500213921-1.webp",
    "image2": null,
    "url": "/products/zhyletka-7363-9500213921/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "zhyletka-7246-9500039212",
    "sku": "7246",
    "name": "Жилетка 7246",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1540,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "S",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9500039212-1.webp",
    "image2": null,
    "url": "/products/zhyletka-7246-9500039212/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "zhyletka-7247-9500039213",
    "sku": "7247",
    "name": "Жилетка 7247",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1540,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "M",
      "L",
      "XXL"
    ],
    "image": "/assets/img/w-9500039213-1.webp",
    "image2": null,
    "url": "/products/zhyletka-7247-9500039213/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "uteplene-khudi-7292-9500069526",
    "sku": "7292",
    "name": "Утеплене худі 7292",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1590,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-9500069526-1.webp",
    "image2": null,
    "url": "/products/uteplene-khudi-7292-9500069526/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "svetr-7298-9500069773",
    "sku": "7298",
    "name": "Светр 7298",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1290,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9500069773-1.webp",
    "image2": null,
    "url": "/products/svetr-7298-9500069773/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "svetr-7299-9500069774",
    "sku": "7299",
    "name": "Светр 7299",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1290,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9500069774-1.webp",
    "image2": null,
    "url": "/products/svetr-7299-9500069774/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "svetr-7300-9500069776",
    "sku": "7300",
    "name": "Светр 7300",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1290,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9500069776-1.webp",
    "image2": null,
    "url": "/products/svetr-7300-9500069776/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "svetr-7301-9500069786",
    "sku": "7301",
    "name": "Светр 7301",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1290,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9500069786-1.webp",
    "image2": null,
    "url": "/products/svetr-7301-9500069786/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "uteplena-kurtka-7295-9500069614",
    "sku": "7295",
    "name": "Утеплена куртка 7295",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2690,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-9500069614-1.webp",
    "image2": null,
    "url": "/products/uteplena-kurtka-7295-9500069614/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "uteplena-kurtka-7296-9500069619",
    "sku": "7296",
    "name": "Утеплена куртка 7296",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2690,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-9500069619-1.webp",
    "image2": null,
    "url": "/products/uteplena-kurtka-7296-9500069619/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "uteplena-kurtka-7294-9500069610",
    "sku": "7294",
    "name": "Утеплена куртка 7294",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2690,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-9500069610-1.webp",
    "image2": null,
    "url": "/products/uteplena-kurtka-7294-9500069610/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "uteplena-kurtka-7302-9500071944",
    "sku": "7302",
    "name": "Утеплена куртка 7302",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2390,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-9500071944-1.webp",
    "image2": null,
    "url": "/products/uteplena-kurtka-7302-9500071944/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  },
  {
    "slug": "zhyletka-028-9400213070",
    "sku": "#028",
    "name": "Жилетка #028",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1900,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "XS",
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-9400213070-1.webp",
    "image2": null,
    "url": "/products/zhyletka-028-9400213070/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "zhyletka-027-9400213069",
    "sku": "#027",
    "name": "Жилетка #027",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1900,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "XS",
      "S",
      "M"
    ],
    "image": "/assets/img/w-9400213069-1.webp",
    "image2": null,
    "url": "/products/zhyletka-027-9400213069/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "zhyletka-030-9400213073",
    "sku": "#030",
    "name": "Жилетка #030",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1900,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "S",
      "M",
      "XL"
    ],
    "image": "/assets/img/w-9400213073-1.webp",
    "image2": null,
    "url": "/products/zhyletka-030-9400213073/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "zhyletka-s02-9300062621",
    "sku": "С02",
    "name": "Жилетка С02",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1700,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "M",
      "L",
      "XL",
      "XXL",
      "XXXL"
    ],
    "image": "/assets/img/w-9300062621-1.webp",
    "image2": null,
    "url": "/products/zhyletka-s02-9300062621/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "uteplene-khudi-l09-9300062662",
    "sku": "L09",
    "name": "Утеплене худі L09",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1250,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9300062662-1.webp",
    "image2": null,
    "url": "/products/uteplene-khudi-l09-9300062662/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "flisova-kofta-f012-9300062823",
    "sku": "F012",
    "name": "Флісова кофта F012",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1050,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XXL"
    ],
    "image": "/assets/img/w-9300062823-1.webp",
    "image2": null,
    "url": "/products/flisova-kofta-f012-9300062823/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "flisova-kofta-f011-9300062822",
    "sku": "F011",
    "name": "Флісова кофта F011",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1050,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-9300062822-1.webp",
    "image2": null,
    "url": "/products/flisova-kofta-f011-9300062822/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "zhyletka-l019-9300063675",
    "sku": "L019",
    "name": "Жилетка L019",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1600,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "S",
      "M",
      "XXL"
    ],
    "image": "/assets/img/w-9300063675-1.webp",
    "image2": null,
    "url": "/products/zhyletka-l019-9300063675/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "zhyletka-l020-9300063676",
    "sku": "L020",
    "name": "Жилетка L020",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1600,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "S",
      "M",
      "XXL"
    ],
    "image": "/assets/img/w-9300063676-1.webp",
    "image2": null,
    "url": "/products/zhyletka-l020-9300063676/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "uteplena-kurtka-f024-9300070329",
    "sku": "F024",
    "name": "Утеплена куртка F024",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 2800,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "L",
      "XXL"
    ],
    "image": "/assets/img/w-9300070329-1.webp",
    "image2": null,
    "url": "/products/uteplena-kurtka-f024-9300070329/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
  {
    "slug": "flisova-kofta-z-kapiushonom-tnf029-9300070545",
    "sku": "TNF029",
    "name": "Флісова кофта з капюшоном TNF029",
    "short": "Якісне пошиття • Зручна посадка",
    "price": 1650,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-9300070545-1.webp",
    "image2": null,
    "url": "/products/flisova-kofta-z-kapiushonom-tnf029-9300070545/",
    "brand": null,
    "brandName": "",
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "demi"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "demi"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter",
      "demi"
    ]
  },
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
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
    "origin": null,
    "isNew": true,
    "seasons": [
      "winter"
    ]
  }
];
