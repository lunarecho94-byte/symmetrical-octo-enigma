"""Каталог магазину — справжні дані сайту.
Джерело: /assets/products.js живого сайту (його генерує tools/build.py, залишки оновлюються кожні 30 хв).
У products.js лише товари в наявності; sizes — розміри, які є у постачальника зараз."""
import json
import os
import re
import threading
import time

from . import db, http
from .config import C

_lock = threading.Lock()
_state = {'products': [], 'cats': {}, 'pay': {}, 'loaded_at': 0, 'error': None}


def _extract(s, name, opener):
    i = s.find(f'window.{name}')
    if i < 0:
        return None
    j = s.index(opener, i)
    depth, k, ins, esc = 0, j, False, False
    close = ']' if opener == '[' else '}'
    while k < len(s):
        ch = s[k]
        if ins:
            if esc:
                esc = False
            elif ch == '\\':
                esc = True
            elif ch == '"':
                ins = False
        else:
            if ch == '"':
                ins = True
            elif ch == opener:
                depth += 1
            elif ch == close:
                depth -= 1
                if depth == 0:
                    return json.loads(s[j:k + 1])
        k += 1
    return None


def parse(text):
    products = _extract(text, 'PRODUCTS', '[') or []
    cats = _extract(text, 'CATEGORIES', '{') or {}
    pay = _extract(text, 'URBAN_PAY', '{') or {}
    return products, cats, pay


def refresh(force=False):
    with _lock:
        if not force and time.time() - _state['loaded_at'] < C.CATALOG_REFRESH_SEC and _state['products']:
            return True
    try:
        src = os.environ.get('CATALOG_FILE')
        if src:
            text = open(src, encoding='utf-8').read()
        else:
            text = http.get(f'{C.SITE_URL}/assets/products.js?ai={int(time.time())}', raw=True, timeout=30).decode('utf-8')
        products, cats, pay = parse(text)
        if not products:
            raise ValueError('у products.js не знайдено товарів')
        with _lock:
            _state.update(products=products, cats=cats, pay=pay, loaded_at=time.time(), error=None)
        return True
    except Exception as e:
        with _lock:
            _state['error'] = str(e)
        db.log_error('catalog', f'не вдалося завантажити каталог: {e}')
        return False


def products():
    refresh()
    return _state['products']


def categories():
    refresh()
    return _state['cats']


def status():
    return {'count': len(_state['products']), 'loaded_at': int(_state['loaded_at']), 'error': _state['error']}


_ALIASES = {
    'куртк': ['куртк', 'пуховик', 'парк'], 'пуховик': ['пуховик', 'куртк'], 'штан': ['штан', 'брюк', 'джинс'],
    'брюк': ['штан', 'брюк'], 'худі': ['худі', 'худи', 'толстовк', 'світшот', 'свитшот'], 'худи': ['худі', 'худи', 'толстовк'],
    'кофт': ['кофт', 'светр', 'свитер', 'гольф'], 'светр': ['светр', 'свитер', 'кофт'], 'свитер': ['светр', 'свитер'],
    'костюм': ['костюм'], 'жилет': ['жилет', 'безрукавк'], 'дублянк': ['дублянк', 'дубленк', 'шкір', 'кож'],
    'дубленк': ['дублянк', 'дубленк'], 'шкір': ['шкір', 'кож'], 'кож': ['шкір', 'кож'], 'шапк': ['шапк'],
    'жін': ['жін', 'жен'], 'жен': ['жін', 'жен'], 'чолов': ['чолов', 'муж'], 'муж': ['чолов', 'муж'],
}


def _norm(s):
    s = str(s or '').lower().replace('ё', 'е').replace('ʼ', "'").replace('’', "'")
    return re.sub(r'\s+', ' ', s)


def _hay(p):
    return _norm(' '.join([p.get('name', ''), p.get('short', ''), p.get('badge', '') or '', _state['cats'].get(p.get('cat'), ''),
                           p.get('cat', ''), str(p.get('sku', '')), str(p.get('art', '')), p.get('slug', '')]))


def norm_size(s):
    s = _norm(s).upper().replace(' ', '')
    return {'XXL': '2XL', 'XXXL': '3XL', 'XXXXL': '4XL', '2X': '2XL', '3X': '3XL'}.get(s, s)


def find(ref):
    """Товар за slug, артикулом (art), sku або точною назвою."""
    if not ref:
        return None
    r = _norm(ref).strip().strip('/')
    if '/products/' in r:
        r = r.split('/products/')[-1].strip('/')
    for p in products():
        if r in (_norm(p.get('slug')), _norm(p.get('art')), _norm(p.get('sku')), _norm(p.get('name'))):
            return p
    return None


def has_size(p, size):
    want = norm_size(size)
    return any(norm_size(s) == want for s in p.get('sizes') or [])


def search(query='', category=None, size=None, max_price=None, min_price=None, limit=8):
    terms = [t for t in re.split(r'[\s,]+', _norm(query)) if len(t) >= 2]
    out = []
    for p in products():
        if category and category not in (p.get('cat'), _state['cats'].get(p.get('cat'))):
            continue
        if size and not has_size(p, size):
            continue
        if max_price and p.get('price', 0) > float(max_price):
            continue
        if min_price and p.get('price', 0) < float(min_price):
            continue
        h = _hay(p)
        score = 0
        for t in terms:
            variants = next((v for k, v in _ALIASES.items() if t.startswith(k)), [t[:max(3, len(t) - 2)]])
            if any(v in h for v in variants):
                score += 1
        if terms and score == 0:
            continue
        out.append((score, 1 if p.get('isNew') else 0, p))
    out.sort(key=lambda x: (-x[0], -x[1]))
    return [brief(p) for _, _, p in out[:max(1, min(int(limit or 8), 15))]]


def brief(p):
    return {'name': p.get('name'), 'article': p.get('art') or p.get('sku'), 'slug': p.get('slug'),
            'price_uah': p.get('price'), 'old_price_uah': p.get('oldPrice'),
            'category': _state['cats'].get(p.get('cat'), p.get('cat')), 'sizes_in_stock': p.get('sizes') or [],
            'url': C.SITE_URL + (p.get('url') or f"/products/{p.get('slug')}/")}


def details(p):
    d = brief(p)
    d.update({'short': p.get('short'), 'badge': p.get('badge'), 'seasons': p.get('seasons'),
              'image': C.SITE_URL + p['image'] if p.get('image') else None,
              'brand': p.get('brandName') or None,
              'note': 'Брендові речі без підтвердження оригінальності не називати оригіналом.'})
    return d
