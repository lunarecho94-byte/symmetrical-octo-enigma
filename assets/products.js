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
  }
];
