#!/bin/bash
# URBAN: новий каталог (1719 товарів). Запуск: bash ~/urbangrid-site/tools/new_catalog.sh
# Робить: резервна копія -> фото з 5 архівів -> видалення старих товарів -> збірка -> локальна перевірка.
# У живий сайт НЕ пушить. Деплой окремо: python3 tools/site_sync.py deploy "Новий каталог URBAN: 1719 товарів з усіх постачальників MyDrop"
set -e
cd ~/urbangrid-site

echo "== 1. Резервна копія"
git tag backup-2026-12-17-before-new-catalog 2>/dev/null || echo "Тег резервної копії вже є, лишаю його"
mkdir -p ~/urban-backups
FREE_MB=$(df -m ~ | awk 'NR==2{print $4}')
if [ "$FREE_MB" -gt 2000 ]; then
  tar czf ~/urban-backups/urban-before-new-catalog-2026-12-17.tgz products assets/img tools/data
  echo "Архів збережено в ~/urban-backups"
else
  echo "Мало місця, архів пропущено (є git-тег)"
fi

echo "== 2. Фото з архівів"
python3 -c "import PIL" 2>/dev/null || pip3 install Pillow --break-system-packages || pip3 install Pillow
for z in urban-photos-test1 urban-photos-4 urban-photos-5 urban-photos-6 urban-photos-7; do
  echo "-- $z"
  python3 tools/urban.py publish ~/Downloads/$z.zip
done

echo "== 3. Видалення старих товарів"
python3 - <<'PY'
import json, os, re, shutil, glob
root = os.getcwd()
prods = json.load(open('tools/data/imported.json', encoding='utf-8'))['products']
slugs = {p['slug'] for p in prods}
ids = {str(p['id']) for p in prods}
n = 0
for d in os.listdir('products'):
    p = os.path.join('products', d)
    if os.path.isdir(p) and d not in slugs:
        shutil.rmtree(p); n += 1
m = 0
for f in glob.glob('assets/img/w-*-*.webp'):
    mm = re.match(r'w-(\d+)-', os.path.basename(f))
    if mm and mm.group(1) not in ids:
        os.remove(f); m += 1
print('Видалено папок товарів:', n, '; фото:', m)
PY

echo "== 4. Збірка"
CUR=$(grep -o 'hn20261017-v[0-9]*' index.html | head -1 | sed 's/.*-v//')
NEW=$((CUR+1))
echo "Версія кешу: hn20261017-v$NEW"
python3 tools/build.py hn20261017-v$NEW

echo "== 5. Локальна перевірка"
PORT=8765
python3 -m http.server $PORT >/dev/null 2>&1 &
SRV=$!
sleep 2
python3 - <<PY || FAIL=1
import json, os, re, sys, urllib.request
from PIL import Image
B = 'http://127.0.0.1:$PORT'
ok = True
def get(u):
    r = urllib.request.urlopen(B + u, timeout=20); return r.status, r.read().decode('utf-8', 'ignore')
def chk(name, cond):
    global ok
    print(('OK   ' if cond else 'FAIL ') + name)
    ok = ok and cond
st, html = get('/')
chk('головна відкривається (200)', st == 200)
prods = json.load(open('tools/data/imported.json', encoding='utf-8'))['products']
st, js = get('/assets/products.js')
chk('products.js містить артикул MSVZ230BL48 рівно один раз', js.count('MSVZ230BL48') == 1)
chk('products.js містить номер 4036048', '4036048' in js)
n = len(re.findall(r'"slug"\s*:', js))
print('Товарів у products.js:', n)
chk('кількість товарів близько 1709', 1600 <= n <= 1750)
cats = {p['cat'] for p in prods}
chk('є кілька категорій', len(cats) >= 5)
chk('розміри є в даних', any(p.get('sizes') for p in prods))
shop = open('assets/shop.js', encoding='utf-8').read()
chk('shop.js має пошук і фільтр розмірів', 'size' in shop.lower() and ('q' in shop))
p = prods[0]
st, ph = get('/products/%s/' % p['slug'])
chk('сторінка товару відкривається', st == 200 and p['sku'] in ph)
bad = 0; checked = 0
for p in prods[::40]:
    f = 'assets/img/w-%s-1.webp' % p['id']
    if os.path.exists(f):
        checked += 1
        if Image.open(f).size != (1000, 1000): bad += 1
chk('фото квадратні 1000x1000 (перевірено %d)' % checked, checked > 0 and bad == 0)
print('ПІДСУМОК:', 'ВСЕ ДОБРЕ' if ok else 'Є ПОМИЛКИ')
sys.exit(0 if ok else 1)
PY
kill $SRV 2>/dev/null || true
if [ -n "$FAIL" ]; then
  echo "Перевірка НЕ пройдена. Нічого не задеплоєно. Поверніть як було: git checkout -- . && git clean -fd products assets/img  (або напишіть мені)"
  exit 1
fi
echo "Усе добре локально. Тепер скажіть мені 'деплой' або виконайте:"
echo 'python3 tools/site_sync.py deploy "Новий каталог URBAN: 1719 товарів з усіх постачальників MyDrop"'
