# -*- coding: utf-8 -*-
"""Автопублікація новинок URBAN у Telegram-канал @urbangrid_ua (з 13.12.2026).

  python3 tools/tg_post.py run [--max N]   — опублікувати нові товари сайту, яких ще не було в каналі
  python3 tools/tg_post.py one <id>        — опублікувати один конкретний товар (навіть якщо вже був)
  python3 tools/tg_post.py preview <id>    — показати текст поста без публікації
  python3 tools/tg_post.py seed            — позначити всі поточні товари як «вже на сайті» (без постів)
  python3 tools/tg_post.py daily [--force] — щоденна порція (10 шт.) товарів, що були на сайті до запуску каналу

Щодня (з 13.12.2026): auto_update.py (launchd кожні 2 год) раз на день між 10:00 і 21:00 публікує 10 товарів
з позначкою 'seed' у tg_posted.json, по черзі з різних категорій, доки весь каталог не опиниться в каналі.

Як працює:
  • викликається сам після успішного «Оновити сайт» (site_sync.py deploy), коли живий сайт уже оновився;
  • новинка = товар, що є в каталозі сайту (не схований) і якого ще немає в tools/data/tg_posted.json;
  • пост як у VEXARO: головне фото, назва, артикул, категорія, розміри, ціна, доставка/оплата, кнопка «Купити на сайті»;
  • за один раз — не більше MAX_PER_RUN постів (щоб не засипати канал), решта піде наступного разу;
  • бот @urbangrid_posting_bot — адміністратор каналу лише з правом публікувати/редагувати/видаляти пости.
  • токен бота — у файлі .secrets/tg_token (у git і на сайт НЕ потрапляє) або в змінній URBAN_TG_TOKEN.
"""
import html, io, json, os, sys, time, urllib.parse, urllib.request, uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'tools', 'data')
STATE = os.path.join(DATA, 'tg_posted.json')
CHANNEL = '@urbangrid_ua'
SITE = 'https://urbangrid.com.ua'
PHONE = '+380974524435'
MAX_PER_RUN = 15
PAUSE = 4  # секунд між постами (ліміти Telegram)


def token():
    t = os.environ.get('URBAN_TG_TOKEN', '').strip()
    for p in (os.path.join(ROOT, '.secrets', 'tg_token'), os.path.expanduser('~/.urban_tg_token')):
        if not t and os.path.exists(p):
            t = open(p, encoding='utf-8').read().strip()
    return t


def load_state():
    if os.path.exists(STATE):
        return json.load(open(STATE, encoding='utf-8'))
    return {'posted': {}}


def save_state(st):
    json.dump(st, open(STATE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def catalog():
    """Свіжий каталог (окремий процес — щоб не брати старі дані з кешу модулів)."""
    import subprocess
    code = ('import json,sys;sys.path.insert(0,"tools");from catalog import P,CATS;'
            'print(json.dumps({"P":[{k:p.get(k) for k in ("id","sku","slug","name","price","cat","sizes","material","fill","season","hidden","brand")} for p in P],'
            '"CATS":{k:v[0] for k,v in CATS.items()}},ensure_ascii=False))')
    out = subprocess.run([sys.executable, '-c', code], cwd=ROOT, capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


TAGS = {'men-jackets': '#куртка #чоловіче', 'leather': '#шкіра #дублянка', 'women': '#жіноче', 'vests': '#жилет',
        'knit': '#костюм #фліс', 'sweaters': '#светр #гольф #кофта', 'pants': '#штани', 'hoodies': '#худі #світшот', 'acc': '#аксесуари'}


def caption(p, cats):
    e = lambda s: html.escape(str(s or ''), quote=False)
    price = f"{p['price']:,}".replace(',', ' ')
    lines = [f"🔥 <b>НОВИНКА! {e(p['name'])}</b>", '']
    lines.append(f"🔹 Артикул: <code>{e(p['sku'])}</code>")
    if cats.get(p['cat']):
        lines.append(f"🔹 Категорія: {e(cats[p['cat']])}")
    if p.get('season') and p['season'] != '—':
        lines.append(f"🔹 Сезон: {e(p['season'])}")
    if p.get('fill') and p['fill'] != '—':
        lines.append(f"🔹 Утеплювач: {e(p['fill'])}")
    if p.get('sizes'):
        lines.append(f"🔹 Розміри в наявності: {e(', '.join(p['sizes']))}")
    lines += ['', f"💵 Ціна: <b>{price} ₴</b>", '',
              '📦 Доставка Новою Поштою по всій Україні',
              '💳 Передоплата 150 грн за доставку, товар оплачуєте при отриманні після огляду та примірки', '',
              f"📩 Замовлення: на сайті або в Telegram / Viber {PHONE}", '',
              f"#urban #новинка #зимовийодяг {TAGS.get(p['cat'], '')}".strip()]
    text = '\n'.join(lines)
    return text[:1020]


def jpeg(pid):
    """Головне фото товару (WebP 1000×1000) → JPEG для Telegram.
    Без Pillow (системний python3 у launchd) — через вбудовану в macOS утиліту sips."""
    path = os.path.join(ROOT, 'assets', 'img', f'w-{pid}-1.webp')
    try:
        from PIL import Image
        im = Image.open(path).convert('RGB')
        buf = io.BytesIO(); im.save(buf, 'JPEG', quality=88); return buf.getvalue()
    except ImportError:
        import subprocess, tempfile
        out = os.path.join(tempfile.mkdtemp(), 'p.jpg')
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '88', path, '--out', out],
                       capture_output=True, check=True)
        return open(out, 'rb').read()


def api(method, fields, files=None):
    url = f'https://api.telegram.org/bot{token()}/{method}'
    if files:
        b = uuid.uuid4().hex
        body = io.BytesIO()
        for k, v in fields.items():
            body.write(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
        for k, (fname, data, ctype) in files.items():
            body.write(f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{fname}"\r\nContent-Type: {ctype}\r\n\r\n'.encode())
            body.write(data); body.write(b'\r\n')
        body.write(f'--{b}--\r\n'.encode())
        req = urllib.request.Request(url, data=body.getvalue(), headers={'Content-Type': f'multipart/form-data; boundary={b}'})
    else:
        req = urllib.request.Request(url, data=urllib.parse.urlencode(fields).encode())
    last = None
    for attempt in range(4):  # короткі обриви звʼязку (Connection reset, тайм-аут) — повторюємо
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as ex:
            try:
                return json.loads(ex.read().decode())
            except Exception:
                return {'ok': False, 'description': f'HTTP {ex.code}'}
        except (urllib.error.URLError, ConnectionError, TimeoutError, OSError) as ex:
            last = ex
            time.sleep(10 * (attempt + 1))
    return {'ok': False, 'description': f'немає звʼязку з Telegram ({last})'}


def post(p, cats):
    kb = {'inline_keyboard': [[{'text': '🛒 Купити на сайті', 'url': f"{SITE}/products/{p['slug']}/"}]]}
    fields = {'chat_id': CHANNEL, 'caption': caption(p, cats), 'parse_mode': 'HTML', 'reply_markup': json.dumps(kb, ensure_ascii=False)}
    res = api('sendPhoto', fields, {'photo': (f"urban-{p['id']}.jpg", jpeg(p['id']), 'image/jpeg')})
    if res.get('error_code') == 429:  # Telegram просить зачекати
        time.sleep(int(res.get('parameters', {}).get('retry_after', 30)) + 1)
        res = api('sendPhoto', fields, {'photo': (f"urban-{p['id']}.jpg", jpeg(p['id']), 'image/jpeg')})
    return res


def run(max_n=MAX_PER_RUN):
    """Повертає список рядків журналу. Помилки не зупиняють деплой сайту."""
    log = []
    if not token():
        return ['Telegram: немає токена бота (.secrets/tg_token) — пости не відправлено']
    data = catalog()
    st = load_state()
    if not st['posted'] and not os.path.exists(STATE):
        return ['Telegram: немає tools/data/tg_posted.json — спершу «tg_post.py seed», щоб не опублікувати весь каталог']
    fresh = [p for p in data['P'] if not p.get('hidden') and str(p['id']) not in st['posted']
             and os.path.exists(os.path.join(ROOT, 'assets', 'img', f"w-{p['id']}-1.webp"))]
    if not fresh:
        return ['Telegram: нових товарів для каналу немає']
    sent = 0
    for p in fresh[:max_n]:
        try:
            res = post(p, data['CATS'])
        except Exception as ex:
            res = {'ok': False, 'description': str(ex)}
        if res.get('ok'):
            st['posted'][str(p['id'])] = {'date': time.strftime('%Y-%m-%d %H:%M'), 'msg': res['result']['message_id']}
            save_state(st); sent += 1
        else:
            log.append(f"Telegram: товар {p['id']} не опубліковано — {res.get('description')}")
            if res.get('error_code') in (401, 403) or 'chat not found' in str(res.get('description', '')).lower():
                break  # бот не має доступу до каналу — далі пробувати марно
        time.sleep(PAUSE)
    log.insert(0, f'Telegram: опубліковано новинок у {CHANNEL}: {sent}' + (f' (ще {len(fresh) - max_n} — наступного разу)' if len(fresh) > max_n else ''))
    return log


DAILY_N = 10
DAILY_HOURS = (10, 21)  # постимо лише вдень за київським часом компʼютера


def daily(n=DAILY_N, force=False):
    """Щоденне наповнення каналу товарами, що вже були на сайті до запуску каналу (позначка 'seed').
    Раз на день, до n постів, по черзі з різних категорій. Викликається з auto_update.py (launchd кожні 2 год)."""
    st = load_state()
    today = time.strftime('%Y-%m-%d')
    if not force:
        if st.get('daily_last') == today:
            return []
        if not (DAILY_HOURS[0] <= int(time.strftime('%H')) < DAILY_HOURS[1]):
            return []
    if not token():
        return ['Telegram: немає токена бота — щоденні пости пропущено']
    done_today = sum(1 for v in st['posted'].values() if v.get('daily') and str(v.get('date', '')).startswith(today))
    n = n - done_today  # якщо порцію перервав збій — добираємо лише решту
    if n <= 0:
        st['daily_last'] = today; save_state(st)
        return []
    data = catalog()
    queue = [p for p in data['P'] if not p.get('hidden') and (st['posted'].get(str(p['id'])) or {}).get('date') == 'seed'
             and os.path.exists(os.path.join(ROOT, 'assets', 'img', f"w-{p['id']}-1.webp"))]
    if not queue:
        st['daily_last'] = today; save_state(st)
        return ['Telegram: усі товари каталогу вже є в каналі']
    by_cat = {}
    for p in queue:
        by_cat.setdefault(p['cat'], []).append(p)
    pick = []
    while len(pick) < n and any(by_cat.values()):
        for c in list(by_cat):
            if by_cat[c] and len(pick) < n:
                pick.append(by_cat[c].pop(0))
    sent, errs = 0, []
    for p in pick:
        try:
            res = post(p, data['CATS'])
        except Exception as ex:
            res = {'ok': False, 'description': str(ex)}
        if res.get('ok'):
            st['posted'][str(p['id'])] = {'date': time.strftime('%Y-%m-%d %H:%M'), 'msg': res['result']['message_id'], 'daily': True}
            sent += 1
        else:
            errs.append(f"{p['id']}: {res.get('description')}")
            if res.get('error_code') in (401, 403):
                break
        save_state(st)
        time.sleep(PAUSE)
    if sent + done_today >= DAILY_N or sent == len(pick):
        st['daily_last'] = today; save_state(st)
    return [f'Telegram: щоденні пости — {sent} з {len(pick)}, у черзі ще {len(queue) - sent}'] + [f'Telegram: помилка {e}' for e in errs]


def seed():
    data = catalog()
    st = load_state()
    for p in data['P']:
        st['posted'].setdefault(str(p['id']), {'date': 'seed', 'msg': None})
    save_state(st)
    return [f"Позначено як уже наявні: {len(st['posted'])} товарів"]


def one(pid):
    data = catalog()
    p = next((x for x in data['P'] if x['id'] == pid), None)
    if not p:
        return [f'Товару {pid} немає в каталозі']
    res = post(p, data['CATS'])
    if res.get('ok'):
        st = load_state(); st['posted'][str(pid)] = {'date': time.strftime('%Y-%m-%d %H:%M'), 'msg': res['result']['message_id']}; save_state(st)
        return [f'Опубліковано: https://t.me/{CHANNEL[1:]}/{res["result"]["message_id"]}']
    return [f"Не опубліковано: {res.get('description')}"]


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(0)
    if a[0] == 'run':
        n = int(a[a.index('--max') + 1]) if '--max' in a else MAX_PER_RUN
        out = run(n)
    elif a[0] == 'daily':
        out = daily(force='--force' in a)
    elif a[0] == 'seed':
        out = seed()
    elif a[0] == 'one':
        out = one(int(a[1]))
    elif a[0] == 'preview':
        d = catalog(); p = next(x for x in d['P'] if x['id'] == int(a[1])); out = [caption(p, d['CATS'])]
    else:
        out = [__doc__]
    print('\n'.join(out))
