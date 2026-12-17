#!/bin/bash
# URBAN: повернути новий каталог (1719 товарів) поверх свіжої версії з GitHub. У живий сайт НЕ пушить.
set -e
cd ~/urbangrid-site

echo "== 1. Стан репозиторію"
git status --short | grep -v '^??' | head -10 || true
echo "Незакомічених нових файлів (фото, сторінки): $(git status --short | grep -c '^??')"

echo "== 2. Шукаю новий каталог у git stash"
FOUND=""
for i in $(git stash list | sed -n 's/^stash@{\([0-9]*\)}.*/\1/p'); do
  N=$(git show "stash@{$i}:tools/data/imported.json" 2>/dev/null | python3 -c "import sys,json;print(len(json.load(sys.stdin)['products']))" 2>/dev/null || echo 0)
  echo "stash@{$i}: товарів $N"
  if [ "$N" = "1719" ]; then FOUND=$i; break; fi
done
if [ -z "$FOUND" ]; then echo "НЕ ЗНАЙДЕНО каталог 1719 у stash. Зупиняюсь, нічого не змінено."; exit 1
fi
git show "stash@{$FOUND}:tools/data/imported.json" > tools/data/imported.json
echo "Каталог із stash@{$FOUND} повернуто в tools/data/imported.json"

echo "== 3. Збірка"
CUR=$(grep -o 'hn20261017-v[0-9]*' index.html | head -1 | sed 's/.*-v//')
NEW=$((CUR+1))
echo "Версія кешу: hn20261017-v$NEW"
python3 tools/build.py hn20261017-v$NEW

echo "== 4. Локальна перевірка"
PORT=8766
python3 -m http.server $PORT >/dev/null 2>&1 &
SRV=$!
sleep 2
python3 - <<PY || FAIL=1
import json, re, sys, os, urllib.request
B='http://127.0.0.1:$PORT'
def get(u):
    r=urllib.request.urlopen(B+u,timeout=20); return r.status, r.read().decode('utf-8','ignore')
ok=True
def chk(n,c):
    global ok; print(('OK   ' if c else 'FAIL ')+n); ok=ok and c
st,_=get('/'); chk('головна 200', st==200)
st,js=get('/assets/products.js')
n=len(re.findall(r'"slug"\s*:',js)); print('Товарів у products.js:',n)
chk('товарів 1600-1750', 1600<=n<=1750)
chk('артикул MSVZ230BL48 один раз', js.count('MSVZ230BL48')==1)
prods=json.load(open('tools/data/imported.json',encoding='utf-8'))['products']
p=prods[0]; st,ph=get('/products/%s/'%p['slug']); chk('сторінка товару', st==200 and p['sku'] in ph)
miss=sum(1 for q in prods[::25] if not os.path.exists('assets/img/w-%s-1.webp'%q['id']))
chk('фото на місці (вибірка)', miss==0)
print('ПІДСУМОК:','ВСЕ ДОБРЕ' if ok else 'Є ПОМИЛКИ'); sys.exit(0 if ok else 1)
PY
kill $SRV 2>/dev/null || true
[ -n "$FAIL" ] && { echo "Перевірка НЕ пройдена. Нічого не задеплоєно."; exit 1; }
echo "Усе добре локально. Скажіть мені 'деплой'."
