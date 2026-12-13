# -*- coding: utf-8 -*-
"""Швидка синхронізація залишків і цін товарів сайту з MyDrop (без завантаження файлів).

  python3 tools/stock_sync.py pairs > pairs.json      — список [id товару, id постачальника] для браузера
  у кабінеті MyDrop (вкладка https://backend.mydrop.com.ua/...) виконати URBAN_STOCK(<pairs>) з tools/mydrop_export.js
  → рядки «id:A?:дроп:розмір,розмір,...» зберегти у файл
  python3 tools/stock_sync.py apply stock.txt         — оновлює tools/data/stock.json; друкує, що змінилось;
                                                        код виходу 0 — є зміни, 3 — змін немає.
Далі збірка: python3 tools/build.py hn20261017-vXX (catalog.py сам ховає відсутні та товари з < min_sizes розмірів).
"""
import datetime, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import urban

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ST = os.path.join(ROOT, 'tools', 'data', 'stock.json')
JUNK = re.compile(r'брак|уцін|нюанс|sempl|семпл', re.I)
ONE = re.compile(r'^(сірий|червоний|чорний|білий|синій|бежевий|зелений|рожевий)$|standa?rt|one ?size|універсал', re.I)

def pairs():
    from catalog import P
    db = json.load(open(os.path.join(ROOT, 'tools', 'data', 'mydrop_db.json'), encoding='utf-8'))['items']
    print(json.dumps([[p['id'], db.get(str(p['id']), {}).get('vid') or 2473] for p in P], separators=(',', ':')))

def parse_sizes(sz):
    out = []
    for s in sz.split(','):
        s = s.strip()
        if not s or JUNK.search(s): continue
        if ONE.search(s): s = 'Універсальний'
        else: s = re.sub(r'\s*\(.*?\)', '', s)
        c = urban.clean_size(s)
        if re.match(r'^[SMLX]+ \d+$', c, re.I): c = c.split()[0]
        c = urban.norm_size(c) or c
        if c and c not in out: out.append(c)
    return out

def apply(path):
    st = json.load(open(ST, encoding='utf-8'))
    changed = []
    for line in open(path, encoding='utf-8').read().strip().split('\n'):
        if ':' not in line: continue
        pid, aw, drop, sz = (line.split(':', 3) + ['', '', ''])[:4]
        new = {'in_stock': False, 'sizes': [], 'drop': None} if sz == 'GONE' else None
        if new is None:
            sizes = parse_sizes(sz)
            new = {'in_stock': bool(sizes), 'sizes': sizes, 'drop': float(drop) if re.match(r'^\d+(\.\d+)?$', drop or '') else None}
        old = st['items'].get(pid)
        if old != new:
            changed.append(pid)
            st['items'][pid] = new
    if changed:
        st['updated'] = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
        json.dump(st, open(ST, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'Змінилось товарів: {len(changed)}')
    sys.exit(0 if changed else 3)

if __name__ == '__main__':
    if sys.argv[1:2] == ['pairs']: pairs()
    elif sys.argv[1:2] == ['apply']: apply(sys.argv[2])
    else: print(__doc__)
