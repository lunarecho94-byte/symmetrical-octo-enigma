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
    "slug": "zymova-cholovicha-kurtka-z-khutrom-na-kaptiushoni-chorna",
    "sku": "2445",
    "name": "Зимова чоловіча куртка з хутром на капюшоні, чорна",
    "short": "Знімний капюшон зі знімним хутром • 4 кишені на блискавках + внутрішня кишеня",
    "price": 2550,
    "oldPrice": null,
    "badge": "❄️ До −25°C",
    "cat": "men-jackets",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5675597-1.webp",
    "image2": "/assets/img/w-5675597-2.webp",
    "url": "/products/zymova-cholovicha-kurtka-z-khutrom-na-kaptiushoni-chorna/"
  },
  {
    "slug": "zymova-kurtka-cholovicha-prime-chorna",
    "sku": "2595 чор",
    "name": "Зимова чоловіча куртка Prime, чорна",
    "short": "Знімний капюшон зі шнурком-утяжкою • Бічні кишені + 2 внутрішні",
    "price": 2900,
    "oldPrice": null,
    "badge": "🔥 Холофайбер 250",
    "cat": "men-jackets",
    "sizes": [
      "2XL",
      "3XL",
      "4XL"
    ],
    "image": "/assets/img/w-5628994-1.webp",
    "image2": "/assets/img/w-5628994-2.webp",
    "url": "/products/zymova-kurtka-cholovicha-prime-chorna/"
  },
  {
    "slug": "zymova-kurtka-cholovicha-prime-sira",
    "sku": "2595 сір",
    "name": "Зимова чоловіча куртка Prime, сіра",
    "short": "Знімний капюшон зі шнурком-утяжкою • Бічні кишені + 2 внутрішні",
    "price": 2900,
    "oldPrice": null,
    "badge": "🔥 Холофайбер 250",
    "cat": "men-jackets",
    "sizes": [
      "M",
      "2XL",
      "3XL",
      "4XL"
    ],
    "image": "/assets/img/w-5628991-1.webp",
    "image2": "/assets/img/w-5628991-2.webp",
    "url": "/products/zymova-kurtka-cholovicha-prime-sira/"
  },
  {
    "slug": "zymova-podovzhena-parka-cholovicha-batal-chorna",
    "sku": "2593 чор",
    "name": "Зимова подовжена парка БАТАЛ, чорна",
    "short": "Подвійний бігунок блискавки + кнопки • 2 кишені на блискавках + 2 на кнопках + внутрішня",
    "price": 2200,
    "oldPrice": null,
    "badge": "📏 Великі розміри",
    "cat": "men-jackets",
    "sizes": [
      "5XL",
      "6XL",
      "7XL"
    ],
    "image": "/assets/img/w-5629000-1.webp",
    "image2": "/assets/img/w-5629000-2.webp",
    "url": "/products/zymova-podovzhena-parka-cholovicha-batal-chorna/"
  },
  {
    "slug": "zymova-cholovicha-kurtka-stobana-chorna",
    "sku": "2444",
    "name": "Зимова чоловіча стьобана куртка, чорна",
    "short": "Знімний капюшон, утяжки на капюшоні та поясі • Кишеня на грудях + 2 бічні + 2 внутрішні",
    "price": 2250,
    "oldPrice": null,
    "badge": "❄️ До −25°C",
    "cat": "men-jackets",
    "sizes": [
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-4782301-1.webp",
    "image2": "/assets/img/w-4782301-2.webp",
    "url": "/products/zymova-cholovicha-kurtka-stobana-chorna/"
  },
  {
    "slug": "zymova-cholovicha-kurtka-wp-z-kaptiushonom-chorna",
    "sku": "2120 чор",
    "name": "Зимова чоловіча куртка WP з капюшоном, чорна",
    "short": "Прогумована блискавка + вітрозахисна планка • Бічні кишені та кишеня на рукаві на блискавках",
    "price": 2200,
    "oldPrice": null,
    "badge": "❄️ До −20°C",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-320136-1.webp",
    "image2": "/assets/img/w-320136-2.webp",
    "url": "/products/zymova-cholovicha-kurtka-wp-z-kaptiushonom-chorna/"
  },
  {
    "slug": "zymova-cholovicha-kurtka-wp-z-kaptiushonom-khaki",
    "sku": "2120 хак",
    "name": "Зимова чоловіча куртка WP з капюшоном, хакі",
    "short": "Прогумована блискавка + вітрозахисна планка • Бічні кишені та кишеня на рукаві на блискавках",
    "price": 2200,
    "oldPrice": null,
    "badge": "❄️ До −20°C",
    "cat": "men-jackets",
    "sizes": [
      "L",
      "XL",
      "3XL"
    ],
    "image": "/assets/img/w-3801840-1.webp",
    "image2": "/assets/img/w-3801840-2.webp",
    "url": "/products/zymova-cholovicha-kurtka-wp-z-kaptiushonom-khaki/"
  },
  {
    "slug": "cholovicha-kurtka-batal-uteplena-na-flisi-chorna",
    "sku": "2590 чор",
    "name": "Чоловіча утеплена куртка БАТАЛ на флісі, чорна",
    "short": "Знімний капюшон • Кишені на блискавках + 2 внутрішні",
    "price": 2050,
    "oldPrice": null,
    "badge": "📏 Розміри 64–72",
    "cat": "men-jackets",
    "sizes": [
      "64",
      "66",
      "68",
      "70",
      "72"
    ],
    "image": "/assets/img/w-5585265-1.webp",
    "image2": "/assets/img/w-5585265-2.webp",
    "url": "/products/cholovicha-kurtka-batal-uteplena-na-flisi-chorna/"
  },
  {
    "slug": "cholovicha-kurtka-batal-uteplena-sira",
    "sku": "2585 сір",
    "name": "Чоловіча утеплена куртка БАТАЛ, сіра",
    "short": "Знімний капюшон • Кишені на блискавках + 2 внутрішні",
    "price": 1930,
    "oldPrice": null,
    "badge": "📏 Розміри 64–72",
    "cat": "men-jackets",
    "sizes": [
      "64",
      "66",
      "68",
      "70",
      "72"
    ],
    "image": "/assets/img/w-5602067-1.webp",
    "image2": "/assets/img/w-5602067-2.webp",
    "url": "/products/cholovicha-kurtka-batal-uteplena-sira/"
  },
  {
    "slug": "cholovicha-stobana-kurtka-batal-z-kaptiushonom-chorna",
    "sku": "2206",
    "name": "Чоловіча стьобана куртка БАТАЛ з капюшоном, чорна",
    "short": "Знімний капюшон • Кишеня на грудях + бічні на блискавках + 2 внутрішні",
    "price": 1600,
    "oldPrice": null,
    "badge": "💸 Найкраща ціна",
    "cat": "men-jackets",
    "sizes": [
      "4XL",
      "5XL"
    ],
    "image": "/assets/img/w-2003850-1.webp",
    "image2": "/assets/img/w-2003850-2.webp",
    "url": "/products/cholovicha-stobana-kurtka-batal-z-kaptiushonom-chorna/"
  },
  {
    "slug": "dublianka-cholovicha-chorna-na-khutri",
    "sku": "2588",
    "name": "Дублянка чоловіча на хутрі, чорна",
    "short": "Коміp з ремінцем • 2 бічні + 2 внутрішні кишені",
    "price": 2600,
    "oldPrice": null,
    "badge": "🧥 Хутро всередині",
    "cat": "leather",
    "sizes": [
      "50",
      "52",
      "54",
      "56",
      "58"
    ],
    "image": "/assets/img/w-5602089-1.webp",
    "image2": "/assets/img/w-5602089-2.webp",
    "url": "/products/dublianka-cholovicha-chorna-na-khutri/"
  },
  {
    "slug": "dublianka-cholovicha-klasychna-na-khutri",
    "sku": "2591",
    "name": "Дублянка чоловіча класична на хутрі",
    "short": "Комір з ремінцем • 2 бічні + 2 внутрішні кишені",
    "price": 2250,
    "oldPrice": null,
    "badge": "🧥 Хутро всередині",
    "cat": "leather",
    "sizes": [
      "50",
      "52",
      "54",
      "56",
      "58"
    ],
    "image": "/assets/img/w-5602094-1.webp",
    "image2": "/assets/img/w-5602094-2.webp",
    "url": "/products/dublianka-cholovicha-klasychna-na-khutri/"
  },
  {
    "slug": "cholovicha-shkiriana-kurtka-kosukha-na-khutri-chorna",
    "sku": "2450",
    "name": "Чоловіча шкіряна косуха на хутрі, чорна",
    "short": "2 бічні + 2 нагрудні кишені на блискавках • 2 внутрішні кишені на блискавках",
    "price": 2850,
    "oldPrice": null,
    "badge": "🖤 Косуха",
    "cat": "leather",
    "sizes": [
      "50",
      "52",
      "54",
      "56",
      "58",
      "60"
    ],
    "image": "/assets/img/w-4811763-1.webp",
    "image2": "/assets/img/w-4811763-2.webp",
    "url": "/products/cholovicha-shkiriana-kurtka-kosukha-na-khutri-chorna/"
  },
  {
    "slug": "chorna-shkiriana-kurtka-na-khutri-z-kysheniamy-na-grudiakh",
    "sku": "2497",
    "name": "Шкіряна куртка на чорному хутрі з нагрудними кишенями",
    "short": "Бічні кишені на блискавках + нагрудні • Внутрішня кишеня",
    "price": 2650,
    "oldPrice": null,
    "badge": "🧥 Хутро всередині",
    "cat": "leather",
    "sizes": [
      "48",
      "50",
      "52",
      "54",
      "56",
      "58"
    ],
    "image": "/assets/img/w-5132295-1.webp",
    "image2": "/assets/img/w-5132295-2.webp",
    "url": "/products/chorna-shkiriana-kurtka-na-khutri-z-kysheniamy-na-grudiakh/"
  },
  {
    "slug": "shkiriana-kurtka-klasychna-na-khutri",
    "sku": "2487",
    "name": "Шкіряна куртка класична на хутрі",
    "short": "Бічні кишені на кнопках • Внутрішня кишеня",
    "price": 2650,
    "oldPrice": null,
    "badge": "🧥 Хутро всередині",
    "cat": "leather",
    "sizes": [
      "48",
      "50",
      "52",
      "54",
      "56",
      "58"
    ],
    "image": "/assets/img/w-5132296-1.webp",
    "image2": "/assets/img/w-5132296-2.webp",
    "url": "/products/shkiriana-kurtka-klasychna-na-khutri/"
  },
  {
    "slug": "zhinocha-kurtka-kosukha-na-khutri",
    "sku": "6007",
    "name": "Жіноча косуха на хутрі",
    "short": "Ремінь на поясі та манжетах • Металеві застібки та декоративні кнопки",
    "price": 3050,
    "oldPrice": null,
    "badge": "🖤 Косуха",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-4811786-1.webp",
    "image2": "/assets/img/w-4811786-2.webp",
    "url": "/products/zhinocha-kurtka-kosukha-na-khutri/"
  },
  {
    "slug": "zhinocha-kurtka-na-biopukhu-svitlo-sira",
    "sku": "6025 сір",
    "name": "Жіноча зимова куртка на біопуху, світло-сіра",
    "short": "Вшитий капюшон • Блискавка + вітрозахисна планка на кнопках",
    "price": 2500,
    "oldPrice": null,
    "badge": "🪶 Біопух",
    "cat": "women",
    "sizes": [
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5508389-1.webp",
    "image2": "/assets/img/w-5508389-2.webp",
    "url": "/products/zhinocha-kurtka-na-biopukhu-svitlo-sira/"
  },
  {
    "slug": "zhinocha-kurtka-na-biopukhu-synia",
    "sku": "6025 син",
    "name": "Жіноча зимова куртка на біопуху, синя",
    "short": "Вшитий капюшон • Блискавка + вітрозахисна планка на кнопках",
    "price": 2500,
    "oldPrice": null,
    "badge": "🪶 Біопух",
    "cat": "women",
    "sizes": [
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5508385-1.webp",
    "image2": "/assets/img/w-5508385-2.webp",
    "url": "/products/zhinocha-kurtka-na-biopukhu-synia/"
  },
  {
    "slug": "zhinocha-podovzhena-uteplena-kurtka-bezheva",
    "sku": "6028 беж",
    "name": "Жіноча подовжена утеплена куртка, бежева",
    "short": "Подовжений крій • Бічні кишені + декоративні клапани",
    "price": 2000,
    "oldPrice": null,
    "badge": "✨ Подовжена",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-5563089-1.webp",
    "image2": "/assets/img/w-5563089-2.webp",
    "url": "/products/zhinocha-podovzhena-uteplena-kurtka-bezheva/"
  },
  {
    "slug": "zhinocha-korotka-uteplena-kurtka-chorna",
    "sku": "6027 чор",
    "name": "Жіноча коротка утеплена куртка, чорна",
    "short": "Високий комір без капюшона • Пояс зі шнурком-утяжкою",
    "price": 1900,
    "oldPrice": null,
    "badge": "✨ Високий комір",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-5563080-1.webp",
    "image2": "/assets/img/w-5563080-2.webp",
    "url": "/products/zhinocha-korotka-uteplena-kurtka-chorna/"
  },
  {
    "slug": "zhinocha-korotka-uteplena-kurtka-korychneva",
    "sku": "6027 кор",
    "name": "Жіноча коротка утеплена куртка, коричнева",
    "short": "Високий комір без капюшона • Пояс зі шнурком-утяжкою",
    "price": 1900,
    "oldPrice": null,
    "badge": "✨ Високий комір",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-5563084-1.webp",
    "image2": "/assets/img/w-5563084-2.webp",
    "url": "/products/zhinocha-korotka-uteplena-kurtka-korychneva/"
  },
  {
    "slug": "zhinochyi-uteplenyi-kostium-taen-chornyi",
    "sku": "6030 чор",
    "name": "Жіночий утеплений костюм Taen, чорний",
    "short": "Кофта + штани • Вишитий напис",
    "price": 2600,
    "oldPrice": null,
    "badge": "🧸 На плюші",
    "cat": "women",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-5508379-1.webp",
    "image2": "/assets/img/w-5508379-2.webp",
    "url": "/products/zhinochyi-uteplenyi-kostium-taen-chornyi/"
  },
  {
    "slug": "zhinochyi-uteplenyi-kostium-taen-molochnyi",
    "sku": "6030 мол",
    "name": "Жіночий утеплений костюм Taen, молочний",
    "short": "Кофта + штани • Вишитий напис",
    "price": 2600,
    "oldPrice": null,
    "badge": "🧸 На плюші",
    "cat": "women",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-5508381-1.webp",
    "image2": "/assets/img/w-5508381-2.webp",
    "url": "/products/zhinochyi-uteplenyi-kostium-taen-molochnyi/"
  },
  {
    "slug": "zhinocha-uteplena-zhyletka-chorna",
    "sku": "6015 чор",
    "name": "Жіноча утеплена жилетка, чорна",
    "short": "Комір-стійка • 2 бічні кишені",
    "price": 1380,
    "oldPrice": null,
    "badge": "🧥 Жилет",
    "cat": "women",
    "sizes": [
      "42",
      "44",
      "46",
      "48",
      "50"
    ],
    "image": "/assets/img/w-5179418-1.webp",
    "image2": "/assets/img/w-5179418-2.webp",
    "url": "/products/zhinocha-uteplena-zhyletka-chorna/"
  },
  {
    "slug": "zhinocha-uteplena-zhyletka-sira",
    "sku": "6015 сір",
    "name": "Жіноча утеплена жилетка, сіра",
    "short": "Комір-стійка • 2 бічні кишені",
    "price": 1380,
    "oldPrice": null,
    "badge": "🧥 Жилет",
    "cat": "women",
    "sizes": [
      "42",
      "44",
      "46",
      "48",
      "50"
    ],
    "image": "/assets/img/w-5179416-1.webp",
    "image2": "/assets/img/w-5179416-2.webp",
    "url": "/products/zhinocha-uteplena-zhyletka-sira/"
  },
  {
    "slug": "cholovichyi-uteplenyi-zhylet-batal-chornyi",
    "sku": "2431 чор",
    "name": "Чоловічий утеплений жилет БАТАЛ, чорний",
    "short": "Знімний капюшон • Кишені на блискавках + 2 внутрішні",
    "price": 1450,
    "oldPrice": null,
    "badge": "📏 Розміри 64–70",
    "cat": "vests",
    "sizes": [
      "64",
      "66",
      "68",
      "70"
    ],
    "image": "/assets/img/w-4449966-1.webp",
    "image2": "/assets/img/w-4449966-2.webp",
    "url": "/products/cholovichyi-uteplenyi-zhylet-batal-chornyi/"
  },
  {
    "slug": "cholovicha-zhyletka-rq-chorna",
    "sku": "2474 чор",
    "name": "Чоловіча утеплена жилетка R&Q, чорна",
    "short": "Кишені на блискавках + 2 внутрішні • Пояс на резинці",
    "price": 1080,
    "oldPrice": null,
    "badge": "💸 Найкраща ціна",
    "cat": "vests",
    "sizes": [
      "L",
      "XL",
      "2XL",
      "3XL",
      "4XL"
    ],
    "image": "/assets/img/w-5011573-1.webp",
    "image2": "/assets/img/w-5011573-2.webp",
    "url": "/products/cholovicha-zhyletka-rq-chorna/"
  },
  {
    "slug": "cholovichyi-uteplenyi-sportyvnyi-kostium-batal-fm-chornyi",
    "sku": "2600 чор",
    "name": "Чоловічий утеплений спортивний костюм БАТАЛ FM, чорний",
    "short": "Кофта + прямі штани • Вишитий логотип",
    "price": 2950,
    "oldPrice": null,
    "badge": "🇹🇷 Туреччина",
    "cat": "knit",
    "sizes": [
      "3XL",
      "4XL",
      "5XL"
    ],
    "image": "/assets/img/w-5644923-1.webp",
    "image2": "/assets/img/w-5644923-2.webp",
    "url": "/products/cholovichyi-uteplenyi-sportyvnyi-kostium-batal-fm-chornyi/"
  },
  {
    "slug": "cholovichyi-uteplenyi-kostium-hood-na-flisi-chornyi",
    "sku": "2570 чор",
    "name": "Чоловічий утеплений костюм Hood на флісі, чорний",
    "short": "Худі з капюшоном + штани • 4 кишені у штанах + кишеня в кофті",
    "price": 1750,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5486167-1.webp",
    "image2": "/assets/img/w-5486167-2.webp",
    "url": "/products/cholovichyi-uteplenyi-kostium-hood-na-flisi-chornyi/"
  },
  {
    "slug": "kofta-cholovicha-flisova-fm-chorna",
    "sku": "2549 чор",
    "name": "Чоловіча флісова кофта FM, чорна",
    "short": "2 кишені на блискавках • Манжети та пояс на тонкій резинці",
    "price": 1400,
    "oldPrice": null,
    "badge": "🇹🇷 Туреччина",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5442845-1.webp",
    "image2": "/assets/img/w-5442845-2.webp",
    "url": "/products/kofta-cholovicha-flisova-fm-chorna/"
  },
  {
    "slug": "kofta-cholovicha-flisova-oversize-chorna",
    "sku": "2517 чор",
    "name": "Чоловіча флісова кофта Oversize, чорна",
    "short": "Вільний крій Oversize • Кишеня на рукаві",
    "price": 1500,
    "oldPrice": null,
    "badge": "🇺🇦 Україна",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-5224556-1.webp",
    "image2": "/assets/img/w-5224556-2.webp",
    "url": "/products/kofta-cholovicha-flisova-oversize-chorna/"
  },
  {
    "slug": "cholovichi-utepleni-dzhynsy-temno-siri-z-nakladnymy-kyshenamy",
    "sku": "2469",
    "name": "Чоловічі утеплені джинси з накладними кишенями, темно-сірі",
    "short": "6 кишень: 2 бічні, 2 накладні, 2 задні • Пояс-резинка + шнурок",
    "price": 1850,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "29",
      "30",
      "31",
      "32",
      "33",
      "34",
      "36",
      "38"
    ],
    "image": "/assets/img/w-4884322-1.webp",
    "image2": "/assets/img/w-4884322-2.webp",
    "url": "/products/cholovichi-utepleni-dzhynsy-temno-siri-z-nakladnymy-kyshenamy/"
  },
  {
    "slug": "cholovichi-utepleni-dzhynsy-kargo-vv-chorni",
    "sku": "2601",
    "name": "Чоловічі утеплені джинси карго VV, чорні",
    "short": "Вільний крій карго, 6 кишень • Пояс-резинка + шнурок, є шлівки під ремінь",
    "price": 1750,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "36",
      "38",
      "39",
      "40",
      "42"
    ],
    "image": "/assets/img/w-5634771-1.webp",
    "image2": "/assets/img/w-5634771-2.webp",
    "url": "/products/cholovichi-utepleni-dzhynsy-kargo-vv-chorni/"
  },
  {
    "slug": "cholovichi-utepleni-briuky-ls-na-flisi-khaki",
    "sku": "2471 хак",
    "name": "Чоловічі утеплені брюки LS на флісі, хакі",
    "short": "Пряма штанина • 4 кишені: 2 бічні, 2 задні",
    "price": 1400,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "29",
      "30",
      "31",
      "32",
      "34",
      "36",
      "38"
    ],
    "image": "/assets/img/w-4884329-1.webp",
    "image2": "/assets/img/w-4884329-2.webp",
    "url": "/products/cholovichi-utepleni-briuky-ls-na-flisi-khaki/"
  },
  {
    "slug": "shapka-cholovicha-doker-svitlo-korychneva",
    "sku": "5035 ск",
    "name": "Чоловіча шапка-докер щільної вʼязки, світло-коричнева",
    "short": "Щільна вʼязка • Модель «докер»",
    "price": 660,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "acc",
    "sizes": [
      "56–58"
    ],
    "image": "/assets/img/w-5468508-1.webp",
    "image2": "/assets/img/w-5468508-2.webp",
    "url": "/products/shapka-cholovicha-doker-svitlo-korychneva/"
  },
  {
    "slug": "zhinoche-kashemirove-palto-sire",
    "sku": "Kashemir1",
    "name": "Жіноче кашемірове пальто з поясом, сіре",
    "short": "Пояс на талії • Класичний крій",
    "price": 1510,
    "oldPrice": null,
    "badge": "✨ Кашемір",
    "cat": "women",
    "sizes": [
      "S/M",
      "L/XL"
    ],
    "image": "/assets/img/w-4232474-1.webp",
    "image2": "/assets/img/w-4232474-2.webp",
    "url": "/products/zhinoche-kashemirove-palto-sire/"
  },
  {
    "slug": "zhinoche-kashemirove-palto-bezheve",
    "sku": "Kashemir2",
    "name": "Жіноче кашемірове пальто з поясом, бежеве",
    "short": "Пояс на талії • Класичний крій",
    "price": 1510,
    "oldPrice": null,
    "badge": "✨ Кашемір",
    "cat": "women",
    "sizes": [
      "S/M",
      "L/XL"
    ],
    "image": "/assets/img/w-4232475-1.webp",
    "image2": "/assets/img/w-4232475-2.webp",
    "url": "/products/zhinoche-kashemirove-palto-bezheve/"
  },
  {
    "slug": "khudi-na-flisi-bazove-chorne",
    "sku": "BAZA001",
    "name": "Базове худі на флісі, чорне",
    "short": "Капюшон • Кишеня-кенгуру",
    "price": 1450,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-4053244-1.webp",
    "image2": null,
    "url": "/products/khudi-na-flisi-bazove-chorne/"
  },
  {
    "slug": "khudi-na-flisi-bazove-khaki",
    "sku": "BAZA002",
    "name": "Базове худі на флісі, хакі",
    "short": "Капюшон • Кишеня-кенгуру",
    "price": 1450,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-4053253-1.webp",
    "image2": "/assets/img/w-4053253-2.webp",
    "url": "/products/khudi-na-flisi-bazove-khaki/"
  },
  {
    "slug": "khudi-na-flisi-bazove-koiot",
    "sku": "BAZA003",
    "name": "Базове худі на флісі, койот",
    "short": "Капюшон • Кишеня-кенгуру",
    "price": 1450,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-4053256-1.webp",
    "image2": null,
    "url": "/products/khudi-na-flisi-bazove-koiot/"
  },
  {
    "slug": "zip-khudi-na-flisi-bazove-chorne",
    "sku": "BAZAZIP1",
    "name": "Базове зіп-худі на флісі, чорне",
    "short": "Блискавка на всю довжину • Капюшон",
    "price": 1550,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-4121928-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-bazove-chorne/"
  },
  {
    "slug": "zip-khudi-na-flisi-bazove-khaki",
    "sku": "BAZAZIP2",
    "name": "Базове зіп-худі на флісі, хакі",
    "short": "Блискавка на всю довжину • Капюшон",
    "price": 1550,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-4121930-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-bazove-khaki/"
  },
  {
    "slug": "zip-khudi-na-flisi-bazove-sire",
    "sku": "BAZAZIP3",
    "name": "Базове зіп-худі на флісі, сіре",
    "short": "Блискавка на всю довжину • Капюшон",
    "price": 1550,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-4121931-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-bazove-sire/"
  },
  {
    "slug": "zip-khudi-na-flisi-bazove-koiot",
    "sku": "BAZAZIP4",
    "name": "Базове зіп-худі на флісі, койот",
    "short": "Блискавка на всю довжину • Капюшон",
    "price": 1550,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-4121932-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-bazove-koiot/"
  },
  {
    "slug": "svitshot-na-flisi-z-gerbom-ukrainy-siryi",
    "sku": "MST0001816",
    "name": "Світшот на флісі з гербом України, сірий",
    "short": "Герб — якісний термодрук • Манжети й низ на рібані",
    "price": 1430,
    "oldPrice": null,
    "badge": "🇺🇦 Герб",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-3256038-1.webp",
    "image2": "/assets/img/w-3256038-2.webp",
    "url": "/products/svitshot-na-flisi-z-gerbom-ukrainy-siryi/"
  },
  {
    "slug": "svitshot-na-flisi-z-gerbom-ukrainy-khaki",
    "sku": "MST0001871",
    "name": "Світшот на флісі з гербом України, хакі",
    "short": "Герб — якісний термодрук • Манжети й низ на рібані",
    "price": 1430,
    "oldPrice": null,
    "badge": "🇺🇦 Герб",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-3276646-1.webp",
    "image2": "/assets/img/w-3276646-2.webp",
    "url": "/products/svitshot-na-flisi-z-gerbom-ukrainy-khaki/"
  },
  {
    "slug": "zip-khudi-na-flisi-kyiv",
    "sku": "TZPHR33",
    "name": "Зіп-худі на флісі з принтом «Київ»",
    "short": "Принт — якісний термодрук • Кишеня-кенгуру, капюшон зі шнурком",
    "price": 1650,
    "oldPrice": null,
    "badge": "🇺🇦 Міста України",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-5662455-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-kyiv/"
  },
  {
    "slug": "zip-khudi-na-flisi-lviv",
    "sku": "TZPHR21",
    "name": "Зіп-худі на флісі з принтом «Львів»",
    "short": "Принт — якісний термодрук • Кишеня-кенгуру, капюшон зі шнурком",
    "price": 1650,
    "oldPrice": null,
    "badge": "🇺🇦 Міста України",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-5662318-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-lviv/"
  },
  {
    "slug": "zip-khudi-na-flisi-odesa",
    "sku": "TZPHR17",
    "name": "Зіп-худі на флісі з принтом «Одеса»",
    "short": "Принт — якісний термодрук • Кишеня-кенгуру, капюшон зі шнурком",
    "price": 1650,
    "oldPrice": null,
    "badge": "🇺🇦 Міста України",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-5662300-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-odesa/"
  },
  {
    "slug": "zip-khudi-na-flisi-kharkiv",
    "sku": "TZPHR13",
    "name": "Зіп-худі на флісі з принтом «Харків»",
    "short": "Принт — якісний термодрук • Кишеня-кенгуру, капюшон зі шнурком",
    "price": 1650,
    "oldPrice": null,
    "badge": "🇺🇦 Міста України",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-5662285-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-kharkiv/"
  },
  {
    "slug": "zip-khudi-na-flisi-dnipro",
    "sku": "TZPHR49",
    "name": "Зіп-худі на флісі з принтом «Дніпро»",
    "short": "Принт — якісний термодрук • Кишеня-кенгуру, капюшон зі шнурком",
    "price": 1650,
    "oldPrice": null,
    "badge": "🇺🇦 Міста України",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-5662554-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-dnipro/"
  },
  {
    "slug": "zip-khudi-na-flisi-zaporizhzhia",
    "sku": "TZPHR01",
    "name": "Зіп-худі на флісі з принтом «Запоріжжя»",
    "short": "Принт — якісний термодрук • Кишеня-кенгуру, капюшон зі шнурком",
    "price": 1650,
    "oldPrice": null,
    "badge": "🇺🇦 Міста України",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-5662226-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-zaporizhzhia/"
  },
  {
    "slug": "zip-khudi-na-flisi-chernivtsi",
    "sku": "TZPHR05",
    "name": "Зіп-худі на флісі з принтом «Чернівці»",
    "short": "Принт — якісний термодрук • Кишеня-кенгуру, капюшон зі шнурком",
    "price": 1650,
    "oldPrice": null,
    "badge": "🇺🇦 Міста України",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-5662240-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-chernivtsi/"
  },
  {
    "slug": "zip-khudi-na-flisi-ivano-frankivsk",
    "sku": "TZPHR09",
    "name": "Зіп-худі на флісі з принтом «Івано-Франківськ»",
    "short": "Принт — якісний термодрук • Кишеня-кенгуру, капюшон зі шнурком",
    "price": 1650,
    "oldPrice": null,
    "badge": "🇺🇦 Міста України",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-5662269-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-ivano-frankivsk/"
  },
  {
    "slug": "zip-khudi-na-flisi-kherson",
    "sku": "TZPHR25",
    "name": "Зіп-худі на флісі з принтом «Херсон»",
    "short": "Принт — якісний термодрук • Кишеня-кенгуру, капюшон зі шнурком",
    "price": 1650,
    "oldPrice": null,
    "badge": "🇺🇦 Міста України",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-5662338-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-kherson/"
  },
  {
    "slug": "zip-khudi-na-flisi-mariupol",
    "sku": "TZPHR29",
    "name": "Зіп-худі на флісі з принтом «Маріуполь»",
    "short": "Принт — якісний термодрук • Кишеня-кенгуру, капюшон зі шнурком",
    "price": 1650,
    "oldPrice": null,
    "badge": "🇺🇦 Міста України",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-5662364-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-mariupol/"
  },
  {
    "slug": "zip-khudi-na-flisi-avdiivka",
    "sku": "TZPHR37",
    "name": "Зіп-худі на флісі з принтом «Авдіївка»",
    "short": "Принт — якісний термодрук • Кишеня-кенгуру, капюшон зі шнурком",
    "price": 1650,
    "oldPrice": null,
    "badge": "🇺🇦 Міста України",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-5662467-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-avdiivka/"
  },
  {
    "slug": "zip-khudi-na-flisi-kramatorsk",
    "sku": "TZPHR41",
    "name": "Зіп-худі на флісі з принтом «Краматорськ»",
    "short": "Принт — якісний термодрук • Кишеня-кенгуру, капюшон зі шнурком",
    "price": 1650,
    "oldPrice": null,
    "badge": "🇺🇦 Міста України",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-5662545-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-kramatorsk/"
  },
  {
    "slug": "zip-khudi-na-flisi-melitopol",
    "sku": "TZPHR45",
    "name": "Зіп-худі на флісі з принтом «Мелітополь»",
    "short": "Принт — якісний термодрук • Кишеня-кенгуру, капюшон зі шнурком",
    "price": 1650,
    "oldPrice": null,
    "badge": "🇺🇦 Міста України",
    "cat": "hoodies",
    "sizes": [
      "XS",
      "S",
      "M",
      "L",
      "XL",
      "XXL"
    ],
    "image": "/assets/img/w-5662550-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-na-flisi-melitopol/"
  },
  {
    "slug": "cholovicha-kurtka-softshell-na-flisi-chorna",
    "sku": "W155",
    "name": "Чоловіча куртка Softshell на флісі, чорна",
    "short": "Регульований капюшон • 3 кишені на блискавках",
    "price": 1650,
    "oldPrice": null,
    "badge": "💧 Не продуває",
    "cat": "men-jackets",
    "sizes": [
      "M",
      "L",
      "XL",
      "XXL",
      "3XL"
    ],
    "image": "/assets/img/w-5575168-1.webp",
    "image2": "/assets/img/w-5575168-2.webp",
    "url": "/products/cholovicha-kurtka-softshell-na-flisi-chorna/"
  },
  {
    "slug": "cholovicha-stobana-kurtka-orange",
    "sku": "W069",
    "name": "Чоловіча стьобана куртка Orange, помаранчева",
    "short": "Комір-стійка на кнопці • Манжети з резинкою всередині",
    "price": 920,
    "oldPrice": null,
    "badge": "💸 Найкраща ціна",
    "cat": "men-jackets",
    "sizes": [
      "S"
    ],
    "image": "/assets/img/w-1932216-1.webp",
    "image2": "/assets/img/w-1932216-2.webp",
    "url": "/products/cholovicha-stobana-kurtka-orange/"
  },
  {
    "slug": "zhinochyi-kostium-na-flisi-polu-zip-bordo",
    "sku": "0588-бордо",
    "name": "Жіночий костюм на флісі з полу-зіпом, бордо",
    "short": "Кофта з полу-зіпом + штани • Пояс на резинці",
    "price": 1600,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "women",
    "sizes": [
      "42-44",
      "46-48"
    ],
    "image": "/assets/img/w-5556900-1.webp",
    "image2": "/assets/img/w-5556900-2.webp",
    "url": "/products/zhinochyi-kostium-na-flisi-polu-zip-bordo/"
  },
  {
    "slug": "zhinochyi-kostium-na-flisi-polu-zip-temno-synii",
    "sku": "0588-синій",
    "name": "Жіночий костюм на флісі з полу-зіпом, темно-синій",
    "short": "Кофта з полу-зіпом + штани • Пояс на резинці",
    "price": 1600,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "women",
    "sizes": [
      "42-44",
      "46-48"
    ],
    "image": "/assets/img/w-5556903-1.webp",
    "image2": "/assets/img/w-5556903-2.webp",
    "url": "/products/zhinochyi-kostium-na-flisi-polu-zip-temno-synii/"
  },
  {
    "slug": "zhinochyi-kostium-na-flisi-polu-zip-shoko",
    "sku": "0588-шоко",
    "name": "Жіночий костюм на флісі з полу-зіпом, шоколад",
    "short": "Кофта з полу-зіпом + штани • Пояс на резинці",
    "price": 1600,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "women",
    "sizes": [
      "46-48"
    ],
    "image": "/assets/img/w-5556905-1.webp",
    "image2": "/assets/img/w-5556905-2.webp",
    "url": "/products/zhinochyi-kostium-na-flisi-polu-zip-shoko/"
  },
  {
    "slug": "zhinochyi-kostium-na-flisi-zip-melanzh",
    "sku": "1007-меланж",
    "name": "Жіночий костюм на флісі з блискавкою, меланж",
    "short": "Кофта на блискавці + штани • Пояс на резинці",
    "price": 1700,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "women",
    "sizes": [
      "46-48"
    ],
    "image": "/assets/img/w-5560252-1.webp",
    "image2": "/assets/img/w-5560252-2.webp",
    "url": "/products/zhinochyi-kostium-na-flisi-zip-melanzh/"
  },
  {
    "slug": "zhinochyi-kostium-na-flisi-zip-temno-synii",
    "sku": "1007-синій",
    "name": "Жіночий костюм на флісі з блискавкою, темно-синій",
    "short": "Кофта на блискавці + штани • Пояс на резинці",
    "price": 1700,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "women",
    "sizes": [
      "42-44",
      "46-48"
    ],
    "image": "/assets/img/w-5560256-1.webp",
    "image2": "/assets/img/w-5560256-2.webp",
    "url": "/products/zhinochyi-kostium-na-flisi-zip-temno-synii/"
  },
  {
    "slug": "kurtka-dvostoronnia-militari-melanzh",
    "sku": "Jp127",
    "name": "Двостороння утеплена куртка: мілітарі та меланж",
    "short": "Дві куртки в одній • Камуфляж з одного боку, меланж — з іншого",
    "price": 3900,
    "oldPrice": null,
    "badge": "🔄 Двостороння",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "M"
    ],
    "image": "/assets/img/w-5510748-1.webp",
    "image2": null,
    "url": "/products/kurtka-dvostoronnia-militari-melanzh/"
  },
  {
    "slug": "zhinocha-korotka-kurtka-rozheva",
    "sku": "Jp125",
    "name": "Жіноча коротка утеплена куртка, рожева",
    "short": "Укорочений крій • Низ на резинці",
    "price": 4600,
    "oldPrice": null,
    "badge": "✨ Обʼємна",
    "cat": "women",
    "sizes": [
      "S"
    ],
    "image": "/assets/img/w-5512326-1.webp",
    "image2": null,
    "url": "/products/zhinocha-korotka-kurtka-rozheva/"
  },
  {
    "slug": "utepleny-zhylet-khaki",
    "sku": "Jp124",
    "name": "Утеплений обʼємний жилет, хакі",
    "short": "Обʼємний стьобаний • Комір-стійка",
    "price": 3400,
    "oldPrice": null,
    "badge": "🧥 Жилет",
    "cat": "vests",
    "sizes": [
      "M",
      "L"
    ],
    "image": "/assets/img/w-5512332-1.webp",
    "image2": null,
    "url": "/products/utepleny-zhylet-khaki/"
  },
  {
    "slug": "bomber-militari-fashion",
    "sku": "Jp114",
    "name": "Утеплений бомбер мілітарі з капюшоном",
    "short": "Камуфляжний принт • Капюшон з хутряною опушкою",
    "price": 3600,
    "oldPrice": null,
    "badge": "🪖 Мілітарі",
    "cat": "men-jackets",
    "sizes": [
      "L"
    ],
    "image": "/assets/img/w-5512359-1.webp",
    "image2": "/assets/img/w-5512359-2.webp",
    "url": "/products/bomber-militari-fashion/"
  },
  {
    "slug": "briuky-klosh-chorni-na-flisi",
    "sku": "Jp98",
    "name": "Жіночі брюки кльош на флісі, чорні",
    "short": "Крій кльош • Універсальний чорний колір",
    "price": 2200,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "S",
      "M"
    ],
    "image": "/assets/img/w-5512386-1.webp",
    "image2": null,
    "url": "/products/briuky-klosh-chorni-na-flisi/"
  },
  {
    "slug": "kurtka-tepla-bilo-chorno-chervona-enjoy-life",
    "sku": "Jp95",
    "name": "Тепла куртка Enjoy Life, біло-чорно-червона",
    "short": "Контрастні смуги • Комір-стійка",
    "price": 3300,
    "oldPrice": null,
    "badge": "🔥 Тепла",
    "cat": "men-jackets",
    "sizes": [
      "XL"
    ],
    "image": "/assets/img/w-5512393-1.webp",
    "image2": "/assets/img/w-5512393-2.webp",
    "url": "/products/kurtka-tepla-bilo-chorno-chervona-enjoy-life/"
  },
  {
    "slug": "kurtka-tepla-synio-chervona-enjoy-life",
    "sku": "Jp94",
    "name": "Тепла куртка Enjoy Life, синьо-червона",
    "short": "Контрастні смуги • Комір-стійка",
    "price": 2400,
    "oldPrice": null,
    "badge": "🔥 Тепла",
    "cat": "men-jackets",
    "sizes": [
      "XL"
    ],
    "image": "/assets/img/w-5512396-1.webp",
    "image2": "/assets/img/w-5512396-2.webp",
    "url": "/products/kurtka-tepla-synio-chervona-enjoy-life/"
  },
  {
    "slug": "bomber-demisezon-decency-concept",
    "sku": "Jp74",
    "name": "Бомбер демісезонний Decency Concept, чорний",
    "short": "Класичний силует бомбера • Блискавка на всю довжину",
    "price": 3700,
    "oldPrice": null,
    "badge": "🖤 Бомбер",
    "cat": "men-jackets",
    "sizes": [
      "M"
    ],
    "image": "/assets/img/w-5512445-1.webp",
    "image2": null,
    "url": "/products/bomber-demisezon-decency-concept/"
  },
  {
    "slug": "palto-ukorochene-korychneve-milko",
    "sku": "Jp69",
    "name": "Укорочене пальто Milko, коричневе",
    "short": "Укорочений крій • Відкладний комір",
    "price": 3500,
    "oldPrice": null,
    "badge": "✨ Пальто",
    "cat": "women",
    "sizes": [
      "M",
      "L"
    ],
    "image": "/assets/img/w-5512539-1.webp",
    "image2": null,
    "url": "/products/palto-ukorochene-korychneve-milko/"
  },
  {
    "slug": "zymova-podovzhena-parka-cholovicha-temno-synia-batal",
    "sku": "2593 син",
    "name": "Зимова подовжена парка чоловіча темно-синя БАТАЛ",
    "short": "Дві бічні кишені на застібках + дві кишені на кнопках • Одна внутрішня",
    "price": 2200,
    "oldPrice": null,
    "badge": "❄️ До −25°C",
    "cat": "men-jackets",
    "sizes": [
      "7XL"
    ],
    "image": "/assets/img/w-5628999-1.webp",
    "image2": "/assets/img/w-5628999-2.webp",
    "url": "/products/zymova-podovzhena-parka-cholovicha-temno-synia-batal/"
  },
  {
    "slug": "chorna-zymova-kurtka-bahato-kyshen",
    "sku": "2466 чор",
    "name": "Чорна зимова куртка багато кишень",
    "short": "Утеплена модель на холодну пору • Практичні кишені",
    "price": 2150,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "L",
      "2XL"
    ],
    "image": "/assets/img/w-4876205-1.webp",
    "image2": "/assets/img/w-4876205-2.webp",
    "url": "/products/chorna-zymova-kurtka-bahato-kyshen/"
  },
  {
    "slug": "cholovicha-stobana-zymova-kurtka-es-synia",
    "sku": "2290 син",
    "name": "Чоловіча стьобана зимова куртка ES синя",
    "short": "Утеплювач - холлофайбер 200 • Знімний капюшон з утяжками",
    "price": 2100,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S"
    ],
    "image": "/assets/img/w-3874048-1.webp",
    "image2": "/assets/img/w-3874048-2.webp",
    "url": "/products/cholovicha-stobana-zymova-kurtka-es-synia/"
  },
  {
    "slug": "cholovicha-stobana-zymova-kurtka-es-chorna",
    "sku": "2290 чор",
    "name": "Чоловіча стьобана зимова куртка ES чорна",
    "short": "Утеплювач - холлофайбер 200 • Знімний капюшон з утяжками",
    "price": 2100,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S"
    ],
    "image": "/assets/img/w-3856461-1.webp",
    "image2": "/assets/img/w-3856461-2.webp",
    "url": "/products/cholovicha-stobana-zymova-kurtka-es-chorna/"
  },
  {
    "slug": "zymova-kurtka-casual-chorna-cholovicha",
    "sku": "2089 чор",
    "name": "Зимова куртка Casual чорна чоловіча",
    "short": "Мужская зимняя куртка чёрная • Размеры: S,M,L,XL,XXL,3XL",
    "price": 2050,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "S",
      "XL",
      "3XL"
    ],
    "image": "/assets/img/w-260383-1.webp",
    "image2": "/assets/img/w-260383-2.webp",
    "url": "/products/zymova-kurtka-casual-chorna-cholovicha/"
  },
  {
    "slug": "zymova-kurtka-casual-temno-synia-cholovicha",
    "sku": "2089 син",
    "name": "Зимова куртка Casual темно-синя чоловіча",
    "short": "Застібається на прогумовану блискавку • Є вітрозахисна планка",
    "price": 2050,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "men-jackets",
    "sizes": [
      "XL"
    ],
    "image": "/assets/img/w-241062-1.webp",
    "image2": "/assets/img/w-241062-2.webp",
    "url": "/products/zymova-kurtka-casual-temno-synia-cholovicha/"
  },
  {
    "slug": "dublianka-cholovicha-chorna-na-khutri-klasychna-poias-na-rezyntsi",
    "sku": "2587",
    "name": "Дублянка чоловіча чорна на хутрі класична пояс на резинці",
    "short": "Дві бічні кишені • Дві внутрішні кишені",
    "price": 2750,
    "oldPrice": null,
    "badge": "🧥 На хутрі",
    "cat": "leather",
    "sizes": [
      "52",
      "56"
    ],
    "image": "/assets/img/w-5602093-1.webp",
    "image2": "/assets/img/w-5602093-2.webp",
    "url": "/products/dublianka-cholovicha-chorna-na-khutri-klasychna-poias-na-rezyntsi/"
  },
  {
    "slug": "dublianka-kosukha-cholovicha-chorna-na-khutri",
    "sku": "2589",
    "name": "Дублянка косуха чоловіча чорна на хутрі",
    "short": "Дві бічні кишені • Дві внутрішні кишені",
    "price": 2250,
    "oldPrice": null,
    "badge": "🧥 На хутрі",
    "cat": "leather",
    "sizes": [
      "50"
    ],
    "image": "/assets/img/w-5602092-1.webp",
    "image2": "/assets/img/w-5602092-2.webp",
    "url": "/products/dublianka-kosukha-cholovicha-chorna-na-khutri/"
  },
  {
    "slug": "cholovicha-kurtka-z-eko-shkiry-chorna-vidkladnyi-komir",
    "sku": "2557",
    "name": "Чоловіча куртка з еко-шкіри чорна відкладний комір",
    "short": "Щільна еко-шкіра • Кишені",
    "price": 1650,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "48",
      "50",
      "56"
    ],
    "image": "/assets/img/w-5442863-1.webp",
    "image2": "/assets/img/w-5442863-2.webp",
    "url": "/products/cholovicha-kurtka-z-eko-shkiry-chorna-vidkladnyi-komir/"
  },
  {
    "slug": "cholovicha-kurtka-z-eko-shkiry-chorna-uteplena",
    "sku": "2560",
    "name": "Чоловіча куртка з еко-шкіри чорна утеплена",
    "short": "Підкладка м'яка приємна тканина • Кишені на застібках",
    "price": 1700,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "50",
      "52",
      "54",
      "56"
    ],
    "image": "/assets/img/w-5442862-1.webp",
    "image2": "/assets/img/w-5442862-2.webp",
    "url": "/products/cholovicha-kurtka-z-eko-shkiry-chorna-uteplena/"
  },
  {
    "slug": "cholovicha-kurtka-z-eko-shkiry-z-zastibkamy-chorna-uteplena",
    "sku": "2558",
    "name": "Чоловіча куртка з еко-шкіри з застібками чорна утеплена",
    "short": "Підкладка м'яка приємна тканина • Кишені на застібках",
    "price": 1700,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "52",
      "54",
      "56"
    ],
    "image": "/assets/img/w-5442860-1.webp",
    "image2": "/assets/img/w-5442860-2.webp",
    "url": "/products/cholovicha-kurtka-z-eko-shkiry-z-zastibkamy-chorna-uteplena/"
  },
  {
    "slug": "cholovicha-kurtka-bomber-z-eko-shkiry-chorna-uteplena",
    "sku": "2556",
    "name": "Чоловіча куртка бомбер з еко-шкіри чорна утеплена",
    "short": "Підкладка м'яка приємна тканина • Кишені на застібках",
    "price": 1700,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "48",
      "50",
      "52",
      "54",
      "56"
    ],
    "image": "/assets/img/w-5442859-1.webp",
    "image2": "/assets/img/w-5442859-2.webp",
    "url": "/products/cholovicha-kurtka-bomber-z-eko-shkiry-chorna-uteplena/"
  },
  {
    "slug": "cholovicha-kurtka-bomber-z-eko-shkiry-chorna-uteplena-kysheni-na-hrudi",
    "sku": "2555",
    "name": "Чоловіча куртка бомбер з еко-шкіри чорна утеплена кишені на грудях",
    "short": "Підкладка м'яка приємна тканина • Кишені на застібках",
    "price": 1700,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "48",
      "50",
      "52"
    ],
    "image": "/assets/img/w-5442853-1.webp",
    "image2": "/assets/img/w-5442853-2.webp",
    "url": "/products/cholovicha-kurtka-bomber-z-eko-shkiry-chorna-uteplena-kysheni-na-hrudi/"
  },
  {
    "slug": "cholovicha-kurtka-chorna-komir-knopka-z-eko-shkiry",
    "sku": "2520",
    "name": "Чоловіча куртка чорна комір кнопка, з еко-шкіри",
    "short": "Підкладка м'яка приємна тканина • Кишені на застібках",
    "price": 1550,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "48",
      "50"
    ],
    "image": "/assets/img/w-5263534-1.webp",
    "image2": "/assets/img/w-5263534-2.webp",
    "url": "/products/cholovicha-kurtka-chorna-komir-knopka-z-eko-shkiry/"
  },
  {
    "slug": "cholovicha-kurtka-z-eko-shkiry-korychneva",
    "sku": "2508",
    "name": "Чоловіча куртка з еко-шкіри коричнева",
    "short": "Підкладка м'яка приємна тканина • Кишені на грудях на застібках",
    "price": 1700,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "48",
      "60"
    ],
    "image": "/assets/img/w-5224538-1.webp",
    "image2": "/assets/img/w-5224538-2.webp",
    "url": "/products/cholovicha-kurtka-z-eko-shkiry-korychneva/"
  },
  {
    "slug": "cholovicha-kurtka-chorna-z-eko-shkiry-slim-fit",
    "sku": "2506",
    "name": "Чоловіча куртка чорна з еко-шкіри Slim Fit",
    "short": "Підкладка м'яка приємна тканина • Кишені на грудях на застібках",
    "price": 1800,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "50",
      "54",
      "56"
    ],
    "image": "/assets/img/w-5224534-1.webp",
    "image2": "/assets/img/w-5224534-2.webp",
    "url": "/products/cholovicha-kurtka-chorna-z-eko-shkiry-slim-fit/"
  },
  {
    "slug": "chorna-cholovicha-kurtka-z-eko-shkiry-kysheni-na-hrudiakh",
    "sku": "2504",
    "name": "Чорна чоловіча куртка з еко-шкіри кишені на грудях",
    "short": "Підкладка м'яка приємна тканина • Кишені на грудях на застібках",
    "price": 1450,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "54",
      "56",
      "58",
      "60"
    ],
    "image": "/assets/img/w-5224532-1.webp",
    "image2": "/assets/img/w-5224532-2.webp",
    "url": "/products/chorna-cholovicha-kurtka-z-eko-shkiry-kysheni-na-hrudiakh/"
  },
  {
    "slug": "cholovicha-shkiriana-kurtka-chorna-prime-matova",
    "sku": "2411-1 чор",
    "name": "Чоловіча шкіряна куртка чорна \"Prime\" матова",
    "short": "Застібається на блискавку • Прямий пояс",
    "price": 1750,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "S"
    ],
    "image": "/assets/img/w-5214101-1.webp",
    "image2": "/assets/img/w-5214101-2.webp",
    "url": "/products/cholovicha-shkiriana-kurtka-chorna-prime-matova/"
  },
  {
    "slug": "kosukha-korychneva-cholovicha-miaka-eko-shkira",
    "sku": "2500 кор",
    "name": "Косуха коричнева чоловіча м'яка еко-шкіра",
    "short": "Щільна еко-шкіра • Кишені",
    "price": 1800,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "S",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5212463-1.webp",
    "image2": "/assets/img/w-5212463-2.webp",
    "url": "/products/kosukha-korychneva-cholovicha-miaka-eko-shkira/"
  },
  {
    "slug": "kosukha-hrafit-cholovicha-miaka-eko-shkira",
    "sku": "2500 сір",
    "name": "Косуха графіт чоловіча м'яка еко-шкіра",
    "short": "Щільна еко-шкіра • Кишені",
    "price": 1800,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "2XL"
    ],
    "image": "/assets/img/w-5212461-1.webp",
    "image2": "/assets/img/w-5212461-2.webp",
    "url": "/products/kosukha-hrafit-cholovicha-miaka-eko-shkira/"
  },
  {
    "slug": "cholovicha-kurtka-chorna-batal-shtuchna-shkira",
    "sku": "2234",
    "name": "Чоловіча куртка чорна БАТАЛ штучна шкіра",
    "short": "Підкладка тканинна • Дві бічні кишені ( прошиті рядком - зрізати при використанні )",
    "price": 1800,
    "oldPrice": null,
    "badge": "📏 Великі розміри",
    "cat": "leather",
    "sizes": [
      "6XL",
      "7XL"
    ],
    "image": "/assets/img/w-3056182-1.webp",
    "image2": "/assets/img/w-3056182-2.webp",
    "url": "/products/cholovicha-kurtka-chorna-batal-shtuchna-shkira/"
  },
  {
    "slug": "cholovicha-kurtka-chorna-batal-shtuchna-shkira-poias-na-rezyntsi",
    "sku": "2233",
    "name": "Чоловіча куртка чорна БАТАЛ штучна шкіра , пояс на резинці",
    "short": "Підкладка тканинна • Дві бічні кишені ( прошиті рядком - зрізати при використанні )",
    "price": 1800,
    "oldPrice": null,
    "badge": "📏 Великі розміри",
    "cat": "leather",
    "sizes": [
      "6XL",
      "7XL"
    ],
    "image": "/assets/img/w-3056181-1.webp",
    "image2": "/assets/img/w-3056181-2.webp",
    "url": "/products/cholovicha-kurtka-chorna-batal-shtuchna-shkira-poias-na-rezyntsi/"
  },
  {
    "slug": "cholovicha-zymova-shkiriana-kurtka-na-khutri-kysheni-na-hrudiakh",
    "sku": "2297",
    "name": "Чоловіча зимова шкіряна куртка на хутрі кишені на грудях",
    "short": "Всередині хутро • Дві додаткові кишені на грудях",
    "price": 2400,
    "oldPrice": null,
    "badge": "🧥 На хутрі",
    "cat": "leather",
    "sizes": [
      "S"
    ],
    "image": "/assets/img/w-3970709-1.webp",
    "image2": "/assets/img/w-3970709-2.webp",
    "url": "/products/cholovicha-zymova-shkiriana-kurtka-na-khutri-kysheni-na-hrudiakh/"
  },
  {
    "slug": "cholovicha-shkiriana-kurtka-chorna",
    "sku": "2341 чор",
    "name": "Чоловіча шкіряна куртка чорна",
    "short": "Щільна еко-шкіра • Кишені",
    "price": 1550,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "S"
    ],
    "image": "/assets/img/w-4290401-1.webp",
    "image2": "/assets/img/w-4290401-2.webp",
    "url": "/products/cholovicha-shkiriana-kurtka-chorna/"
  },
  {
    "slug": "cholovicha-shkiriana-kurtka-bomber-chorna",
    "sku": "2287 чор",
    "name": "Чоловіча шкіряна куртка бомбер чорна",
    "short": "Застібається на блискавку • Кишені на блискавках",
    "price": 1350,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "S",
      "M",
      "XL",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-3855603-1.webp",
    "image2": "/assets/img/w-3855603-2.webp",
    "url": "/products/cholovicha-shkiriana-kurtka-bomber-chorna/"
  },
  {
    "slug": "shkiriana-kurtka-demisezon-bez-kapiushona-na-zastibtsi",
    "sku": "2308",
    "name": "Шкіряна куртка демісезон без капюшона на застібці",
    "short": "Застібається на блискавку • Кишені на блискавках",
    "price": 1580,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "L",
      "3XL"
    ],
    "image": "/assets/img/w-4089425-1.webp",
    "image2": "/assets/img/w-4089425-2.webp",
    "url": "/products/shkiriana-kurtka-demisezon-bez-kapiushona-na-zastibtsi/"
  },
  {
    "slug": "cholovicha-shkiriana-kurtka-uteplena-bez-kapiushona",
    "sku": "2289",
    "name": "Чоловіча шкіряна куртка утеплена без капюшона",
    "short": "Застібається на блискавку • Кишені на блискавках",
    "price": 1850,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-3849688-1.webp",
    "image2": "/assets/img/w-3849688-2.webp",
    "url": "/products/cholovicha-shkiriana-kurtka-uteplena-bez-kapiushona/"
  },
  {
    "slug": "chorna-cholovicha-shkiriana-kurtka-lehka",
    "sku": "2271 чор",
    "name": "Чорна чоловіча шкіряна куртка легка",
    "short": "Застібається на металеву блискавку • Кишені на блискавках",
    "price": 1550,
    "oldPrice": null,
    "badge": "🖤 Еко-шкіра",
    "cat": "leather",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-3754466-1.webp",
    "image2": "/assets/img/w-3754466-2.webp",
    "url": "/products/chorna-cholovicha-shkiriana-kurtka-lehka/"
  },
  {
    "slug": "cholovichyi-uteplenyi-sportyvnyi-kostium-batal-fm-temno-synii",
    "sku": "2600 син",
    "name": "Чоловічий утеплений спортивний костюм БАТАЛ FM темно-синій",
    "short": "Тканина тягнеться • Пояс - шнурок та резинка",
    "price": 2950,
    "oldPrice": null,
    "badge": "📏 Великі розміри",
    "cat": "knit",
    "sizes": [
      "3XL",
      "4XL",
      "5XL"
    ],
    "image": "/assets/img/w-5644925-1.webp",
    "image2": "/assets/img/w-5644925-2.webp",
    "url": "/products/cholovichyi-uteplenyi-sportyvnyi-kostium-batal-fm-temno-synii/"
  },
  {
    "slug": "cholovichyi-sportyvnyi-uteplenyi-kostium-cycle-siryi-na-flisi",
    "sku": "2569 сір",
    "name": "Чоловічий спортивний утеплений костюм \"Cycle\" сірий на флісі",
    "short": "Манжети та пояс на резинці • Кишені на застібках, підкладка - фліс",
    "price": 1680,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5515454-1.webp",
    "image2": "/assets/img/w-5515454-2.webp",
    "url": "/products/cholovichyi-sportyvnyi-uteplenyi-kostium-cycle-siryi-na-flisi/"
  },
  {
    "slug": "cholovichyi-sportyvnyi-uteplenyi-kostium-cycle-chornyi-na-flisi",
    "sku": "2569 чор",
    "name": "Чоловічий спортивний утеплений костюм \"Cycle\" чорний на флісі",
    "short": "Манжети та пояс на резинці • Кишені на застібках, підкладка - фліс",
    "price": 1680,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "M",
      "3XL"
    ],
    "image": "/assets/img/w-5515453-1.webp",
    "image2": "/assets/img/w-5515453-2.webp",
    "url": "/products/cholovichyi-sportyvnyi-uteplenyi-kostium-cycle-chornyi-na-flisi/"
  },
  {
    "slug": "cholovichyi-sportyvnyi-uteplenyi-kostium-hood-siryi-na-flisi",
    "sku": "2570 сір",
    "name": "Чоловічий спортивний утеплений костюм \"Hood\" сірий на флісі",
    "short": "4 кишені у штанах + кишеня у кофті • Штани на манжетах",
    "price": 1750,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5515450-1.webp",
    "image2": "/assets/img/w-5515450-2.webp",
    "url": "/products/cholovichyi-sportyvnyi-uteplenyi-kostium-hood-siryi-na-flisi/"
  },
  {
    "slug": "cholovichyi-sportyvnyi-kostium-synii-uteplenyi-velyki-rozmiry-casual",
    "sku": "2440 син",
    "name": "Чоловічий спортивний костюм синій утеплений великі розміри \"Casual\"",
    "short": "Штани прямі • Тканина тягнеться",
    "price": 1750,
    "oldPrice": null,
    "badge": "📏 Великі розміри",
    "cat": "knit",
    "sizes": [
      "5XL",
      "6XL"
    ],
    "image": "/assets/img/w-4844074-1.webp",
    "image2": "/assets/img/w-4844074-2.webp",
    "url": "/products/cholovichyi-sportyvnyi-kostium-synii-uteplenyi-velyki-rozmiry-casual/"
  },
  {
    "slug": "uteplenyi-chornyi-kostium-high-road",
    "sku": "2438 чор",
    "name": "Утеплений чорний костюм \"High Road\"",
    "short": "Штани на манжетах • Кишеня кенгуру на кофті",
    "price": 2300,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "M",
      "L"
    ],
    "image": "/assets/img/w-4716062-1.webp",
    "image2": "/assets/img/w-4716062-2.webp",
    "url": "/products/uteplenyi-chornyi-kostium-high-road/"
  },
  {
    "slug": "cholovichyi-sportyvnyi-kostium-chornyi-uteplenyi-velyki-rozmiry-casual",
    "sku": "2440 чор",
    "name": "Чоловічий спортивний костюм чорний утеплений великі розміри \"Casual\"",
    "short": "Штани прямі • Тканина тягнеться",
    "price": 1750,
    "oldPrice": null,
    "badge": "📏 Великі розміри",
    "cat": "knit",
    "sizes": [
      "7XL",
      "8XL"
    ],
    "image": "/assets/img/w-4450972-1.webp",
    "image2": "/assets/img/w-4450972-2.webp",
    "url": "/products/cholovichyi-sportyvnyi-kostium-chornyi-uteplenyi-velyki-rozmiry-casual/"
  },
  {
    "slug": "cholovichyi-uteplenyi-kostium-softshell-chornyi-kurtka-shtany",
    "sku": "2310 чор",
    "name": "Чоловічий утеплений костюм Softshell чорний куртка + штани",
    "short": "З внутрішньої сторони флісова поверхня • 3 кишені штани + 4 кишені куртка",
    "price": 2300,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "2XL"
    ],
    "image": "/assets/img/w-4098044-1.webp",
    "image2": "/assets/img/w-4098044-2.webp",
    "url": "/products/cholovichyi-uteplenyi-kostium-softshell-chornyi-kurtka-shtany/"
  },
  {
    "slug": "termo-bilyzna-cholovicha-chorna-na-mikroflisi-batal",
    "sku": "2462 батал",
    "name": "Термо білизна чоловіча чорна на мікрофлісі БАТАЛ",
    "short": "Штани на манжетах • Добре тягнеться",
    "price": 1195,
    "oldPrice": null,
    "badge": "📏 Великі розміри",
    "cat": "knit",
    "sizes": [
      "3XL",
      "4XL",
      "5XL",
      "6XL"
    ],
    "image": "/assets/img/w-5561912-1.webp",
    "image2": "/assets/img/w-5561912-2.webp",
    "url": "/products/termo-bilyzna-cholovicha-chorna-na-mikroflisi-batal/"
  },
  {
    "slug": "termo-bilyzna-cholovicha-chorna-na-mikroflisi",
    "sku": "2462",
    "name": "Термо білизна чоловіча чорна на мікрофлісі (арт. 2462)",
    "short": "Штани на манжетах • Добре тягнеться",
    "price": 1170,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "M",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-4857037-1.webp",
    "image2": "/assets/img/w-4857037-2.webp",
    "url": "/products/termo-bilyzna-cholovicha-chorna-na-mikroflisi/"
  },
  {
    "slug": "termo-bilyzna-cholovicha-chorna-na-mikroflisi-2109",
    "sku": "2109",
    "name": "Термо білизна чоловіча чорна на мікрофлісі (арт. 2109)",
    "short": "Штани на манжетах • Добре тягнеться",
    "price": 1000,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "XL",
      "2XL",
      "4XL"
    ],
    "image": "/assets/img/w-291684-1.webp",
    "image2": "/assets/img/w-291684-2.webp",
    "url": "/products/termo-bilyzna-cholovicha-chorna-na-mikroflisi-2109/"
  },
  {
    "slug": "cholovichi-shtany-softshell-khaki-na-flisi",
    "sku": "2299 хак",
    "name": "Чоловічі штани Softshell хакі на флісі",
    "short": "З внутрішньої сторони флісова поверхня • Пояс резинка + шнурок",
    "price": 1250,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "M"
    ],
    "image": "/assets/img/w-4015763-1.webp",
    "image2": "/assets/img/w-4015763-2.webp",
    "url": "/products/cholovichi-shtany-softshell-khaki-na-flisi/"
  },
  {
    "slug": "cholovichi-shtany-softshell-chorni-na-flisi",
    "sku": "2299 чор",
    "name": "Чоловічі штани Softshell чорні на флісі",
    "short": "З внутрішньої сторони флісова поверхня • Пояс резинка + шнурок",
    "price": 1250,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-4015761-1.webp",
    "image2": "/assets/img/w-4015761-2.webp",
    "url": "/products/cholovichi-shtany-softshell-chorni-na-flisi/"
  },
  {
    "slug": "svitshot-cholovichyi-temno-synii-casual-na-flisi",
    "sku": "2572 тсин",
    "name": "Світшот чоловічий темно-синій Casual на флісі",
    "short": "Тепла флісова сторона • Капюшон",
    "price": 1280,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-5529337-1.webp",
    "image2": "/assets/img/w-5529337-2.webp",
    "url": "/products/svitshot-cholovichyi-temno-synii-casual-na-flisi/"
  },
  {
    "slug": "svitshot-cholovichyi-chervonyi-casual-na-flisi",
    "sku": "2572 чер",
    "name": "Світшот чоловічий червоний Casual на флісі",
    "short": "Манжети та пояс на резинці • Тепла флісова сторона",
    "price": 1280,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "2XL"
    ],
    "image": "/assets/img/w-5529335-1.webp",
    "image2": "/assets/img/w-5529335-2.webp",
    "url": "/products/svitshot-cholovichyi-chervonyi-casual-na-flisi/"
  },
  {
    "slug": "svitshot-cholovichyi-blakytnyi-casual-na-flisi",
    "sku": "2572 блак",
    "name": "Світшот чоловічий блакитний Casual на флісі",
    "short": "Манжети та пояс на резинці • Тепла флісова сторона",
    "price": 1280,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-5529334-1.webp",
    "image2": "/assets/img/w-5529334-2.webp",
    "url": "/products/svitshot-cholovichyi-blakytnyi-casual-na-flisi/"
  },
  {
    "slug": "svitshot-cholovichyi-synii-casual-na-flisi",
    "sku": "2572 син",
    "name": "Світшот чоловічий синій Casual на флісі",
    "short": "Манжети та пояс на резинці • Тепла флісова сторона",
    "price": 1280,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "M"
    ],
    "image": "/assets/img/w-5523293-1.webp",
    "image2": "/assets/img/w-5523293-2.webp",
    "url": "/products/svitshot-cholovichyi-synii-casual-na-flisi/"
  },
  {
    "slug": "kofta-cholovicha-flisova-oversize-sira-z-kysheneiu-na-rukavi",
    "sku": "2517 сір",
    "name": "Кофта чоловіча флісова Oversize сіра з кишенею на рукаві",
    "short": "Кишеня на рукаві, пояс та манжети на резинці • Тепло й комфорт",
    "price": 1500,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5516529-1.webp",
    "image2": "/assets/img/w-5516529-2.webp",
    "url": "/products/kofta-cholovicha-flisova-oversize-sira-z-kysheneiu-na-rukavi/"
  },
  {
    "slug": "antratsyt-cholovicha-kofta-tb-na-flisi-oversize",
    "sku": "2576 тсір",
    "name": "Антрацит чоловіча кофта TB на флісі Oversize",
    "short": "Манжети та пояс на резинці • Подвійна тканина у капюшоні",
    "price": 1550,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "S",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5516111-1.webp",
    "image2": "/assets/img/w-5516111-2.webp",
    "url": "/products/antratsyt-cholovicha-kofta-tb-na-flisi-oversize/"
  },
  {
    "slug": "sira-cholovicha-kofta-tb-na-flisi",
    "sku": "2576 сір",
    "name": "Сіра чоловіча кофта TB на флісі",
    "short": "Манжети та пояс на резинці • Подвійна тканина у капюшоні",
    "price": 1550,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5516107-1.webp",
    "image2": "/assets/img/w-5516107-2.webp",
    "url": "/products/sira-cholovicha-kofta-tb-na-flisi/"
  },
  {
    "slug": "sira-cholovicha-kofta-bc-na-flisi",
    "sku": "2574 сір",
    "name": "Сіра чоловіча кофта BC на флісі",
    "short": "Манжети та пояс на резинці • Кишені на застібках",
    "price": 1260,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5516105-1.webp",
    "image2": "/assets/img/w-5516105-2.webp",
    "url": "/products/sira-cholovicha-kofta-bc-na-flisi/"
  },
  {
    "slug": "temno-sira-cholovicha-kofta-bc-na-flisi",
    "sku": "2574 тс",
    "name": "Темно-сіра чоловіча кофта BC на флісі",
    "short": "Манжети та пояс на резинці • Кишені на застібках",
    "price": 1260,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5516104-1.webp",
    "image2": "/assets/img/w-5516104-2.webp",
    "url": "/products/temno-sira-cholovicha-kofta-bc-na-flisi/"
  },
  {
    "slug": "kofta-cholovicha-flisova-chorna-z-pisochnym",
    "sku": "2548 кой",
    "name": "Кофта чоловіча флісова чорна з пісочним",
    "short": "Манжети та пояс на тонкій резинці • Якісна приємна тканина",
    "price": 1330,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "L",
      "XL",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5516103-1.webp",
    "image2": "/assets/img/w-5516103-2.webp",
    "url": "/products/kofta-cholovicha-flisova-chorna-z-pisochnym/"
  },
  {
    "slug": "svitshot-cholovichyi-chornyi-casual-na-flisi",
    "sku": "2572 чор",
    "name": "Світшот чоловічий чорний Casual на флісі",
    "short": "Тепла флісова сторона • Капюшон",
    "price": 1280,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "M",
      "2XL"
    ],
    "image": "/assets/img/w-5515461-1.webp",
    "image2": "/assets/img/w-5515461-2.webp",
    "url": "/products/svitshot-cholovichyi-chornyi-casual-na-flisi/"
  },
  {
    "slug": "svitshot-cholovichyi-siryi-na-flisi-prime",
    "sku": "2575 сір",
    "name": "Світшот чоловічий сірий на флісі Prime",
    "short": "Манжети та пояс на резинці • Декор стрічка на грудях",
    "price": 1350,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "XL"
    ],
    "image": "/assets/img/w-5503498-1.webp",
    "image2": "/assets/img/w-5503498-2.webp",
    "url": "/products/svitshot-cholovichyi-siryi-na-flisi-prime/"
  },
  {
    "slug": "svitshot-cholovichyi-chornyi-na-flisi-prime",
    "sku": "2575 чор",
    "name": "Світшот чоловічий чорний на флісі Prime",
    "short": "Манжети та пояс на резинці • Декор стрічка на грудях",
    "price": 1350,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "M",
      "L",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5503497-1.webp",
    "image2": "/assets/img/w-5503497-2.webp",
    "url": "/products/svitshot-cholovichyi-chornyi-na-flisi-prime/"
  },
  {
    "slug": "kofta-cholovicha-flisova-temno-synia-fm",
    "sku": "2549 син",
    "name": "Кофта чоловіча флісова темно-синя FM",
    "short": "Манжети та пояс на тонкій резинці • Якісна приємна тканина",
    "price": 1400,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5442846-1.webp",
    "image2": "/assets/img/w-5442846-2.webp",
    "url": "/products/kofta-cholovicha-flisova-temno-synia-fm/"
  },
  {
    "slug": "kofta-cholovicha-flisova-chorna-z-bordovym",
    "sku": "2548 бор",
    "name": "Кофта чоловіча флісова чорна з бордовим",
    "short": "Манжети та пояс на тонкій резинці • Якісна приємна тканина",
    "price": 1330,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "L",
      "XL",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5424120-1.webp",
    "image2": "/assets/img/w-5424120-2.webp",
    "url": "/products/kofta-cholovicha-flisova-chorna-z-bordovym/"
  },
  {
    "slug": "kofta-cholovicha-flisova-temno-synia-z-synim",
    "sku": "2548 син",
    "name": "Кофта чоловіча флісова темно-синя з синім",
    "short": "Манжети та пояс на тонкій резинці • Якісна приємна тканина",
    "price": 1330,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5424117-1.webp",
    "image2": "/assets/img/w-5424117-2.webp",
    "url": "/products/kofta-cholovicha-flisova-temno-synia-z-synim/"
  },
  {
    "slug": "kofta-cholovicha-flisova-z-kysheneiu-na-hrudiakh-khaki",
    "sku": "2547 хак",
    "name": "Кофта чоловіча флісова з кишенею на грудях хакі",
    "short": "Манжети та пояс на тонкій резинці • Якісна приємна тканина",
    "price": 1330,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "XL",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5424115-1.webp",
    "image2": "/assets/img/w-5424115-2.webp",
    "url": "/products/kofta-cholovicha-flisova-z-kysheneiu-na-hrudiakh-khaki/"
  },
  {
    "slug": "chornyi-uteplenyi-cholovichyi-khudi-na-flisi",
    "sku": "2467",
    "name": "Чорний утеплений чоловічий худі на флісі",
    "short": "Тринитка на флісі, кишеня кенгуру • Тепла флісова сторона",
    "price": 1150,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-4876265-1.webp",
    "image2": "/assets/img/w-4876265-2.webp",
    "url": "/products/chornyi-uteplenyi-cholovichyi-khudi-na-flisi/"
  },
  {
    "slug": "cholovicha-bila-kofta-na-flisi-legend",
    "sku": "2464 біл",
    "name": "Чоловіча біла кофта на флісі \"Legend\"",
    "short": "Манжети та пояс якісні резинки • Тепло й комфорт",
    "price": 1350,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-4857030-1.webp",
    "image2": "/assets/img/w-4857030-2.webp",
    "url": "/products/cholovicha-bila-kofta-na-flisi-legend/"
  },
  {
    "slug": "cholovichyi-khudi-na-flisi-lost-minds-bilyi",
    "sku": "2453 біл",
    "name": "Чоловічий худі на флісі \"Lost Minds\" білий",
    "short": "Манжети та пояс якісні резинки • Тепла флісова сторона",
    "price": 1400,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "M",
      "L",
      "2XL"
    ],
    "image": "/assets/img/w-4811784-1.webp",
    "image2": "/assets/img/w-4811784-2.webp",
    "url": "/products/cholovichyi-khudi-na-flisi-lost-minds-bilyi/"
  },
  {
    "slug": "cholovichyi-khudi-na-flisi-lost-minds-chornyi",
    "sku": "2453 чор",
    "name": "Чоловічий худі на флісі \"Lost Minds\" чорний",
    "short": "Манжети та пояс якісні резинки • Тепла флісова сторона",
    "price": 1400,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "M",
      "XL"
    ],
    "image": "/assets/img/w-4811783-1.webp",
    "image2": "/assets/img/w-4811783-2.webp",
    "url": "/products/cholovichyi-khudi-na-flisi-lost-minds-chornyi/"
  },
  {
    "slug": "uteplena-cholovicha-chorna-tolstovka-khudi",
    "sku": "2110",
    "name": "Утеплена чоловіча чорна толстовка худі",
    "short": "Тринитка на флісі, кишеня кенгуру • Тепла флісова сторона",
    "price": 1250,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "XL"
    ],
    "image": "/assets/img/w-293910-1.webp",
    "image2": "/assets/img/w-293910-2.webp",
    "url": "/products/uteplena-cholovicha-chorna-tolstovka-khudi/"
  },
  {
    "slug": "cholovichyi-holf-viazka-synii",
    "sku": "2598 син",
    "name": "Чоловічий гольф вязка синій",
    "short": "Манжети та пояс на резинці • Комір хомут",
    "price": 1250,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5646278-1.webp",
    "image2": "/assets/img/w-5646278-2.webp",
    "url": "/products/cholovichyi-holf-viazka-synii/"
  },
  {
    "slug": "cholovichyi-holf-viazka-blakytnyi",
    "sku": "2598 блак",
    "name": "Чоловічий гольф вязка блакитний",
    "short": "Манжети та пояс на резинці • Комір хомут",
    "price": 1250,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5629020-1.webp",
    "image2": "/assets/img/w-5629020-2.webp",
    "url": "/products/cholovichyi-holf-viazka-blakytnyi/"
  },
  {
    "slug": "cholovichyi-holf-viazka-molochnyi",
    "sku": "2598 мол",
    "name": "Чоловічий гольф вязка молочний",
    "short": "Манжети та пояс на резинці • Комір хомут",
    "price": 1250,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5629018-1.webp",
    "image2": "/assets/img/w-5629018-2.webp",
    "url": "/products/cholovichyi-holf-viazka-molochnyi/"
  },
  {
    "slug": "cholovichyi-holf-viazka-bezhevyi",
    "sku": "2598 беж",
    "name": "Чоловічий гольф вязка бежевий",
    "short": "Манжети та пояс на резинці • Комір хомут",
    "price": 1250,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5629017-1.webp",
    "image2": "/assets/img/w-5629017-2.webp",
    "url": "/products/cholovichyi-holf-viazka-bezhevyi/"
  },
  {
    "slug": "cholovichyi-holf-viazka-chornyi",
    "sku": "2598 чор",
    "name": "Чоловічий гольф вязка чорний",
    "short": "Манжети та пояс на резинці • Комір хомут",
    "price": 1250,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5629014-1.webp",
    "image2": "/assets/img/w-5629014-2.webp",
    "url": "/products/cholovichyi-holf-viazka-chornyi/"
  },
  {
    "slug": "cholovichyi-holf-vovna-siryi",
    "sku": "2584 сір",
    "name": "Чоловічий гольф вовна сірий",
    "short": "Манжети та пояс на резинці • Комір хомут",
    "price": 1200,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-5629021-1.webp",
    "image2": "/assets/img/w-5629021-2.webp",
    "url": "/products/cholovichyi-holf-vovna-siryi/"
  },
  {
    "slug": "cholovichyi-holf-vovna-mokko",
    "sku": "2584 мок",
    "name": "Чоловічий гольф вовна мокко",
    "short": "Манжети та пояс на резинці • Комір хомут",
    "price": 1200,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-5629022-1.webp",
    "image2": "/assets/img/w-5629022-2.webp",
    "url": "/products/cholovichyi-holf-vovna-mokko/"
  },
  {
    "slug": "cholovichyi-holf-vovna-synii",
    "sku": "2584 син",
    "name": "Чоловічий гольф вовна синій",
    "short": "Манжети та пояс на резинці • Комір хомут",
    "price": 1200,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-5561179-1.webp",
    "image2": "/assets/img/w-5561179-2.webp",
    "url": "/products/cholovichyi-holf-vovna-synii/"
  },
  {
    "slug": "cholovichyi-holf-vovna-chornyi",
    "sku": "2584 чор",
    "name": "Чоловічий гольф вовна чорний",
    "short": "Манжети та пояс на резинці • Комір хомут",
    "price": 1200,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "M",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-5561178-1.webp",
    "image2": "/assets/img/w-5561178-2.webp",
    "url": "/products/cholovichyi-holf-vovna-chornyi/"
  },
  {
    "slug": "cholovichyi-holf-vovna-temno-synii",
    "sku": "2584 тсин",
    "name": "Чоловічий гольф вовна темно-синій",
    "short": "Манжети та пояс на резинці • Комір хомут",
    "price": 1200,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-5561177-1.webp",
    "image2": "/assets/img/w-5561177-2.webp",
    "url": "/products/cholovichyi-holf-vovna-temno-synii/"
  },
  {
    "slug": "cholovichyi-holf-vovna-hrafit",
    "sku": "2584 грф",
    "name": "Чоловічий гольф вовна графіт",
    "short": "Манжети та пояс на резинці • Комір хомут",
    "price": 1200,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "M",
      "2XL"
    ],
    "image": "/assets/img/w-5561176-1.webp",
    "image2": "/assets/img/w-5561176-2.webp",
    "url": "/products/cholovichyi-holf-vovna-hrafit/"
  },
  {
    "slug": "cholovichyi-svetr-holf-komir-pid-horlo-svitlo-korychnevyi",
    "sku": "2583 кор",
    "name": "Чоловічий светр гольф комір під горло світло-коричневий",
    "short": "Манжети та пояс на резинці • Комір під горло",
    "price": 1200,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "M"
    ],
    "image": "/assets/img/w-5561175-1.webp",
    "image2": "/assets/img/w-5561175-2.webp",
    "url": "/products/cholovichyi-svetr-holf-komir-pid-horlo-svitlo-korychnevyi/"
  },
  {
    "slug": "bilyi-cholovichyi-svetr-slim-fit",
    "sku": "2475 біл",
    "name": "Білий чоловічий светр Slim fit",
    "short": "50% акрил • Тепло й комфорт",
    "price": 1300,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-4983052-1.webp",
    "image2": "/assets/img/w-4983052-2.webp",
    "url": "/products/bilyi-cholovichyi-svetr-slim-fit/"
  },
  {
    "slug": "siryi-cholovichyi-svetr-slim-fit",
    "sku": "2475 сір",
    "name": "Сірий чоловічий светр Slim fit",
    "short": "50% акрил • Тепло й комфорт",
    "price": 1300,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "2XL"
    ],
    "image": "/assets/img/w-4983046-1.webp",
    "image2": "/assets/img/w-4983046-2.webp",
    "url": "/products/siryi-cholovichyi-svetr-slim-fit/"
  },
  {
    "slug": "chornyi-cholovichyi-svetr-slim-fit",
    "sku": "2475 чор",
    "name": "Чорний чоловічий светр Slim fit",
    "short": "50% акрил • Тепло й комфорт",
    "price": 1300,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "2XL"
    ],
    "image": "/assets/img/w-4982825-1.webp",
    "image2": "/assets/img/w-4982825-2.webp",
    "url": "/products/chornyi-cholovichyi-svetr-slim-fit/"
  },
  {
    "slug": "cholovichyi-chornyi-svetr",
    "sku": "2443",
    "name": "Чоловічий чорний светр",
    "short": "Тепло й комфорт • Якісне пошиття",
    "price": 1300,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "knit",
    "sizes": [
      "3XL"
    ],
    "image": "/assets/img/w-4780142-1.webp",
    "image2": "/assets/img/w-4780142-2.webp",
    "url": "/products/cholovichyi-chornyi-svetr/"
  },
  {
    "slug": "blakytnyi-cholovichyi-svetr-fine-mesh",
    "sku": "2283 блак",
    "name": "Блакитний чоловічий светр \"fine mesh\"",
    "short": "30% акрил • Тепло й комфорт",
    "price": 1250,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "M"
    ],
    "image": "/assets/img/w-3839250-1.webp",
    "image2": "/assets/img/w-3839250-2.webp",
    "url": "/products/blakytnyi-cholovichyi-svetr-fine-mesh/"
  },
  {
    "slug": "cholovichyi-uteplenyi-zhylet-zelenyi-batal",
    "sku": "2431 зел",
    "name": "Чоловічий утеплений жилет зелений БАТАЛ",
    "short": "Кишені на застібках • Капюшон - знімний",
    "price": 1450,
    "oldPrice": null,
    "badge": "📏 Великі розміри",
    "cat": "vests",
    "sizes": [
      "64",
      "66",
      "68",
      "70",
      "72"
    ],
    "image": "/assets/img/w-5585264-1.webp",
    "image2": "/assets/img/w-5585264-2.webp",
    "url": "/products/cholovichyi-uteplenyi-zhylet-zelenyi-batal/"
  },
  {
    "slug": "cholovichyi-uteplenyi-zhylet-siryi-batal",
    "sku": "2431 сір",
    "name": "Чоловічий утеплений жилет сірий БАТАЛ",
    "short": "Кишені на застібках • Капюшон - знімний",
    "price": 1450,
    "oldPrice": null,
    "badge": "📏 Великі розміри",
    "cat": "vests",
    "sizes": [
      "64",
      "66",
      "68",
      "70",
      "72"
    ],
    "image": "/assets/img/w-5585263-1.webp",
    "image2": "/assets/img/w-5585263-2.webp",
    "url": "/products/cholovichyi-uteplenyi-zhylet-siryi-batal/"
  },
  {
    "slug": "cholovichyi-uteplenyi-zhylet-chornyi-kyshenia-na-hrudiakh-batal",
    "sku": "2559 чор",
    "name": "Чоловічий утеплений жилет чорний кишеня на грудях БАТАЛ",
    "short": "Бічні кишені на застібках + кишеня на грудях • Дві внутрішніх кишені",
    "price": 1400,
    "oldPrice": null,
    "badge": "📏 Великі розміри",
    "cat": "vests",
    "sizes": [
      "8XL",
      "9XL",
      "10XL",
      "11XL"
    ],
    "image": "/assets/img/w-5442866-1.webp",
    "image2": "/assets/img/w-5442866-2.webp",
    "url": "/products/cholovichyi-uteplenyi-zhylet-chornyi-kyshenia-na-hrudiakh-batal/"
  },
  {
    "slug": "synia-zhyletka-znimnyi-kapiushon",
    "sku": "2524 син",
    "name": "Синя жилетка знімний капюшон",
    "short": "Дві бічні кишені на застібках + дві внутрішні • Капюшон - знімний",
    "price": 1250,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "XL",
      "2XL",
      "3XL",
      "4XL"
    ],
    "image": "/assets/img/w-5268725-1.webp",
    "image2": "/assets/img/w-5268725-2.webp",
    "url": "/products/synia-zhyletka-znimnyi-kapiushon/"
  },
  {
    "slug": "sira-zhyletka-znimnyi-kapiushon",
    "sku": "2524 сір",
    "name": "Сіра жилетка знімний капюшон",
    "short": "Дві бічні кишені на застібках + дві внутрішні • Капюшон - знімний",
    "price": 1250,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "L",
      "XL",
      "2XL",
      "3XL",
      "4XL"
    ],
    "image": "/assets/img/w-5268723-1.webp",
    "image2": "/assets/img/w-5268723-2.webp",
    "url": "/products/sira-zhyletka-znimnyi-kapiushon/"
  },
  {
    "slug": "synia-cholovicha-uteplena-zhyletka-wp-znimnyi-kapiushon",
    "sku": "2486 син",
    "name": "Синя чоловіча утеплена жилетка \"WP\" , знімний капюшон",
    "short": "Кишені на застібках • Капюшон - знімний",
    "price": 1150,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "3XL"
    ],
    "image": "/assets/img/w-5177382-1.webp",
    "image2": "/assets/img/w-5177382-2.webp",
    "url": "/products/synia-cholovicha-uteplena-zhyletka-wp-znimnyi-kapiushon/"
  },
  {
    "slug": "chorna-cholovicha-uteplena-zhyletka-wp-znimnyi-kapiushon",
    "sku": "2486 чор",
    "name": "Чорна чоловіча утеплена жилетка \"WP\" , знімний капюшон",
    "short": "Кишені на застібках • Капюшон - знімний",
    "price": 1150,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5177381-1.webp",
    "image2": "/assets/img/w-5177381-2.webp",
    "url": "/products/chorna-cholovicha-uteplena-zhyletka-wp-znimnyi-kapiushon/"
  },
  {
    "slug": "cholovicha-zelena-zhyletka-r-q",
    "sku": "2474 зел",
    "name": "Чоловіча зелена жилетка R&Q",
    "short": "Кишені на застібках, дві внутрішні кишені • Якісні зручні манжети",
    "price": 1080,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "M",
      "L",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5011575-1.webp",
    "image2": "/assets/img/w-5011575-2.webp",
    "url": "/products/cholovicha-zelena-zhyletka-r-q/"
  },
  {
    "slug": "cholovicha-synia-zhyletka-r-q",
    "sku": "2474 син",
    "name": "Чоловіча синя жилетка R&Q",
    "short": "Кишені на застібках, дві внутрішні кишені • Якісні зручні манжети",
    "price": 1080,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-5011574-1.webp",
    "image2": "/assets/img/w-5011574-2.webp",
    "url": "/products/cholovicha-synia-zhyletka-r-q/"
  },
  {
    "slug": "khaki-cholovicha-zhyletka-uteplena",
    "sku": "2314 хак",
    "name": "Хакі чоловіча жилетка утеплена",
    "short": "Дві бічні кишені на застібках + дві внутрішні • Капюшон - знімний",
    "price": 1050,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "3XL"
    ],
    "image": "/assets/img/w-4815918-1.webp",
    "image2": null,
    "url": "/products/khaki-cholovicha-zhyletka-uteplena/"
  },
  {
    "slug": "chorna-cholovicha-zhyletka-uteplena",
    "sku": "2314 чор",
    "name": "Чорна чоловіча жилетка утеплена",
    "short": "Дві бічні кишені на застібках + дві внутрішні • Капюшон - знімний",
    "price": 1050,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "vests",
    "sizes": [
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-4142341-1.webp",
    "image2": "/assets/img/w-4142341-2.webp",
    "url": "/products/chorna-cholovicha-zhyletka-uteplena/"
  },
  {
    "slug": "cholovichyi-uteplenyi-zhylet-chornyi-batal",
    "sku": "2208 чор",
    "name": "Чоловічий утеплений жилет чорний БАТАЛ",
    "short": "Кишені на застібках • Капюшон - знімний",
    "price": 1300,
    "oldPrice": null,
    "badge": "📏 Великі розміри",
    "cat": "vests",
    "sizes": [
      "58"
    ],
    "image": "/assets/img/w-2003853-1.webp",
    "image2": "/assets/img/w-2003853-2.webp",
    "url": "/products/cholovichyi-uteplenyi-zhylet-chornyi-batal/"
  },
  {
    "slug": "cholovichyi-uteplenyi-zhylet-synii-batal",
    "sku": "2208 син",
    "name": "Чоловічий утеплений жилет синій БАТАЛ",
    "short": "Кишені на застібках • Капюшон - знімний",
    "price": 1300,
    "oldPrice": null,
    "badge": "📏 Великі розміри",
    "cat": "vests",
    "sizes": [
      "56",
      "58"
    ],
    "image": "/assets/img/w-2003854-1.webp",
    "image2": "/assets/img/w-2003854-2.webp",
    "url": "/products/cholovichyi-uteplenyi-zhylet-synii-batal/"
  },
  {
    "slug": "shapka-cholovicha-beanies-temno-zelena",
    "sku": "5061 тзел",
    "name": "Шапка чоловіча Beanies темно-зелена",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5573866-1.webp",
    "image2": "/assets/img/w-5573866-2.webp",
    "url": "/products/shapka-cholovicha-beanies-temno-zelena/"
  },
  {
    "slug": "shapka-cholovicha-beanies-zelena",
    "sku": "5061 зел",
    "name": "Шапка чоловіча Beanies зелена",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5573865-1.webp",
    "image2": "/assets/img/w-5573865-2.webp",
    "url": "/products/shapka-cholovicha-beanies-zelena/"
  },
  {
    "slug": "shapka-cholovicha-beanies-temno-synia",
    "sku": "5061 тс",
    "name": "Шапка чоловіча Beanies темно-синя",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5573863-1.webp",
    "image2": "/assets/img/w-5573863-2.webp",
    "url": "/products/shapka-cholovicha-beanies-temno-synia/"
  },
  {
    "slug": "shapka-cholovicha-beanies-melanzh",
    "sku": "5061 мел",
    "name": "Шапка чоловіча Beanies меланж",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5573862-1.webp",
    "image2": "/assets/img/w-5573862-2.webp",
    "url": "/products/shapka-cholovicha-beanies-melanzh/"
  },
  {
    "slug": "shapka-cholovicha-beanies-svitlo-sira",
    "sku": "5061 сір",
    "name": "Шапка чоловіча Beanies світло-сіра",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5573861-1.webp",
    "image2": "/assets/img/w-5573861-2.webp",
    "url": "/products/shapka-cholovicha-beanies-svitlo-sira/"
  },
  {
    "slug": "shapka-cholovicha-beanies-indiho",
    "sku": "5061 інд",
    "name": "Шапка чоловіча Beanies індіго",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5573858-1.webp",
    "image2": "/assets/img/w-5573858-2.webp",
    "url": "/products/shapka-cholovicha-beanies-indiho/"
  },
  {
    "slug": "shapka-cholovicha-beanies-rozheva",
    "sku": "5061 рож",
    "name": "Шапка чоловіча Beanies рожева",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5573857-1.webp",
    "image2": "/assets/img/w-5573857-2.webp",
    "url": "/products/shapka-cholovicha-beanies-rozheva/"
  },
  {
    "slug": "shapka-cholovicha-beanies-chorna",
    "sku": "5061 чор",
    "name": "Шапка чоловіча Beanies чорна",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5561260-1.webp",
    "image2": "/assets/img/w-5561260-2.webp",
    "url": "/products/shapka-cholovicha-beanies-chorna/"
  },
  {
    "slug": "shapka-cholovicha-indiho",
    "sku": "5035 інд",
    "name": "Шапка чоловіча індіго",
    "short": "Бавовна + вовна + еластан • Тепло в холод",
    "price": 660,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "acc",
    "sizes": [
      "56–58"
    ],
    "image": "/assets/img/w-5468504-1.webp",
    "image2": "/assets/img/w-5468504-2.webp",
    "url": "/products/shapka-cholovicha-indiho/"
  },
  {
    "slug": "shapka-cholovicha-baklazhan",
    "sku": "5035 бк",
    "name": "Шапка чоловіча баклажан",
    "short": "Бавовна + вовна + еластан • Шапка чоловіча докер щільна вязка",
    "price": 660,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "acc",
    "sizes": [
      "56–58"
    ],
    "image": "/assets/img/w-5468501-1.webp",
    "image2": "/assets/img/w-5468501-2.webp",
    "url": "/products/shapka-cholovicha-baklazhan/"
  },
  {
    "slug": "shapka-cholovicha",
    "sku": "5039",
    "name": "Шапка чоловіча",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 620,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "56–58"
    ],
    "image": "/assets/img/w-4782882-1.webp",
    "image2": "/assets/img/w-4782882-2.webp",
    "url": "/products/shapka-cholovicha/"
  },
  {
    "slug": "shapka-cholovicha-zelena",
    "sku": "5035 зел",
    "name": "Шапка чоловіча зелена",
    "short": "Бавовна + вовна + еластан • Шапка чоловіча докер щільна вязка",
    "price": 660,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "acc",
    "sizes": [
      "56–58"
    ],
    "image": "/assets/img/w-4782872-1.webp",
    "image2": "/assets/img/w-4782872-2.webp",
    "url": "/products/shapka-cholovicha-zelena/"
  },
  {
    "slug": "shapka-cholovicha-bezheva",
    "sku": "5035 беж",
    "name": "Шапка чоловіча бежева",
    "short": "Бавовна + вовна + еластан • Тепло в холод",
    "price": 660,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "acc",
    "sizes": [
      "56–58"
    ],
    "image": "/assets/img/w-4782870-1.webp",
    "image2": "/assets/img/w-4782870-2.webp",
    "url": "/products/shapka-cholovicha-bezheva/"
  },
  {
    "slug": "zhinocha-uteplena-kurtka-podovzhena-chorna",
    "sku": "6028 чор",
    "name": "Жіноча утеплена куртка подовжена чорна",
    "short": "Застібається на блискавку • Бічні кишені + обманки",
    "price": 2000,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "M",
      "L"
    ],
    "image": "/assets/img/w-5563088-1.webp",
    "image2": "/assets/img/w-5563088-2.webp",
    "url": "/products/zhinocha-uteplena-kurtka-podovzhena-chorna/"
  },
  {
    "slug": "zhinocha-uteplena-kurtka-rozheva-korotka",
    "sku": "6027 рож",
    "name": "Жіноча утеплена куртка рожева коротка",
    "short": "Застібається на блискавку • Пояс - шнурок утяжка",
    "price": 1900,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-5582634-1.webp",
    "image2": "/assets/img/w-5582634-2.webp",
    "url": "/products/zhinocha-uteplena-kurtka-rozheva-korotka/"
  },
  {
    "slug": "zhinocha-uteplena-kurtka-svitlo-sira-korotka",
    "sku": "6027 сір",
    "name": "Жіноча утеплена куртка світло-сіра коротка",
    "short": "Застібається на блискавку • Пояс - шнурок утяжка",
    "price": 1900,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-5563086-1.webp",
    "image2": "/assets/img/w-5563086-2.webp",
    "url": "/products/zhinocha-uteplena-kurtka-svitlo-sira-korotka/"
  },
  {
    "slug": "zhinocha-uteplena-kurtka-chorna-na-pukhu",
    "sku": "6025 чор",
    "name": "Жіноча утеплена куртка чорна , на пуху",
    "short": "Застібається на блискавку + вітрозахисна планка на кнопках • Пояс - шнурок утяжка",
    "price": 2500,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5508388-1.webp",
    "image2": "/assets/img/w-5508388-2.webp",
    "url": "/products/zhinocha-uteplena-kurtka-chorna-na-pukhu/"
  },
  {
    "slug": "zhinocha-kurtka-kosukha-chorna",
    "sku": "6018 чор",
    "name": "Жіноча куртка косуха чорна",
    "short": "Підкладка м'яка приємна тканина • Кишені на застібках, дві внутрішніх кишені",
    "price": 1300,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5243038-1.webp",
    "image2": null,
    "url": "/products/zhinocha-kurtka-kosukha-chorna/"
  },
  {
    "slug": "zhinocha-kurtka-kosukha-hrafit",
    "sku": "6018 графіт",
    "name": "Жіноча куртка косуха графіт",
    "short": "Підкладка м'яка приємна тканина • Кишені на застібках, дві внутрішніх кишені",
    "price": 1270,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-5243036-1.webp",
    "image2": "/assets/img/w-5243036-2.webp",
    "url": "/products/zhinocha-kurtka-kosukha-hrafit/"
  },
  {
    "slug": "uteplena-zhinocha-chorna-kurtka-korotka-z-kapiushonom",
    "sku": "6003",
    "name": "Утеплена жіноча чорна куртка коротка з капюшоном",
    "short": "Комір - капюшон • Рукава з манжетами ( резинка )",
    "price": 1850,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "L",
      "2XL"
    ],
    "image": "/assets/img/w-4443535-1.webp",
    "image2": "/assets/img/w-4443535-2.webp",
    "url": "/products/uteplena-zhinocha-chorna-kurtka-korotka-z-kapiushonom/"
  },
  {
    "slug": "uteplena-zhinocha-kurtka-demisezon-chorna-poias-rezynka",
    "sku": "6002 чор",
    "name": "Утеплена жіноча куртка демісезон чорна пояс резинка",
    "short": "Комір - капюшон • Рукава з манжетами ( резинка )",
    "price": 1800,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "XL"
    ],
    "image": "/assets/img/w-4443531-1.webp",
    "image2": "/assets/img/w-4443531-2.webp",
    "url": "/products/uteplena-zhinocha-kurtka-demisezon-chorna-poias-rezynka/"
  },
  {
    "slug": "uteplena-zhinocha-kurtka-demisezon-svitlo-lavandova",
    "sku": "6001 лав",
    "name": "Утеплена жіноча куртка демісезон світло-лавандова",
    "short": "Одна внутрішня кишеня • Комір стійка а зовні комір - капюшон",
    "price": 1700,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "L",
      "2XL",
      "3XL"
    ],
    "image": "/assets/img/w-4443530-1.webp",
    "image2": "/assets/img/w-4443530-2.webp",
    "url": "/products/uteplena-zhinocha-kurtka-demisezon-svitlo-lavandova/"
  },
  {
    "slug": "zhinochyi-uteplenyi-kostium-taen-moko",
    "sku": "6030 мок",
    "name": "Жіночий утеплений костюм Taen моко",
    "short": "Напис - вишивка • Штани на манжеті",
    "price": 2600,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-5508380-1.webp",
    "image2": "/assets/img/w-5508380-2.webp",
    "url": "/products/zhinochyi-uteplenyi-kostium-taen-moko/"
  },
  {
    "slug": "zhinochyi-holf-melanzh-teplyi",
    "sku": "6026 мел",
    "name": "Жіночий гольф меланж теплий",
    "short": "Утеплена модель • Сучасний крій",
    "price": 980,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "women",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5582656-1.webp",
    "image2": "/assets/img/w-5582656-2.webp",
    "url": "/products/zhinochyi-holf-melanzh-teplyi/"
  },
  {
    "slug": "zhinochyi-holf-indiho-teplyi",
    "sku": "6026 інд",
    "name": "Жіночий гольф індіго теплий",
    "short": "Утеплена модель • Сучасний крій",
    "price": 980,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "women",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5582654-1.webp",
    "image2": "/assets/img/w-5582654-2.webp",
    "url": "/products/zhinochyi-holf-indiho-teplyi/"
  },
  {
    "slug": "zhinochyi-holf-madzhenta-teplyi",
    "sku": "6026 мад",
    "name": "Жіночий гольф маджента теплий",
    "short": "Утеплена модель • Сучасний крій",
    "price": 980,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "women",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5582644-1.webp",
    "image2": "/assets/img/w-5582644-2.webp",
    "url": "/products/zhinochyi-holf-madzhenta-teplyi/"
  },
  {
    "slug": "zhinochyi-holf-rozhevyi-teplyi",
    "sku": "6026 рож",
    "name": "Жіночий гольф рожевий теплий",
    "short": "Утеплена модель • Сучасний крій",
    "price": 980,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "women",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5582642-1.webp",
    "image2": "/assets/img/w-5582642-2.webp",
    "url": "/products/zhinochyi-holf-rozhevyi-teplyi/"
  },
  {
    "slug": "zhinochyi-holf-fioletovyi-teplyi",
    "sku": "6026 фіол",
    "name": "Жіночий гольф фіолетовий теплий",
    "short": "Утеплена модель • Сучасний крій",
    "price": 980,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "women",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5582641-1.webp",
    "image2": "/assets/img/w-5582641-2.webp",
    "url": "/products/zhinochyi-holf-fioletovyi-teplyi/"
  },
  {
    "slug": "zhinochyi-holf-bezhevyi-teplyi",
    "sku": "6026 беж",
    "name": "Жіночий гольф бежевий теплий",
    "short": "Утеплена модель • Сучасний крій",
    "price": 980,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "women",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5582638-1.webp",
    "image2": "/assets/img/w-5582638-2.webp",
    "url": "/products/zhinochyi-holf-bezhevyi-teplyi/"
  },
  {
    "slug": "zhinochyi-holf-svitlo-siryi-teplyi",
    "sku": "6026 ссір",
    "name": "Жіночий гольф світло-сірий теплий",
    "short": "Утеплена модель • Сучасний крій",
    "price": 980,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "women",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5582637-1.webp",
    "image2": "/assets/img/w-5582637-2.webp",
    "url": "/products/zhinochyi-holf-svitlo-siryi-teplyi/"
  },
  {
    "slug": "zhinochyi-holf-siryi-teplyi",
    "sku": "6026 сір",
    "name": "Жіночий гольф сірий теплий",
    "short": "Утеплена модель • Сучасний крій",
    "price": 980,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "women",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5582636-1.webp",
    "image2": "/assets/img/w-5582636-2.webp",
    "url": "/products/zhinochyi-holf-siryi-teplyi/"
  },
  {
    "slug": "zhinochyi-holf-zelenyi-teplyi",
    "sku": "6026 зел",
    "name": "Жіночий гольф зелений теплий",
    "short": "Утеплена модель • Сучасний крій",
    "price": 980,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "women",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5561937-1.webp",
    "image2": "/assets/img/w-5561937-2.webp",
    "url": "/products/zhinochyi-holf-zelenyi-teplyi/"
  },
  {
    "slug": "zhinochyi-holf-chervonyi-teplyi",
    "sku": "6026 чер",
    "name": "Жіночий гольф червоний теплий",
    "short": "Утеплена модель • Сучасний крій",
    "price": 980,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "women",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5561936-1.webp",
    "image2": "/assets/img/w-5561936-2.webp",
    "url": "/products/zhinochyi-holf-chervonyi-teplyi/"
  },
  {
    "slug": "zhinocha-uteplena-kofta-khudi-chorna-ynt",
    "sku": "6013 беж",
    "name": "Жіноча утеплена кофта худі чорна YNT (арт. 6013 беж)",
    "short": "Утеплена модель • Сучасний крій",
    "price": 1230,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-4940921-1.webp",
    "image2": "/assets/img/w-4940921-2.webp",
    "url": "/products/zhinocha-uteplena-kofta-khudi-chorna-ynt/"
  },
  {
    "slug": "zhinocha-uteplena-kofta-khudi-chorna-ynt-6013-chor",
    "sku": "6013 чор",
    "name": "Жіноча утеплена кофта худі чорна YNT (арт. 6013 чор)",
    "short": "Утеплена модель • Сучасний крій",
    "price": 1230,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-4940920-1.webp",
    "image2": "/assets/img/w-4940920-2.webp",
    "url": "/products/zhinocha-uteplena-kofta-khudi-chorna-ynt-6013-chor/"
  },
  {
    "slug": "zhinocha-uteplena-kofta-khudi-bila-ynt",
    "sku": "6013 біл2",
    "name": "Жіноча утеплена кофта худі біла YNT (арт. 6013 біл2)",
    "short": "Утеплена модель • Сучасний крій",
    "price": 1230,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-4940913-1.webp",
    "image2": "/assets/img/w-4940913-2.webp",
    "url": "/products/zhinocha-uteplena-kofta-khudi-bila-ynt/"
  },
  {
    "slug": "zhinocha-uteplena-kofta-khudi-bila-ynt-6013-bil",
    "sku": "6013 біл",
    "name": "Жіноча утеплена кофта худі біла YNT (арт. 6013 біл)",
    "short": "Утеплена модель • Сучасний крій",
    "price": 1230,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-4940908-1.webp",
    "image2": "/assets/img/w-4940908-2.webp",
    "url": "/products/zhinocha-uteplena-kofta-khudi-bila-ynt-6013-bil/"
  },
  {
    "slug": "zhinocha-uteplena-kofta-khudi-bezheva",
    "sku": "6012 беж",
    "name": "Жіноча утеплена кофта худі бежева",
    "short": "Утеплена модель • Сучасний крій",
    "price": 1230,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-4940906-1.webp",
    "image2": "/assets/img/w-4940906-2.webp",
    "url": "/products/zhinocha-uteplena-kofta-khudi-bezheva/"
  },
  {
    "slug": "zhinocha-uteplena-kofta-khudi-chorna",
    "sku": "6012 чор",
    "name": "Жіноча утеплена кофта худі чорна",
    "short": "Утеплена модель • Сучасний крій",
    "price": 1230,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-4940897-1.webp",
    "image2": "/assets/img/w-4940897-2.webp",
    "url": "/products/zhinocha-uteplena-kofta-khudi-chorna/"
  },
  {
    "slug": "zhinocha-bila-uteplena-zhyletka-bez-kapiushona",
    "sku": "6015 біл",
    "name": "Жіноча біла утеплена жилетка без капюшона",
    "short": "Дві бічні кишені • Комір - стійка",
    "price": 1380,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "42",
      "44",
      "46",
      "48",
      "50"
    ],
    "image": "/assets/img/w-5179417-1.webp",
    "image2": "/assets/img/w-5179417-2.webp",
    "url": "/products/zhinocha-bila-uteplena-zhyletka-bez-kapiushona/"
  },
  {
    "slug": "zhinochi-rukavychky-mitenky-kotiachi-lapky-siri",
    "sku": "6029 сір",
    "name": "Жіночі рукавички мітенки „котячі лапки“ сірі",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5661487-1.webp",
    "image2": "/assets/img/w-5661487-2.webp",
    "url": "/products/zhinochi-rukavychky-mitenky-kotiachi-lapky-siri/"
  },
  {
    "slug": "zhinochi-rukavychky-mitenky-kotiachi-lapky-temno-siri",
    "sku": "6029 тс",
    "name": "Жіночі рукавички мітенки „котячі лапки“ темно-сірі",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5661484-1.webp",
    "image2": "/assets/img/w-5661484-2.webp",
    "url": "/products/zhinochi-rukavychky-mitenky-kotiachi-lapky-temno-siri/"
  },
  {
    "slug": "zhinochi-rukavychky-mitenky-kotiachi-lapky-rozhevi",
    "sku": "6029 рож",
    "name": "Жіночі рукавички мітенки „котячі лапки“ рожеві",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5661483-1.webp",
    "image2": "/assets/img/w-5661483-2.webp",
    "url": "/products/zhinochi-rukavychky-mitenky-kotiachi-lapky-rozhevi/"
  },
  {
    "slug": "zhinochi-rukavychky-mitenky-kotiachi-lapky-bili",
    "sku": "6029 білі",
    "name": "Жіночі рукавички мітенки „котячі лапки“ білі",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5661482-1.webp",
    "image2": "/assets/img/w-5661482-2.webp",
    "url": "/products/zhinochi-rukavychky-mitenky-kotiachi-lapky-bili/"
  },
  {
    "slug": "zhinochi-rukavychky-mitenky-kotiachi-lapky-molochni",
    "sku": "6029 мол",
    "name": "Жіночі рукавички мітенки „котячі лапки“ молочні",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5661480-1.webp",
    "image2": "/assets/img/w-5661480-2.webp",
    "url": "/products/zhinochi-rukavychky-mitenky-kotiachi-lapky-molochni/"
  },
  {
    "slug": "zhinochi-rukavychky-mitenky-kotiachi-lapky-chorni",
    "sku": "6029 чор",
    "name": "Жіночі рукавички мітенки „котячі лапки“ чорні",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5661479-1.webp",
    "image2": "/assets/img/w-5661479-2.webp",
    "url": "/products/zhinochi-rukavychky-mitenky-kotiachi-lapky-chorni/"
  },
  {
    "slug": "zhinochi-rukavychky-mitenky-kotiachi-lapky-korychnevi",
    "sku": "6029 кор",
    "name": "Жіночі рукавички мітенки „котячі лапки“ коричневі",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5661478-1.webp",
    "image2": "/assets/img/w-5661478-2.webp",
    "url": "/products/zhinochi-rukavychky-mitenky-kotiachi-lapky-korychnevi/"
  },
  {
    "slug": "zhinochi-rukavychky-mitenky-kotiachi-lapky-svitlo-korychnevi",
    "sku": "6029 скор",
    "name": "Жіночі рукавички мітенки „котячі лапки“ світло-коричневі",
    "short": "Тепло в холод • Мʼякий матеріал",
    "price": 780,
    "oldPrice": null,
    "badge": "🧶 Тепла",
    "cat": "acc",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5661477-1.webp",
    "image2": "/assets/img/w-5661477-2.webp",
    "url": "/products/zhinochi-rukavychky-mitenky-kotiachi-lapky-svitlo-korychnevi/"
  },
  {
    "slug": "zhinochi-utepleni-dzhynsy-siri-poias-rezynka",
    "sku": "6010 сір",
    "name": "Жіночі утеплені джинси сірі пояс резинка",
    "short": "Пояс - резинка + шнурок • Утеплена модель",
    "price": 1500,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "32",
      "33",
      "36",
      "38"
    ],
    "image": "/assets/img/w-4815914-1.webp",
    "image2": null,
    "url": "/products/zhinochi-utepleni-dzhynsy-siri-poias-rezynka/"
  },
  {
    "slug": "zhinochi-utepleni-dzhynsy-syni-dcl",
    "sku": "6008 син",
    "name": "Жіночі утеплені джинси сині DCL",
    "short": "Утеплена модель • Сучасний крій",
    "price": 1550,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "25",
      "26",
      "27",
      "28",
      "30"
    ],
    "image": "/assets/img/w-4815913-1.webp",
    "image2": "/assets/img/w-4815913-2.webp",
    "url": "/products/zhinochi-utepleni-dzhynsy-syni-dcl/"
  },
  {
    "slug": "zhinochi-utepleni-dzhynsy-siri-dcl",
    "sku": "6008 сір",
    "name": "Жіночі утеплені джинси сірі DCL",
    "short": "Дроп: 1050 грн | Ціна продажу від 1450 грн • Утеплена модель",
    "price": 1550,
    "oldPrice": null,
    "badge": "❄️ Зима",
    "cat": "women",
    "sizes": [
      "26",
      "29"
    ],
    "image": "/assets/img/w-4815912-1.webp",
    "image2": "/assets/img/w-4815912-2.webp",
    "url": "/products/zhinochi-utepleni-dzhynsy-siri-dcl/"
  },
  {
    "slug": "teple-chorne-oversaiz-khudi",
    "sku": "BZH1",
    "name": "Тепле чорне оверсайз худі",
    "short": "Капюшон зі шнурком • Манжети на рукавах і низ худи - рібана",
    "price": 1540,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-4689285-1.webp",
    "image2": "/assets/img/w-4689285-2.webp",
    "url": "/products/teple-chorne-oversaiz-khudi/"
  },
  {
    "slug": "tepli-chorni-karho-shtany-chorni",
    "sku": "BZK01",
    "name": "Теплі чорні карго-штани чорні",
    "short": "Низ штанів резинка • Вільна посадка",
    "price": 1550,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-5215916-1.webp",
    "image2": "/assets/img/w-5215916-2.webp",
    "url": "/products/tepli-chorni-karho-shtany-chorni/"
  },
  {
    "slug": "tepli-chorni-oversaiz-shtany-koiot",
    "sku": "BZH2",
    "name": "Теплі чорні оверсайз штани койот",
    "short": "Низ штанів резинка • Вільна посадка",
    "price": 1550,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-5215905-1.webp",
    "image2": "/assets/img/w-5215905-2.webp",
    "url": "/products/tepli-chorni-oversaiz-shtany-koiot/"
  },
  {
    "slug": "tepli-chorni-oversaiz-shtany-chorni",
    "sku": "BZH1",
    "name": "Теплі чорні оверсайз штани чорні",
    "short": "Низ штанів резинка • Вільна посадка",
    "price": 1550,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-4689290-1.webp",
    "image2": "/assets/img/w-4689290-2.webp",
    "url": "/products/tepli-chorni-oversaiz-shtany-chorni/"
  },
  {
    "slug": "cholovichi-tepli-koiot-shtany",
    "sku": "TEPLYSHTANY003",
    "name": "Чоловічі теплі койот штани",
    "short": "Вшита резинка внизу штанин • Тепла внутрішня сторона",
    "price": 1430,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-4068929-1.webp",
    "image2": "/assets/img/w-4068929-2.webp",
    "url": "/products/cholovichi-tepli-koiot-shtany/"
  },
  {
    "slug": "cholovichi-tepli-khaki-shtany",
    "sku": "TEPLYSHTANY002",
    "name": "Чоловічі теплі хакі штани",
    "short": "Вшита резинка внизу штанин • Тепла внутрішня сторона",
    "price": 1430,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-4068927-1.webp",
    "image2": "/assets/img/w-4068927-2.webp",
    "url": "/products/cholovichi-tepli-khaki-shtany/"
  },
  {
    "slug": "cholovichi-tepli-chorni-shtany",
    "sku": "TEPLYSHTANY001",
    "name": "Чоловічі теплі чорні штани",
    "short": "Вшита резинка внизу штанин • Тепла внутрішня сторона",
    "price": 1430,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "S",
      "M",
      "L",
      "XL",
      "2XL"
    ],
    "image": "/assets/img/w-4068926-1.webp",
    "image2": "/assets/img/w-4068926-2.webp",
    "url": "/products/cholovichi-tepli-chorni-shtany/"
  },
  {
    "slug": "bazovyi-oversai-kostium",
    "sku": "BZK1",
    "name": "Базовий оверсай костюм",
    "short": "Капюшон зі шнурком • Манжети на рукавах і низ худи - рібана",
    "price": 2509,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "knit",
    "sizes": [
      "S",
      "M",
      "L",
      "XL"
    ],
    "image": "/assets/img/w-4689078-1.webp",
    "image2": "/assets/img/w-4689078-2.webp",
    "url": "/products/bazovyi-oversai-kostium/"
  },
  {
    "slug": "zip-khudi-yarm-crop-hot-black-oversize-fleece",
    "sku": "Ya44",
    "name": "Зіп худі Yarm Crop Hot Black, oversize, Fleece",
    "short": "Тепла флісова сторона • Капюшон",
    "price": 3000,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "XXXS",
      "XXS",
      "XS",
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-5529166-1.webp",
    "image2": "/assets/img/w-5529166-2.webp",
    "url": "/products/zip-khudi-yarm-crop-hot-black-oversize-fleece/"
  },
  {
    "slug": "zip-khudi-yarm-base-gray-fleece",
    "sku": "YA10",
    "name": "Зіп-худі YARM base, Gray, fleece",
    "short": "Тепла флісова сторона • Капюшон",
    "price": 2000,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "XXXS",
      "XXS",
      "XS",
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-5506660-1.webp",
    "image2": "/assets/img/w-5506660-2.webp",
    "url": "/products/zip-khudi-yarm-base-gray-fleece/"
  },
  {
    "slug": "zip-khudi-yarm-base-black-fleece",
    "sku": "YA13",
    "name": "Зіп-худі YARM base, black, fleece",
    "short": "Тепла флісова сторона • Капюшон",
    "price": 2000,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "XXXS",
      "XXS",
      "XS",
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-5506656-1.webp",
    "image2": "/assets/img/w-5506656-2.webp",
    "url": "/products/zip-khudi-yarm-base-black-fleece/"
  },
  {
    "slug": "zip-khudi-yarm-underlay-flis-chorna",
    "sku": "YA17",
    "name": "Зіп-худі YARM Underlay фліс, чорна",
    "short": "Тепла флісова сторона • Капюшон",
    "price": 2500,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S"
    ],
    "image": "/assets/img/w-5506651-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-yarm-underlay-flis-chorna/"
  },
  {
    "slug": "zip-khudi-yarm-gothic-flis-chorna",
    "sku": "YA19",
    "name": "Зіп-худі Yarm Gothic, фліс, чорна",
    "short": "Тепла флісова сторона • Капюшон",
    "price": 2300,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "XXXS",
      "XXS",
      "XS"
    ],
    "image": "/assets/img/w-5506646-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-yarm-gothic-flis-chorna/"
  },
  {
    "slug": "zip-khudi-yarm-gothic-flis-sira",
    "sku": "YA21",
    "name": "Зіп-худі Yarm Gothic, фліс, сіра",
    "short": "Тепла флісова сторона • Капюшон",
    "price": 2300,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-5506644-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-yarm-gothic-flis-sira/"
  },
  {
    "slug": "zip-khudi-scripture-flis-chorna",
    "sku": "Ya23",
    "name": "Zip худі Scripture , фліс, чорна",
    "short": "Тепла флісова сторона • Капюшон",
    "price": 2300,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "hoodies",
    "sizes": [
      "XXXS",
      "XXS",
      "XS",
      "S"
    ],
    "image": "/assets/img/w-5506630-1.webp",
    "image2": null,
    "url": "/products/zip-khudi-scripture-flis-chorna/"
  },
  {
    "slug": "shtany-yarm-flared-sport-black-fleece",
    "sku": "Ya45",
    "name": "Штани Yarm Flared Sport Black, Fleece",
    "short": "Тепла внутрішня сторона • Зручний пояс",
    "price": 2400,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "XXXS",
      "XXS",
      "XS",
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-5529208-1.webp",
    "image2": "/assets/img/w-5529208-2.webp",
    "url": "/products/shtany-yarm-flared-sport-black-fleece/"
  },
  {
    "slug": "shtany-yarm-harem-black-fleece",
    "sku": "Ya43",
    "name": "Штани Yarm Harem Black, Fleece",
    "short": "Тепла внутрішня сторона • Зручний пояс",
    "price": 2400,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "XXXS",
      "XXS",
      "XS",
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-5522747-1.webp",
    "image2": "/assets/img/w-5522747-2.webp",
    "url": "/products/shtany-yarm-harem-black-fleece/"
  },
  {
    "slug": "shtany-yarm-reverse-flis-siri",
    "sku": "YA009",
    "name": "Штани Yarm Reverse, фліс сірі",
    "short": "Тепла внутрішня сторона • Зручний пояс",
    "price": 2000,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "XXXS",
      "XXS",
      "XS",
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-5506642-1.webp",
    "image2": null,
    "url": "/products/shtany-yarm-reverse-flis-siri/"
  },
  {
    "slug": "shtany-yarm-reverse-flis-chorni",
    "sku": "Ya12",
    "name": "Штани Yarm Reverse, фліс чорні",
    "short": "Тепла внутрішня сторона • Зручний пояс",
    "price": 2000,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "XS",
      "S",
      "L",
      "XXXS",
      "XXS",
      "M"
    ],
    "image": "/assets/img/w-5506641-1.webp",
    "image2": null,
    "url": "/products/shtany-yarm-reverse-flis-chorni/"
  },
  {
    "slug": "shtany-yarm-flis-siri",
    "sku": "YA14",
    "name": "Штани YARM фліс сірі",
    "short": "Тепла внутрішня сторона • Зручний пояс",
    "price": 2000,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "XXXS",
      "XXS",
      "XS",
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-5506640-1.webp",
    "image2": null,
    "url": "/products/shtany-yarm-flis-siri/"
  },
  {
    "slug": "shtany-yarm-flis-chorni",
    "sku": "Ya16",
    "name": "Штани Yarm фліс чорні",
    "short": "Тепла внутрішня сторона • Зручний пояс",
    "price": 2000,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "XXS",
      "XS",
      "S",
      "M",
      "L",
      "XXXS"
    ],
    "image": "/assets/img/w-5506639-1.webp",
    "image2": null,
    "url": "/products/shtany-yarm-flis-chorni/"
  },
  {
    "slug": "shtany-yarm-underlay-flis-chorni",
    "sku": "YA18",
    "name": "Штани YARM Underlay фліс, чорні",
    "short": "Тепла внутрішня сторона • Зручний пояс",
    "price": 2500,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "S"
    ],
    "image": "/assets/img/w-5506634-1.webp",
    "image2": null,
    "url": "/products/shtany-yarm-underlay-flis-chorni/"
  },
  {
    "slug": "shtany-yarm-gothic-flis-chorni",
    "sku": "YA20",
    "name": "Штани Yarm Gothic, фліс, чорні",
    "short": "Тепла внутрішня сторона • Зручний пояс",
    "price": 2300,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "M",
      "XXXS"
    ],
    "image": "/assets/img/w-5506633-1.webp",
    "image2": null,
    "url": "/products/shtany-yarm-gothic-flis-chorni/"
  },
  {
    "slug": "shtany-yarm-gothic-flis-siri",
    "sku": "YA22",
    "name": "Штани Yarm Gothic, фліс, сірі",
    "short": "Тепла внутрішня сторона • Зручний пояс",
    "price": 2300,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "S",
      "XXXS",
      "L"
    ],
    "image": "/assets/img/w-5506632-1.webp",
    "image2": null,
    "url": "/products/shtany-yarm-gothic-flis-siri/"
  },
  {
    "slug": "shtany-scripture-flis-chorni",
    "sku": "Ya24",
    "name": "Штани Scripture фліс чорні",
    "short": "Тепла внутрішня сторона • Зручний пояс",
    "price": 2300,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "pants",
    "sizes": [
      "XXS",
      "S"
    ],
    "image": "/assets/img/w-5506628-1.webp",
    "image2": null,
    "url": "/products/shtany-scripture-flis-chorni/"
  },
  {
    "slug": "kardyhan-alpaka-bilyi",
    "sku": "42-8",
    "name": "Кардиган альпака білий",
    "short": "Утеплена модель • Сучасний крій",
    "price": 1465,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "women",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5573756-1.webp",
    "image2": null,
    "url": "/products/kardyhan-alpaka-bilyi/"
  },
  {
    "slug": "kardyhan-alpaka-shoko",
    "sku": "42-6",
    "name": "Кардиган альпака шоко",
    "short": "Утеплена модель • Сучасний крій",
    "price": 1465,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "women",
    "sizes": [
      "Універсальний"
    ],
    "image": "/assets/img/w-5556664-1.webp",
    "image2": "/assets/img/w-5556664-2.webp",
    "url": "/products/kardyhan-alpaka-shoko/"
  },
  {
    "slug": "2-storonnii-flis",
    "sku": "42-4",
    "name": "2 сторонній фліс",
    "short": "Утеплена модель • Сучасний крій",
    "price": 1400,
    "oldPrice": null,
    "badge": "🔥 На флісі",
    "cat": "women",
    "sizes": [
      "42–46 шоколад",
      "42–46 беж",
      "42–46 графіт"
    ],
    "image": "/assets/img/w-5556656-1.webp",
    "image2": "/assets/img/w-5556656-2.webp",
    "url": "/products/2-storonnii-flis/"
  },
  {
    "slug": "cholovichyi-holf-bordo",
    "sku": "W033b",
    "name": "Чоловічий гольф бордо",
    "short": "Приталений чоловічий гольф рубчик • Комір з підворотом",
    "price": 750,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "knit",
    "sizes": [
      "XS–L"
    ],
    "image": "/assets/img/w-2003059-1.webp",
    "image2": "/assets/img/w-2003059-2.webp",
    "url": "/products/cholovichyi-holf-bordo/"
  }
];
