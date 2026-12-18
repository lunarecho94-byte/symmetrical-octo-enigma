# -*- coding: utf-8 -*-
"""Автопостинг URBAN у Facebook (сторінка URBAN UA) та Instagram (@urban__ua) — з 14.12.2026.

  python3 tools/meta_post.py check          — перевірити ключ доступу: яка сторінка, який Instagram, чи є права
  python3 tools/meta_post.py tick [--force] — порція за розкладом (викликає auto_update.py кожні 2 год)
  python3 tools/meta_post.py one <id>       — опублікувати конкретний товар зараз (FB + IG)
  python3 tools/meta_post.py preview <id>   — показати тексти постів без публікації

Розклад: 5 постів на день, рівномірно з 09:00 до 22:00 (за часом компʼютера). Кожен запуск догоняє план дня
(наприклад, о 15:00 має бути вже 3 пости), але не більше 2 постів за раз, щоб не засипати стрічку.
Черга: товари сайту (не сховані, з фото), яких ще не було у Facebook/Instagram, по черзі з різних категорій.
Коли весь каталог опубліковано — починає нове коло з тих, що публікувались найдавніше.

Як публікується товар:
  1. Facebook: фото (головне фото товару → JPEG) + текст із ціною, розмірами і посиланням на товар.
  2. Instagram: те саме фото (береться з Facebook — Instagram приймає лише JPEG за посиланням) + текст
     без посилання (в Instagram посилання в тексті не клікаються) — «посилання в профілі».

Ключ доступу Meta (Page access token сторінки URBAN UA з правами pages_manage_posts, pages_read_engagement,
instagram_basic, instagram_content_publish) — файл .secrets/meta_token (у git і на сайт НЕ потрапляє)
або змінна URBAN_META_TOKEN. Файл scratch/meta_token*.txt, якщо зʼявиться, сам переноситься в .secrets.
Стан — tools/data/meta_posted.json (лише на Mac власника, у .gitignore).
"""
import glob, io, json, math, os, sys, time, urllib.parse, urllib.request, uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tg_post  # спільне: каталог і фото товару

ROOT = tg_post.ROOT
STATE = os.path.join(ROOT, 'tools', 'data', 'meta_posted.json')
SECRET = os.path.join(ROOT, '.secrets', 'meta_token')
GRAPH = 'https://graph.facebook.com/v24.0'
SITE = tg_post.SITE
PHONE = tg_post.PHONE
PER_DAY = 5
HOURS = (9, 22)       # вікно публікацій
MAX_PER_TICK = 2


# ---------- ключ ----------
def token():
    for f in sorted(glob.glob(os.path.join(ROOT, 'scratch', 'meta_token*.txt'))):
        t = open(f, encoding='utf-8').read().strip()
        if t:
            os.makedirs(os.path.dirname(SECRET), exist_ok=True)
            with open(SECRET, 'w', encoding='utf-8') as out:
                out.write(t)
            os.chmod(SECRET, 0o600)
        os.remove(f)
    t = os.environ.get('URBAN_META_TOKEN', '').strip()
    if not t and os.path.exists(SECRET):
        t = open(SECRET, encoding='utf-8').read().strip()
    return t


# ---------- Graph API ----------
_PAGE_TOKEN = {}


def api(path, fields=None, files=None, method=None, user=False):
    """user=True — запит від імені системного користувача; інакше — від імені сторінки (ключ сторінки
    береться з me/accounts і живе лише в памʼяті процесу, на диск не пишеться)."""
    fields = dict(fields or {})
    fields['access_token'] = token() if user or not _PAGE_TOKEN.get('t') else _PAGE_TOKEN['t']
    url = f'{GRAPH}/{path}'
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
    elif method == 'GET':
        req = urllib.request.Request(url + '?' + urllib.parse.urlencode(fields))
    else:
        req = urllib.request.Request(url, data=urllib.parse.urlencode(fields).encode())
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return json.load(r)
    except urllib.error.HTTPError as ex:
        try:
            return json.loads(ex.read().decode())
        except Exception:
            return {'error': {'message': f'HTTP {ex.code}'}}
    except Exception as ex:
        return {'error': {'message': str(ex)}}


def err(res):
    e = res.get('error') or {}
    return f"{e.get('message', res)} (код {e.get('code', '?')})"


def accounts(st):
    """ID сторінки й Instagram — з самого ключа (кешуються в стані)."""
    if st.get('page_id') and st.get('ig_id') and _PAGE_TOKEN.get('t'):
        return st['page_id'], st['ig_id']
    acc = api('me/accounts', {'fields': 'id,name,access_token,instagram_business_account{id,username}'}, method='GET', user=True)
    if 'error' in acc:
        raise RuntimeError('ключ Meta не працює: ' + err(acc))
    pages = acc.get('data', [])
    me = next((x for x in pages if 'URBAN' in (x.get('name') or '').upper()), pages[0] if pages else None)
    if not me:
        raise RuntimeError('ключ Meta не має доступу до жодної сторінки')
    _PAGE_TOKEN['t'] = me.get('access_token')
    ig = (me.get('instagram_business_account') or {})
    st.update(page_id=me['id'], page_name=me.get('name'), ig_id=ig.get('id'), ig_name=ig.get('username'))
    if 'posted' in st:  # зберігаємо лише повний стан, а не тимчасовий словник
        save_state(st)
    return st['page_id'], st['ig_id']


# ---------- стан ----------
def load_state():
    st = {}
    if os.path.exists(STATE):
        try:
            st = json.load(open(STATE, encoding='utf-8'))
        except ValueError:
            st = {}
    # неповний або старий файл стану не має ламати автопостинг (так і сталося 14–16.12.2026)
    st.setdefault('posted', {})
    st.setdefault('days', {})
    return st


def save_state(st):
    json.dump(st, open(STATE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


# ---------- тексти ----------
TAGS = {'men-jackets': '#чоловічакуртка #зимовакуртка', 'leather': '#шкірянакуртка #дублянка', 'women': '#жіночийодяг #жіночакуртка',
        'vests': '#жилет #жилетка', 'knit': '#спортивнийкостюм #фліс', 'sweaters': '#светр #гольф #кофта', 'pants': '#утепленіджинси #штани',
        'hoodies': '#худі #світшот', 'acc': '#шапка #аксесуари'}


def body_lines(p, cats):
    price = f"{p['price']:,}".replace(',', ' ')
    lines = [f"🔥 {p['name']}", '']
    if p.get('season') and p['season'] != '—':
        lines.append(f"❄️ Сезон: {p['season']}")
    if p.get('fill') and p['fill'] != '—':
        lines.append(f"🧥 Утеплювач: {p['fill']}")
    if p.get('sizes'):
        lines.append(f"📏 Розміри в наявності: {', '.join(p['sizes'])}")
    lines.append(f"🔹 Артикул: {p['sku']}")
    lines += ['', f"💵 Ціна: {price} грн", '',
              '📦 Доставка Новою Поштою 1–3 дні по всій Україні',
              '💳 Передоплата 150 грн за доставку, товар оплачуєте при отриманні після примірки',
              '🔄 Обмін і повернення 14 днів']
    return lines


def fb_caption(p, cats):
    lines = body_lines(p, cats) + ['', f"🛒 Замовити: {SITE}/products/{p['slug']}/",
                                   f"📩 Telegram / Viber: {PHONE}", '',
                                   f"#urban #зимовийодяг {TAGS.get(p['cat'], '')}".strip()]
    return '\n'.join(lines)


def ig_caption(p, cats):
    lines = body_lines(p, cats) + ['', '🛒 Замовлення — на сайті urbangrid.com.ua (посилання в профілі)',
                                   f"📩 Telegram / Viber: {PHONE}", '',
                                   f"#urban #urbangrid #зимовийодяг #одягукраїна #стильнийодяг {TAGS.get(p['cat'], '')}".strip()]
    return '\n'.join(lines)[:2150]


# ---------- публікація ----------
def post(p, cats, st):
    """FB фото-пост → його JPEG-адреса → Instagram. Повертає (запис, помилки)."""
    page_id, ig_id = accounts(st)
    rec, errs = {'date': time.strftime('%Y-%m-%d %H:%M')}, []
    fb = api(f'{page_id}/photos', {'message': fb_caption(p, cats), 'published': 'true'},
             files={'source': (f"urban-{p['id']}.jpg", tg_post.jpeg(p['id']), 'image/jpeg')})
    if 'error' in fb:
        return None, [f"Facebook: {err(fb)}"]
    rec['fb'] = fb.get('post_id') or fb.get('id')
    if not ig_id:
        return rec, ['Instagram не привʼязаний до сторінки — пост лише у Facebook']
    img = api(fb['id'], {'fields': 'images'}, method='GET')
    src = max(img.get('images', []), key=lambda i: i.get('width', 0), default={}).get('source')
    if not src:
        return rec, ['Instagram: не вдалося взяти фото з Facebook — ' + err(img)]
    c = api(f'{ig_id}/media', {'image_url': src, 'caption': ig_caption(p, cats)})
    if 'error' in c:
        return rec, ['Instagram: ' + err(c)]
    for _ in range(20):  # Instagram обробляє фото кілька секунд
        s = api(c['id'], {'fields': 'status_code'}, method='GET')
        if s.get('status_code') == 'FINISHED':
            break
        if s.get('status_code') == 'ERROR':
            return rec, ['Instagram: фото не прийняте']
        time.sleep(3)
    pub = api(f'{ig_id}/media_publish', {'creation_id': c['id']})
    if 'error' in pub:
        return rec, ['Instagram: ' + err(pub)]
    rec['ig'] = pub.get('id')
    return rec, errs


def queue(data, st):
    items = [p for p in data['P'] if not p.get('hidden')
             and os.path.exists(os.path.join(ROOT, 'assets', 'img', f"w-{p['id']}-1.webp"))]
    fresh = [p for p in items if str(p['id']) not in st['posted']]
    if not fresh:  # усе вже було — нове коло, найдавніші першими
        fresh = sorted(items, key=lambda p: st['posted'][str(p['id'])].get('date', ''))
        return fresh
    by_cat, out = {}, []
    for p in fresh:
        by_cat.setdefault(p['cat'], []).append(p)
    last = st.get('last_cat')
    cats = sorted(by_cat, key=lambda c: c == last)  # не дві однакові категорії поспіль
    while any(by_cat.values()):
        for c in cats:
            if by_cat[c]:
                out.append(by_cat[c].pop(0))
    return out


def planned_by_now():
    h = int(time.strftime('%H')) + int(time.strftime('%M')) / 60
    if h < HOURS[0]:
        return 0
    frac = min(1, (h - HOURS[0]) / (HOURS[1] - HOURS[0]))
    return min(PER_DAY, max(1, math.ceil(frac * PER_DAY)))


def tick(force=False):
    if not token():
        return ['Meta: немає ключа доступу (.secrets/meta_token) — пости у Facebook/Instagram не публікуються']
    st = load_state()
    today = time.strftime('%Y-%m-%d')
    done = st['days'].get(today, 0)
    need = (1 if force else planned_by_now() - done)
    if not force and int(time.strftime('%H')) >= HOURS[1]:
        need = 0
    need = min(need, MAX_PER_TICK, PER_DAY - done if not force else 1)
    if need <= 0:
        return []
    data = tg_post.catalog()
    log, sent = [], 0
    for p in queue(data, st)[:need]:
        try:
            rec, errs = post(p, data['CATS'], st)
        except RuntimeError as e:
            return [f'Meta: {e}']
        log += [f"Meta: товар {p['id']} — {e}" for e in errs]
        if rec:
            st['posted'][str(p['id'])] = rec
            st['last_cat'] = p['cat']
            st['days'][today] = st['days'].get(today, 0) + 1
            st['days'] = dict(sorted(st['days'].items())[-30:])
            save_state(st); sent += 1
        else:
            break  # Facebook не прийняв — далі пробувати цього разу марно
        time.sleep(5)
    return [f"Meta: опубліковано {sent} (сьогодні {st['days'].get(today, 0)} з {PER_DAY})"] + log


def check():
    if not token():
        return ['Немає ключа доступу Meta (.secrets/meta_token)']
    st = load_state(); st.pop('page_id', None); st.pop('ig_id', None)
    try:
        accounts(st)
    except RuntimeError as e:
        return [str(e)]
    perms = api('me/permissions', method='GET', user=True)
    granted = [x['permission'] for x in perms.get('data', []) if x.get('status') == 'granted']
    out = [f"Сторінка: {st.get('page_name')} ({st['page_id']})",
           f"Instagram: @{st.get('ig_name')} ({st.get('ig_id')})" if st.get('ig_id') else 'Instagram: не привʼязаний']
    if granted:
        out.append('Права: ' + ', '.join(granted))
    return out


def one(pid):
    data = tg_post.catalog()
    p = next((x for x in data['P'] if x['id'] == pid), None)
    if not p:
        return [f'Товару {pid} немає в каталозі']
    st = load_state()
    rec, errs = post(p, data['CATS'], st)
    if rec:
        st['posted'][str(pid)] = rec
        today = time.strftime('%Y-%m-%d'); st['days'][today] = st['days'].get(today, 0) + 1
        save_state(st)
        return [f"Опубліковано: Facebook {rec.get('fb')}, Instagram {rec.get('ig', '—')}"] + errs
    return ['Не опубліковано'] + errs


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(0)
    if a[0] == 'tick':
        out = tick(force='--force' in a)
    elif a[0] == 'check':
        out = check()
    elif a[0] == 'one':
        out = one(int(a[1]))
    elif a[0] == 'preview':
        d = tg_post.catalog(); p = next(x for x in d['P'] if x['id'] == int(a[1]))
        out = ['— Facebook —', fb_caption(p, d['CATS']), '', '— Instagram —', ig_caption(p, d['CATS'])]
    else:
        out = [__doc__]
    print('\n'.join(out))
