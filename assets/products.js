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
  "acc": "Аксесуари"
};

window.PRODUCTS = [
  {
    "slug": "zymova-cholovicha-kurtka-z-khutrom-na-kaptiushoni-chorna",
    "sku": "2445",
    "name": "Зимова чоловіча куртка з хутром на капюшоні, чорна",
    "short": "Знімний капюшон зі знімним хутром • 4 кишені на блискавках + внутрішня кишеня",
    "price": 2750,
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
    "url": "/products/zymova-cholovicha-kurtka-z-khutrom-na-kaptiushoni-chorna/"
  },
  {
    "slug": "zymova-kurtka-cholovicha-prime-chorna",
    "sku": "2595 чор",
    "name": "Зимова чоловіча куртка Prime, чорна",
    "short": "Знімний капюшон зі шнурком-утяжкою • Бічні кишені + 2 внутрішні",
    "price": 3000,
    "oldPrice": null,
    "badge": "🔥 Холофайбер 250",
    "cat": "men-jackets",
    "sizes": [
      "2XL",
      "3XL",
      "4XL"
    ],
    "image": "/assets/img/w-5628994-1.webp",
    "url": "/products/zymova-kurtka-cholovicha-prime-chorna/"
  },
  {
    "slug": "zymova-kurtka-cholovicha-prime-sira",
    "sku": "2595 сір",
    "name": "Зимова чоловіча куртка Prime, сіра",
    "short": "Знімний капюшон зі шнурком-утяжкою • Бічні кишені + 2 внутрішні",
    "price": 3000,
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
    "url": "/products/zymova-kurtka-cholovicha-prime-sira/"
  },
  {
    "slug": "zymova-podovzhena-parka-cholovicha-batal-chorna",
    "sku": "2593 чор",
    "name": "Зимова подовжена парка БАТАЛ, чорна",
    "short": "Подвійний бігунок блискавки + кнопки • 2 кишені на блискавках + 2 на кнопках + внутрішня",
    "price": 2400,
    "oldPrice": null,
    "badge": "📏 Великі розміри",
    "cat": "men-jackets",
    "sizes": [
      "5XL",
      "6XL",
      "7XL"
    ],
    "image": "/assets/img/w-5629000-1.webp",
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
    "url": "/products/zymova-cholovicha-kurtka-stobana-chorna/"
  },
  {
    "slug": "zymova-cholovicha-kurtka-wp-z-kaptiushonom-chorna",
    "sku": "2120 чор",
    "name": "Зимова чоловіча куртка WP з капюшоном, чорна",
    "short": "Прогумована блискавка + вітрозахисна планка • Бічні кишені та кишеня на рукаві на блискавках",
    "price": 2300,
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
    "url": "/products/zymova-cholovicha-kurtka-wp-z-kaptiushonom-chorna/"
  },
  {
    "slug": "zymova-cholovicha-kurtka-wp-z-kaptiushonom-khaki",
    "sku": "2120 хак",
    "name": "Зимова чоловіча куртка WP з капюшоном, хакі",
    "short": "Прогумована блискавка + вітрозахисна планка • Бічні кишені та кишеня на рукаві на блискавках",
    "price": 2300,
    "oldPrice": null,
    "badge": "❄️ До −20°C",
    "cat": "men-jackets",
    "sizes": [
      "L",
      "XL",
      "3XL"
    ],
    "image": "/assets/img/w-3801840-1.webp",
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
    "url": "/products/cholovicha-kurtka-batal-uteplena-sira/"
  },
  {
    "slug": "cholovicha-stobana-kurtka-batal-z-kaptiushonom-chorna",
    "sku": "2206",
    "name": "Чоловіча стьобана куртка БАТАЛ з капюшоном, чорна",
    "short": "Знімний капюшон • Кишеня на грудях + бічні на блискавках + 2 внутрішні",
    "price": 1500,
    "oldPrice": null,
    "badge": "💸 Найкраща ціна",
    "cat": "men-jackets",
    "sizes": [
      "4XL",
      "5XL"
    ],
    "image": "/assets/img/w-2003850-1.webp",
    "url": "/products/cholovicha-stobana-kurtka-batal-z-kaptiushonom-chorna/"
  },
  {
    "slug": "dublianka-cholovicha-chorna-na-khutri",
    "sku": "2588",
    "name": "Дублянка чоловіча на хутрі, чорна",
    "short": "Коміp з ремінцем • 2 бічні + 2 внутрішні кишені",
    "price": 2800,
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
    "url": "/products/dublianka-cholovicha-chorna-na-khutri/"
  },
  {
    "slug": "dublianka-cholovicha-klasychna-na-khutri",
    "sku": "2591",
    "name": "Дублянка чоловіча класична на хутрі",
    "short": "Комір з ремінцем • 2 бічні + 2 внутрішні кишені",
    "price": 2350,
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
    "url": "/products/dublianka-cholovicha-klasychna-na-khutri/"
  },
  {
    "slug": "cholovicha-shkiriana-kurtka-kosukha-na-khutri-chorna",
    "sku": "2450",
    "name": "Чоловіча шкіряна косуха на хутрі, чорна",
    "short": "2 бічні + 2 нагрудні кишені на блискавках • 2 внутрішні кишені на блискавках",
    "price": 3150,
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
    "url": "/products/cholovicha-shkiriana-kurtka-kosukha-na-khutri-chorna/"
  },
  {
    "slug": "chorna-shkiriana-kurtka-na-khutri-z-kysheniamy-na-grudiakh",
    "sku": "2497",
    "name": "Шкіряна куртка на чорному хутрі з нагрудними кишенями",
    "short": "Бічні кишені на блискавках + нагрудні • Внутрішня кишеня",
    "price": 2850,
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
    "url": "/products/chorna-shkiriana-kurtka-na-khutri-z-kysheniamy-na-grudiakh/"
  },
  {
    "slug": "shkiriana-kurtka-klasychna-na-khutri",
    "sku": "2487",
    "name": "Шкіряна куртка класична на хутрі",
    "short": "Бічні кишені на кнопках • Внутрішня кишеня",
    "price": 2850,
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
    "url": "/products/shkiriana-kurtka-klasychna-na-khutri/"
  },
  {
    "slug": "zhinocha-kurtka-kosukha-na-khutri",
    "sku": "6007",
    "name": "Жіноча косуха на хутрі",
    "short": "Ремінь на поясі та манжетах • Металеві застібки та декоративні кнопки",
    "price": 3350,
    "oldPrice": null,
    "badge": "🖤 Косуха",
    "cat": "women",
    "sizes": [
      "S",
      "M",
      "L"
    ],
    "image": "/assets/img/w-4811786-1.webp",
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
    "url": "/products/zhinocha-korotka-uteplena-kurtka-korychneva/"
  },
  {
    "slug": "zhinochyi-uteplenyi-kostium-taen-chornyi",
    "sku": "6030 чор",
    "name": "Жіночий утеплений костюм Taen, чорний",
    "short": "Кофта + штани • Вишитий напис",
    "price": 2700,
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
    "url": "/products/zhinochyi-uteplenyi-kostium-taen-chornyi/"
  },
  {
    "slug": "zhinochyi-uteplenyi-kostium-taen-molochnyi",
    "sku": "6030 мол",
    "name": "Жіночий утеплений костюм Taen, молочний",
    "short": "Кофта + штани • Вишитий напис",
    "price": 2700,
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
    "url": "/products/zhinochyi-uteplenyi-kostium-taen-molochnyi/"
  },
  {
    "slug": "zhinocha-uteplena-zhyletka-chorna",
    "sku": "6015 чор",
    "name": "Жіноча утеплена жилетка, чорна",
    "short": "Комір-стійка • 2 бічні кишені",
    "price": 1280,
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
    "url": "/products/zhinocha-uteplena-zhyletka-chorna/"
  },
  {
    "slug": "zhinocha-uteplena-zhyletka-sira",
    "sku": "6015 сір",
    "name": "Жіноча утеплена жилетка, сіра",
    "short": "Комір-стійка • 2 бічні кишені",
    "price": 1280,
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
    "url": "/products/zhinocha-uteplena-zhyletka-sira/"
  },
  {
    "slug": "cholovichyi-uteplenyi-zhylet-batal-chornyi",
    "sku": "2431 чор",
    "name": "Чоловічий утеплений жилет БАТАЛ, чорний",
    "short": "Знімний капюшон • Кишені на блискавках + 2 внутрішні",
    "price": 1350,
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
    "url": "/products/cholovichyi-uteplenyi-zhylet-batal-chornyi/"
  },
  {
    "slug": "cholovicha-zhyletka-rq-chorna",
    "sku": "2474 чор",
    "name": "Чоловіча утеплена жилетка R&Q, чорна",
    "short": "Кишені на блискавках + 2 внутрішні • Пояс на резинці",
    "price": 980,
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
    "url": "/products/cholovicha-zhyletka-rq-chorna/"
  },
  {
    "slug": "cholovichyi-uteplenyi-sportyvnyi-kostium-batal-fm-chornyi",
    "sku": "2600 чор",
    "name": "Чоловічий утеплений спортивний костюм БАТАЛ FM, чорний",
    "short": "Кофта + прямі штани • Вишитий логотип",
    "price": 3150,
    "oldPrice": null,
    "badge": "🇹🇷 Туреччина",
    "cat": "knit",
    "sizes": [
      "3XL",
      "4XL",
      "5XL"
    ],
    "image": "/assets/img/w-5644923-1.webp",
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
    "url": "/products/cholovichyi-uteplenyi-kostium-hood-na-flisi-chornyi/"
  },
  {
    "slug": "kofta-cholovicha-flisova-fm-chorna",
    "sku": "2549 чор",
    "name": "Чоловіча флісова кофта FM, чорна",
    "short": "2 кишені на блискавках • Манжети та пояс на тонкій резинці",
    "price": 1300,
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
    "url": "/products/cholovichi-utepleni-dzhynsy-kargo-vv-chorni/"
  },
  {
    "slug": "cholovichi-utepleni-briuky-ls-na-flisi-khaki",
    "sku": "2471 хак",
    "name": "Чоловічі утеплені брюки LS на флісі, хакі",
    "short": "Пряма штанина • 4 кишені: 2 бічні, 2 задні",
    "price": 1300,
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
    "url": "/products/cholovichi-utepleni-briuky-ls-na-flisi-khaki/"
  },
  {
    "slug": "shapka-cholovicha-doker-svitlo-korychneva",
    "sku": "5035 ск",
    "name": "Чоловіча шапка-докер щільної вʼязки, світло-коричнева",
    "short": "Щільна вʼязка • Модель «докер»",
    "price": 320,
    "oldPrice": null,
    "badge": "🧶 Вовна",
    "cat": "acc",
    "sizes": [
      "56–58"
    ],
    "image": "/assets/img/w-5468508-1.webp",
    "url": "/products/shapka-cholovicha-doker-svitlo-korychneva/"
  }
];
