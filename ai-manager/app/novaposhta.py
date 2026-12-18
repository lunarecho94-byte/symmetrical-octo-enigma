"""Нова Пошта: перевірка міста й відділення (як у формі сайту — лише відділення, без поштоматів) і відстеження ТТН.
Створювати накладні сайт не вміє (їх створює постачальник MyDrop), тож ТТН вносить менеджер у панелі."""
import re

from . import db, http
from .config import C


def _np(model, method, props):
    r = http.post(C.NP_API, {'apiKey': C.NP_API_KEY, 'modelName': model, 'calledMethod': method, 'methodProperties': props}, timeout=20)
    if not r.get('success'):
        raise RuntimeError('; '.join(r.get('errors') or ['помилка Нової Пошти']))
    return r.get('data') or []


def find_cities(name, limit=8):
    data = _np('Address', 'getCities', {'FindByString': name.strip(), 'Limit': str(limit)})
    return [{'ref': c['Ref'], 'name': c.get('Description'), 'area': c.get('AreaDescription')} for c in data]


def _city_name(s):
    s = re.sub(r'^\s*(м\.|місто|г\.|город|с\.|смт|село)\s*', '', str(s or ''), flags=re.I)
    return s.split(',')[0].strip()


def find_warehouses(city_ref, query='', limit=20):
    props = {'CityRef': city_ref, 'Limit': '200'}
    if query:
        props['FindByString'] = query
    data = _np('AddressGeneral', 'getWarehouses', props)
    out = [w for w in data if (w.get('CategoryOfWarehouse') in (None, '', 'Branch')) and not re.search(r'поштомат|почтомат', w.get('Description', ''), re.I)]
    return [{'name': w['Description'], 'number': w.get('Number')} for w in out[:limit]]


def validate(city, warehouse=None):
    try:
        cities = find_cities(_city_name(city))
    except Exception as e:
        db.log_error('novaposhta', str(e))
        return {'ok': None, 'note': f'Нова Пошта зараз не відповідає — перевірку пропущено ({e})', 'city': city, 'warehouse': warehouse}
    if not cities:
        return {'ok': False, 'error': f'місто «{city}» не знайдено в Новій Пошті'}
    want = _city_name(city).lower()
    exact = [c for c in cities if (c['name'] or '').lower() == want]
    if len(exact) != 1 and len(cities) > 1 and not warehouse:
        if not exact:
            return {'ok': False, 'error': 'уточніть місто', 'suggestions': [f"{c['name']} ({c['area']} обл.)" for c in cities[:6]]}
    c = (exact or cities)[0]
    city_full = f"{c['name']} ({c['area']} обл.)" if c.get('area') else c['name']
    if not warehouse:
        return {'ok': True, 'city': city_full}
    num = re.search(r'№?\s*(\d{1,5})', str(warehouse))
    try:
        whs = find_warehouses(c['ref'])
    except Exception as e:
        db.log_error('novaposhta', str(e))
        return {'ok': None, 'note': 'Нова Пошта зараз не відповідає', 'city': city_full, 'warehouse': warehouse}
    if re.search(r'поштомат|почтомат', str(warehouse), re.I):
        return {'ok': False, 'error': 'ми доставляємо лише у відділення, не в поштомати'}
    match = [w for w in whs if num and str(w['number']) == num.group(1)] or \
            [w for w in whs if str(warehouse).lower() in w['name'].lower()]
    if len(match) == 1:
        return {'ok': True, 'city': city_full, 'warehouse': match[0]['name']}
    return {'ok': False, 'error': 'відділення не знайдено, уточніть номер', 'suggestions': [w['name'] for w in (match or whs)[:8]]}


DELIVERED_CODES = {'9', '10', '11'}
RETURN_CODES = {'102', '103', '108'}


def track(ttn, phone=None):
    data = _np('TrackingDocument', 'getStatusDocuments', {'Documents': [{'DocumentNumber': ttn, 'Phone': phone or ''}]})
    if not data:
        return None
    d = data[0]
    return {'code': str(d.get('StatusCode')), 'status': d.get('Status'), 'warehouse': d.get('WarehouseRecipient'),
            'scheduled': d.get('ScheduledDeliveryDate')}
