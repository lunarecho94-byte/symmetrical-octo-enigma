"""Наскрізна перевірка AI-менеджера на справжньому коді з підставними серверами Telegram / Claude / Monobank / Нової Пошти.
Підставні сервери лише відповідають як справжні API — нічого реально не надсилається.
Запуск: python3 tests/test_flow.py"""
import hashlib
import hmac
import json
import os
import sys
import tempfile
import threading
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.dirname(ROOT)
sys.path.insert(0, ROOT)

CALLS = []
CLAUDE_SCRIPT = []
MONO_ITEMS = []
NP_TRACK = {'code': '5', 'status': 'Прямує до міста'}


class Fake(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, obj):
        b = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        CALLS.append(('GET', self.path, None))
        if self.path.startswith('/personal/client-info'):
            return self._send(200, {'jars': [{'id': 'JAR1', 'sendId': 'jar/TESTJAR', 'title': 'URBAN'}]})
        if self.path.startswith('/personal/statement/JAR1/'):
            return self._send(200, MONO_ITEMS)
        return self._send(404, {})

    def do_POST(self):
        n = int(self.headers.get('Content-Length') or 0)
        body = json.loads(self.rfile.read(n) or b'{}')
        CALLS.append(('POST', self.path, body))
        if self.path.startswith('/bot'):
            if str(body.get('chat_id')) == '666':
                return self._send(403, {'ok': False, 'description': 'Forbidden: bot was blocked by the user'})
            return self._send(200, {'ok': True, 'result': {'message_id': len(CALLS), 'username': 'urban_manager_bot'}})
        if self.path == '/v1/messages':
            assert self.headers.get('x-api-key') == 'sk-test'
            return self._send(200, CLAUDE_SCRIPT.pop(0) if CLAUDE_SCRIPT else {'stop_reason': 'end_turn', 'content': [{'type': 'text', 'text': 'Добре!'}]})
        if self.path == '/np':
            m = body.get('calledMethod')
            if m == 'getCities':
                return self._send(200, {'success': True, 'data': [{'Ref': 'KYIV', 'Description': 'Київ', 'AreaDescription': 'Київська'}]})
            if m == 'getWarehouses':
                return self._send(200, {'success': True, 'data': [
                    {'Description': 'Відділення №5: вул. Хрещатик, 1', 'Number': '5', 'CategoryOfWarehouse': 'Branch'},
                    {'Description': 'Поштомат №777', 'Number': '777', 'CategoryOfWarehouse': 'Postomat'}]})
            if m == 'getStatusDocuments':
                return self._send(200, {'success': True, 'data': [{'StatusCode': NP_TRACK['code'], 'Status': NP_TRACK['status']}]})
        return self._send(404, {})


fake = ThreadingHTTPServer(('127.0.0.1', 0), Fake)
threading.Thread(target=fake.serve_forever, daemon=True).start()
F = f'http://127.0.0.1:{fake.server_address[1]}'

tmp = tempfile.mkdtemp()
os.environ.update({
    'DB_PATH': os.path.join(tmp, 't.sqlite3'), 'WORKERS': '0', 'PORT': '0', 'PUBLIC_URL': 'https://ai.example',
    'CATALOG_FILE': os.path.join(SITE, 'assets', 'products.js'), 'SITE_URL': 'https://urbangrid.com.ua',
    'ADMIN_PASSWORD': 'pw-test', 'ADMIN_SECRET': 'sec',
    'TELEGRAM_BOT_TOKEN': 'TG', 'TELEGRAM_BOT_USERNAME': 'urban_manager_bot', 'TELEGRAM_WEBHOOK_SECRET': 'whsec', 'TELEGRAM_API': F,
    'OWNER_TG_BOT_TOKEN': 'OWN', 'OWNER_TG_CHAT_ID': '111',
    'ANTHROPIC_API_KEY': 'sk-test', 'ANTHROPIC_BASE': F, 'ANTHROPIC_MODEL': 'claude-sonnet-5-5',
    'MONO_TOKEN': 'mono', 'MONO_API': F, 'MONO_JAR_URL': 'https://send.monobank.ua/jar/TESTJAR', 'MONO_WEBHOOK_SECRET': 'monosec',
    'NP_API': F + '/np', 'VIBER_ENABLED': '0', 'VIBER_AUTH_TOKEN': 'vtok', 'VIBER_API': F,
    'QUIET_FROM': '24', 'QUIET_TO': '0',
})

from app import bot, catalog, db, orders, outbox, payments, scheduler, server  # noqa: E402
from app.config import C  # noqa: E402

db.init()
srv = ThreadingHTTPServer(('127.0.0.1', 0), server.H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
S = f'http://127.0.0.1:{srv.server_address[1]}'
OK = []


def check(cond, name):
    if not cond:
        raise AssertionError('НЕ ПРОЙШЛО: ' + name)
    OK.append(name)
    print('  ✓', name)


def http(method, path, body=None, headers=None, raw=None):
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    req = urllib.request.Request(S + path, data=data, method=method, headers={'Content-Type': 'application/json', **(headers or {})})
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, json.loads(r.read() or b'{}'), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b'{}'), dict(e.headers)


def drain():
    """Обробити вхідні події й чергу відправки (як фонові потоки на сервері)."""
    for _ in range(5):
        while not server.INBOX.empty():
            bot.handle(server.INBOX.get())
        outbox.process_once(100)


def sent(chat=None, contains=None, since=0):
    out = []
    for m, p, b in CALLS[since:]:
        if m == 'POST' and p.endswith('/sendMessage') and (chat is None or str(b.get('chat_id')) == str(chat)):
            if contains is None or contains in b.get('text', ''):
                out.append(b)
    return out


ADM = {'Authorization': 'Bearer pw-test'}
upd_id = [1000]


def tg(update, secret='whsec'):
    upd_id[0] += 1
    update.setdefault('update_id', upd_id[0])
    return http('POST', '/api/telegram/webhook', update, {'X-Telegram-Bot-Api-Secret-Token': secret})


def tg_text(chat, text, name='Анатолій'):
    return tg({'message': {'message_id': 1, 'chat': {'id': chat, 'type': 'private'}, 'from': {'id': chat, 'first_name': name}, 'text': text}})


def tg_btn(chat, data):
    return tg({'callback_query': {'id': 'cb', 'from': {'id': chat, 'first_name': 'А'}, 'data': data,
                                  'message': {'message_id': 9, 'chat': {'id': chat, 'type': 'private'}}}})


catalog.refresh(True)
P = catalog.products()
prod = next(p for p in P if len(p.get('sizes') or []) >= 3)
prod2 = next(p for p in P if p['slug'] != prod['slug'] and len(p.get('sizes') or []) >= 2)
print(f'Каталог: {len(P)} товарів; тестовий товар: {prod["name"]} ({prod["sizes"]})')


def site_order(oid, phone='+380990316721', size=None, extra=None):
    d = {'order_id': oid, 'name': 'Анатолій Петренко', 'phone': phone, 'city': 'Київ', 'warehouse': 'Відділення №5: вул. Хрещатик, 1',
         'items': [{'slug': prod['slug'], 'name': prod['name'], 'article': prod.get('art'), 'size': size or prod['sizes'][0], 'qty': 1, 'price': prod['price']}],
         'utm': 'utm_source: facebook', 'page': 'https://urbangrid.com.ua/'}
    d.update(extra or {})
    return http('POST', '/api/ai/process-order', d)


print('\n1. Замовлення з сайту')
st, r, h = site_order('UG-100001')
check(st == 200 and r['status'] == 'WAITING_CHANNEL_LINK', 'нове замовлення зареєстровано, клієнт ще без месенджера')
check(r['links'].get('telegram', '').startswith('https://t.me/urban_manager_bot?start='), 'сайт отримує посилання на Telegram-бота з одноразовим кодом')
check('viber' not in r['links'], 'Viber вимкнено — посилання на нього немає')
check(h.get('Access-Control-Allow-Origin') == 'https://urbangrid.com.ua', 'дозвіл запиту лише з сайту URBAN')
o = db.order('UG-100001')
check(o['total'] == prod['price'] and o['prepay'] == 150 and o['utm'] == 'utm_source: facebook', 'дані замовлення збережено (сума, передоплата, UTM)')
tok_count = db.one('SELECT COUNT(*) n FROM link_tokens')['n']
row = db.one('SELECT token_hash FROM link_tokens')
token = r['links']['telegram'].split('start=')[1]
check(row['token_hash'] == hashlib.sha256(token.encode()).hexdigest() and token not in json.dumps(db.q('SELECT * FROM link_tokens')), 'у базі лише хеш коду, не сам код')
st, r2, _ = site_order('UG-100001')
check(r2['duplicate'] and db.one('SELECT COUNT(*) n FROM orders')['n'] == 1, 'повторне надсилання того ж замовлення не створює дубль')
st, r3, _ = site_order('UG-100099', extra={'items': [{'slug': prod['slug'], 'size': 'ZZZ', 'qty': 1, 'price': 1}]})
w = db.order('UG-100099')['warnings'] or ''
check('ZZZ' in w and 'ціна' in w and db.order('UG-100099')['total'] == prod['price'], 'ціна береться з каталогу, а не з браузера; відсутній розмір позначено')
st, bad, _ = http('POST', '/api/ai/process-order', {'name': 'x', 'phone': '123', 'items': [{'slug': prod['slug']}]})
check(st == 400, 'некоректний телефон відхилено')
st, trap, _ = http('POST', '/api/ai/process-order', {'website': 'spam', 'phone': '+380990000000', 'items': [{'slug': prod['slug']}]})
check(trap.get('ok') and not trap.get('order_id'), 'спам-бот (приховане поле) не створює замовлення')

print('\n2. Telegram: привʼязка за одноразовим кодом')
check(tg({'message': {'chat': {'id': 1, 'type': 'private'}, 'text': 'x'}}, secret='bad')[0] == 401, 'вебхук без секрету Telegram відхилено')
mark = len(CALLS)
st, _, _ = tg_text(5001, f'/start {token}')
drain()
s = sent(5001, since=mark)
check(len(s) == 1 and 'Вітаємо, Анатолій! 👋' in s[0]['text'] and 'Ваше замовлення №UG-100001' in s[0]['text'], 'бот першим надсилає підсумок замовлення українською')
kb = s[0]['reply_markup']['inline_keyboard']
check([b[0]['text'] for b in kb] == ['✅ Підтверджую замовлення', '✏️ Хочу змінити дані', '❌ Скасувати замовлення'], 'три кнопки: підтвердити / змінити / скасувати')
o = db.order('UG-100001')
check(o['status'] == 'WAITING_CONFIRMATION' and o['tg_chat_id'] == '5001', 'Telegram chat_id привʼязано до замовлення')
check(db.customer('380990316721')['tg_chat_id'] == '5001', 'chat_id збережено за телефоном покупця')
mark = len(CALLS)
http('POST', '/api/telegram/webhook', {'update_id': upd_id[0], 'message': {'chat': {'id': 5001, 'type': 'private'}, 'text': f'/start {token}'}},
     {'X-Telegram-Bot-Api-Secret-Token': 'whsec'})
drain()
check(len(sent(5001, since=mark)) == 0, 'повторний вебхук (той самий update_id) нічого не дублює')
mark = len(CALLS)
tg_text(7777, f'/start {token}')
drain()
check('вже використане' in sent(7777, since=mark)[0]['text'], 'чужий чат не може використати той самий код')

print('\n3. Підтвердження та оплата через Monobank')
mark = len(CALLS)
tg_btn(5001, 'c:UG-100001')
drain()
o = db.order('UG-100001')
check(o['status'] == 'WAITING_PAYMENT', 'кнопка «Підтверджую» → чекаємо оплату доставки')
pm = sent(5001, since=mark)[0]
url = pm['reply_markup']['inline_keyboard'][0][0]['url']
check('a=150' in url and 'UG-100001' in url and url.startswith('https://send.monobank.ua/jar/TESTJAR'), 'покупцю надіслано посилання на банку з сумою 150 і номером замовлення')
check(any('Клієнт підтвердив' in m['text'] for m in sent('111', since=mark)), 'власник отримав «клієнт підтвердив»')
tg_btn(9999, 'c:UG-100001')
drain()
check(db.order('UG-100001')['status'] == 'WAITING_PAYMENT' and 'іншого чату' in sent(9999)[-1]['text'], 'кнопки чужого замовлення не діють')
mark = len(CALLS)
tg_text(5001, 'я оплатив')
CLAUDE_SCRIPT.append({'stop_reason': 'end_turn', 'content': [{'type': 'text', 'text': 'Дякую! Щойно банк підтвердить надходження — я одразу напишу.'}]})
drain()
check(db.order('UG-100001')['payment_status'] == 'UNPAID', 'слова «я оплатив» не змінюють статус оплати')
check(http('GET', '/api/mono/webhook/wrong')[0] == 404 and http('GET', '/api/mono/webhook/monosec')[0] == 200, 'вебхук Monobank лише за секретною адресою')
MONO_ITEMS[:] = [{'id': 'p1', 'time': int(time.time()), 'amount': 15000, 'comment': 'Замовлення UG-100001', 'description': 'Поповнення банки'},
                 {'id': 'p2', 'time': int(time.time()), 'amount': 20000, 'comment': 'від мами', 'description': 'Поповнення банки'}]
payments._last_call[0] = 0
payments.poll()          # client-info (знаходить банку)
payments._last_call[0] = 0
mark = len(CALLS)
payments.poll()          # виписка
drain()
o = db.order('UG-100001')
check(o['payment_status'] == 'PAID' and o['status'] == 'PAID', 'оплату підтверджено ВИПИСКОЮ банку → статус «Оплачено»')
check(any('Оплату 150 грн' in m['text'] for m in sent(5001, since=mark)), 'покупець отримав «оплату отримано»')
check(any('Оплата надійшла' in m['text'] for m in sent('111', since=mark)) and any('без номера замовлення' in m['text'] for m in sent('111', since=mark)),
      'власник отримав «оплата надійшла» і окремо — про платіж без номера')
payments._last_call[0] = 0
payments.poll()
drain()
check(db.one('SELECT COUNT(*) n FROM payments')['n'] == 2 and sum('Оплату 150' in m['text'] for m in sent(5001)) == 1, 'повторна перевірка виписки не дублює оплату й повідомлення')

print('\n4. ТТН і доставка')
mark = len(CALLS)
st, r, _ = http('POST', '/api/ai/orders/update', {'order_id': 'UG-100001', 'ttn': '20450000000001'}, ADM)
drain()
check(db.order('UG-100001')['status'] == 'SHIPPED' and any('20450000000001' in m['text'] for m in sent(5001, since=mark)), 'ТТН збережено і автоматично надіслано клієнту')
NP_TRACK.update(code='9', status='Відправлення отримано')
scheduler.tracking()
drain()
check(db.order('UG-100001')['status'] == 'DELIVERED', 'відстеження Нової Пошти → «Доставлено»')

print('\n5. Повторний покупець — бот пише першим сам')
mark = len(CALLS)
st, r, _ = site_order('UG-100002', size=prod['sizes'][1])
drain()
check(r['status'] == 'WAITING_CONFIRMATION' and r['contacted_via'] == 'telegram' and not r['links'], 'для відомого клієнта бот одразу написав у Telegram')
check(len(sent(5001, 'Ваше замовлення №UG-100002', since=mark)) == 1, 'перше повідомлення надіслано першим, без дій покупця')

print('\n6. Зміна даних через Claude з підтвердженням кнопкою')
new_size = prod['sizes'][2]
tg_btn(5001, 'e:UG-100002')
drain()
check('Що саме потрібно змінити?' in sent(5001)[-1]['text'], '«Хочу змінити дані» → питання, що змінити')
tg_btn(5001, 'ef:UG-100002:size')
drain()
CLAUDE_SCRIPT.extend([
    {'stop_reason': 'tool_use', 'content': [{'type': 'tool_use', 'id': 't1', 'name': 'check_product_stock', 'input': {'product': prod['slug'], 'size': new_size}}]},
    {'stop_reason': 'tool_use', 'content': [{'type': 'tool_use', 'id': 't2', 'name': 'propose_order_change', 'input': {'field': 'size', 'value': new_size}}]},
    {'stop_reason': 'end_turn', 'content': [{'type': 'text', 'text': f'Розмір {new_size} є. Підтвердіть заміну кнопкою нижче 👇'}]}])
mark = len(CALLS)
tg_text(5001, new_size)
drain()
claude_calls = [b for m, p, b in CALLS[mark:] if p == '/v1/messages']
check(len(claude_calls) == 3 and claude_calls[0]['model'] == 'claude-sonnet-5-5' and 'URBAN' in claude_calls[0]['system'], 'Claude викликано з інструментами каталогу')
tr = claude_calls[1]['messages'][-1]['content'][0]['content']
check('"in_stock": true' in tr, 'наявність розміру перевірено за базою магазину')
chg = sent(5001, 'Змінюємо', since=mark)
check(chg and db.order('UG-100002')['items'][0]['size'] == prod['sizes'][1], 'до натискання кнопки замовлення НЕ змінено')
cid = chg[0]['reply_markup']['inline_keyboard'][0][0]['callback_data']
mark = len(CALLS)
tg_btn(5001, cid)
drain()
check(db.order('UG-100002')['items'][0]['size'] == new_size, 'після «Так, змінити» розмір збережено')
check(any('змінив розмір' in m['text'] for m in sent('111', since=mark)), 'власник отримав «клієнт змінив розмір»')
r = orders.propose_change(db.order('UG-100002'), 'size', 'ZZZ')
check(not r['ok'] and r.get('available_sizes'), 'неіснуючий розмір відхилено зі списком наявних')
r = orders.propose_change(db.order('UG-100002'), 'warehouse', 'Поштомат №777')
check(not r['ok'], 'поштомат відхилено (лише відділення)')
r = orders.propose_change(db.order('UG-100002'), 'warehouse', '5')
check(r['ok'] and 'Хрещатик' in r['summary'], 'відділення перевірено в Новій Пошті')

print('\n7. Пошук товарів для покупця')
res = catalog.search('куртка', size=None, limit=5)
check(res and all(x['price_uah'] and x['url'].startswith('https://urbangrid.com.ua/products/') for x in res), 'пошук повертає реальні товари з цінами й посиланнями')
check(catalog.find(prod['art'])['slug'] == prod['slug'], 'пошук за артикулом')

print('\n8. Скасування')
mark = len(CALLS)
tg_btn(5001, 'x:UG-100002')
drain()
check('Точно скасувати' in sent(5001)[-1]['text'] and db.order('UG-100002')['status'] == 'WAITING_CONFIRMATION', 'скасування лише після підтвердження')
tg_btn(5001, 'xy:UG-100002')
drain()
check(db.order('UG-100002')['status'] == 'CANCELLED' and any('скасував' in m['text'] for m in sent('111', since=mark)), 'замовлення скасовано, власник отримав сповіщення')

print('\n9. Нагадування')
st, r, _ = site_order('UG-100003', size=prod['sizes'][0], extra={'items': [{'slug': prod2['slug'], 'size': prod2['sizes'][0], 'qty': 2}]})
drain()
db.ex('UPDATE orders SET last_bot_at=?, updated_at=? WHERE id=?', (db.now() - 4 * 3600, db.now() - 7 * 3600, 'UG-100003'))
scheduler.reminders()
scheduler.reminders()
drain()
rem = sent(5001, 'Нагадую про ваше замовлення №UG-100003')
check(len(rem) == 1, 'одне ввічливе нагадування, не більше')
check(any('не відповідає' in m['text'] and 'UG-100003' in m['text'] for m in sent('111')), 'власник отримав «клієнт не відповідає»')
check(db.order('UG-100003')['total'] == prod2['price'] * 2, 'сума кількох штук порахована з каталогу')

print('\n10. Клієнт не відкрив бота')
st, r, _ = site_order('UG-100004', phone='+380671112233')
db.ex('UPDATE orders SET created_at=? WHERE id=?', (db.now() - 3600, 'UG-100004'))
scheduler.reminders()
drain()
check(any('не підключив Telegram' in m['text'] and 'UG-100004' in m['text'] for m in sent('111')), 'власнику створено завдання: клієнт без месенджера')

print('\n11. Заблокований бот, відписка')
db.ex("UPDATE customers SET tg_chat_id='666' WHERE phone='380671112233'")
o4 = orders.bind(db.order('UG-100004'), 'telegram', '666')
orders.send_summary(o4, again=True)
drain()
check(db.one("SELECT status FROM outbox WHERE recipient='666' ORDER BY id DESC")['status'] == 'failed' and not db.customer('380671112233')['tg_chat_id'],
      'покупець заблокував бота → більше не пишемо, помилку записано')
tg_text(5001, 'стоп')
drain()
check(db.customer('380990316721')['unsubscribed'] == 1 and 'відписалися' in sent(5001)[-1]['text'], 'відписка «стоп» працює')
st, r, _ = site_order('UG-100005', size=prod['sizes'][2])
check(r['status'] == 'WAITING_CHANNEL_LINK', 'відписаному клієнту бот першим не пише')

print('\n12. Viber (вимкнений і з підписом)')
check(http('POST', '/api/viber/webhook', {'event': 'webhook'})[0] == 503, 'Viber вимкнено, поки немає доступу')
C.VIBER_ENABLED, C.VIBER_BOT_URI = True, 'urbanbot'
body = json.dumps({'event': 'webhook'}).encode()
check(http('POST', '/api/viber/webhook', raw=body, headers={'X-Viber-Content-Signature': 'bad'})[0] == 401, 'підпис Viber перевіряється')
sig = hmac.new(b'vtok', body, hashlib.sha256).hexdigest()
check(http('POST', '/api/viber/webhook', raw=body, headers={'X-Viber-Content-Signature': sig})[0] == 200, 'правильний підпис Viber приймається')
st, r, _ = site_order('UG-100006', phone='+380501234567')
vtoken = r['links']['viber'].split('context=')[1]
ev = json.dumps({'event': 'conversation_started', 'message_token': 1, 'user': {'id': 'V1', 'name': 'Оля'}, 'context': vtoken, 'subscribed': False}).encode()
st, resp, _ = http('POST', '/api/viber/webhook', raw=ev, headers={'X-Viber-Content-Signature': hmac.new(b'vtok', ev, hashlib.sha256).hexdigest()})
check(st == 200 and 'UG-100006' in resp.get('text', '') and len(resp['keyboard']['Buttons']) == 3, 'Viber: відкриття бота за кодом → підсумок з кнопками')
check(db.order('UG-100006')['viber_user_id'] == 'V1', 'Viber user ID привʼязано')
C.VIBER_ENABLED = False

print('\n13. Панель і безпека')
check(http('GET', '/api/ai/orders')[0] == 401, 'без входу дані замовлень недоступні')
st, r, h = http('POST', '/api/admin/login', {'password': 'pw-test'})
check(st == 200 and 'HttpOnly' in h.get('Set-Cookie', ''), 'вхід у панель за паролем')
check(http('POST', '/api/admin/login', {'password': 'no'})[0] == 401, 'невірний пароль відхилено')
st, r, _ = http('GET', '/api/ai/orders?q=100001', headers=ADM)
check(st == 200 and r['orders'][0]['id'] == 'UG-100001', 'список і пошук замовлень у панелі')
st, r, _ = http('GET', '/api/ai/conversations?order_id=UG-100001', headers=ADM)
check(any(m['direction'] == 'in' for m in r['messages']) and any(m['direction'] == 'out' for m in r['messages']), 'історія переписки зберігається')
st, r, _ = http('GET', '/api/ai/status', headers=ADM)
check(r['integrations']['telegram'] and not r['integrations']['viber'] and r['catalog']['count'] == len(P), 'панель показує стан інтеграцій')
st, r, _ = http('POST', '/api/ai/process-order', {'text': 'x'})
check(st == 401, 'розбір текстових сповіщень — лише з панелі')

print('\n14. Розбір текстового сповіщення (формат із завдання)')
from app import parser  # noqa: E402
t = ('⚡ Нове замовлення (купити в 1 клік)\n• Зимова куртка 0093, розмір XXL (арт. 0093) × 1 = 1499 грн\n💰 Разом: 1499 грн\n👤 Імʼя: Анатолий\n'
     '📞 Телефон: +380990316721\n🚚 НП: м. Зіньків, Зіньківський р-н, Полтавська обл., Відділення №2: вул. Воздвиженська, 73б\n☎️ Потрібен дзвінок-підтвердження\nutm_source: fb')
p = parser.parse(t)
check(p['items'][0] == {'name': 'Зимова куртка 0093', 'size': 'XXL', 'article': '0093', 'qty': 1, 'price': 1499} and p['name'] == 'Анатолий'
      and p['phone'] == '+380990316721' and p['city'].startswith('м. Зіньків') and p['warehouse'].startswith('Відділення №2') and 'utm_source' in p['utm'],
      'усі поля сповіщення розпізнано')

st, a, _ = site_order('UG-100007', phone='+380631234567', size=prod['sizes'][1])
st, b2, _ = site_order('UG-100008', phone='+380631234567', size=prod['sizes'][1])
check(b2['duplicate'] and b2['order_id'] == 'UG-100007', 'подвійне натискання (новий номер, ті самі товари за 10 хв) не створює дубль')

print('\n15. Журнали без персональних даних')
check('380990316721' not in db.mask('телефон 380990316721'), 'номери телефонів у журналі помилок приховано')
check(db.one("SELECT COUNT(*) n FROM outbox WHERE status='sent' AND channel='telegram'")['n'] > 0, 'усі «надіслано» — лише після відповіді Telegram')

print(f'\nУСЕ ПРОЙШЛО: {len(OK)} перевірок')
