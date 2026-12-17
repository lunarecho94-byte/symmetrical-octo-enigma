#!/bin/bash
# URBAN: прибрати службові пометки конфлікту git зі сторінок сайту й пересібрати. У живий сайт НЕ пушить.
set -e
cd ~/urbangrid-site
BASE=e8e3e36
git cat-file -e $BASE^{commit} || { echo "Немає коміту $BASE у цьому репозиторії. Зупиняюсь."; exit 1; }

echo "== 1. Чисті файли з останнього робочого стану ($BASE)"
git checkout $BASE -- index.html assets/shop.js assets/site.css tools/layout.py brands/
git reset -q || true

echo "== 2. Збірка"
CUR=$(grep -o 'hn20261017-v[0-9]*' index.html | head -1 | sed 's/.*-v//')
NEW=$((CUR+1))
echo "Версія кешу: hn20261017-v$NEW"
python3 tools/build.py hn20261017-v$NEW

echo "== 3. Перевірка"
BAD=$(grep -rlE '^(<<<<<<<|=======|>>>>>>>)' --include=*.html --include=*.js --include=*.css --include=*.py --include=*.xml . 2>/dev/null | grep -v '^./.git' | grep -v '^./scratch' | wc -l | tr -d ' ')
echo "Файлів із пометками конфлікту: $BAD"
JSOK=1
if command -v node >/dev/null; then
  for f in assets/shop.js assets/product.js assets/size.js assets/products.js; do
    [ -f $f ] && { node --check $f 2>/dev/null && echo "OK   $f" || { echo "FAIL $f"; JSOK=0; }; }
  done
fi
N=$(grep -o '"slug"' assets/products.js | wc -l | tr -d ' ')
echo "Товарів у products.js: $N"
if [ "$BAD" != "0" ] || [ "$JSOK" != "1" ] || [ "$N" -lt 1600 ]; then
  echo "ПЕРЕВІРКА НЕ ПРОЙДЕНА. Нічого не задеплоєно."; exit 1
fi
echo "Усе добре локально. Скажіть мені 'деплой'."
