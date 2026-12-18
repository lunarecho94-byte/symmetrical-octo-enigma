"""Канали зв'язку: Telegram Bot API (покупці), Viber Bot API (покупці, поки вимкнено), Telegram власника.
Єдиний формат повідомлення:
  {'text': str, 'buttons': [[{'text','data'}|{'text','url'}]], 'request_contact': bool, 'remove_keyboard': bool}
Відправка лише з черги (outbox.py). Якщо канал не налаштовано — повідомлення не надсилається і так і позначається."""
import hashlib
import hmac

from . import http
from .config import C


class Permanent(Exception):
    """Повідомлення неможливо доставити (користувач заблокував бота / не підписаний) — не повторювати."""


class Retry(Exception):
    def __init__(self, msg, after=30):
        super().__init__(msg)
        self.after = after


class NotConfigured(Exception):
    pass


# ---------------- Telegram ----------------

def _tg(token, method, data):
    try:
        r = http.post(f'{C.TELEGRAM_API}/bot{token}/{method}', data, timeout=20)
    except http.HttpError as e:
        body = e.body if isinstance(e.body, dict) else {}
        if e.status == 429:
            raise Retry('Telegram: забагато запитів', int((body.get('parameters') or {}).get('retry_after', 30)))
        if e.status in (400, 403) and any(s in str(body.get('description', '')).lower() for s in
                                          ('blocked', 'chat not found', 'user is deactivated', 'bot was kicked', 'not enough rights')):
            raise Permanent(f"Telegram: {body.get('description')}")
        if e.status >= 500:
            raise Retry(f'Telegram {e.status}', 30)
        raise Permanent(f"Telegram {e.status}: {body.get('description', e.body)}")
    except OSError as e:
        raise Retry(f'Telegram недоступний: {e}', 30)
    if not r.get('ok'):
        raise Permanent(f"Telegram: {r.get('description')}")
    return r.get('result')


def tg_markup(msg):
    if msg.get('request_contact'):
        return {'keyboard': [[{'text': '📱 Надіслати мій номер', 'request_contact': True}]],
                'resize_keyboard': True, 'one_time_keyboard': True}
    rows = []
    for row in msg.get('buttons') or []:
        r = []
        for b in row:
            if b.get('url'):
                r.append({'text': b['text'], 'url': b['url']})
            else:
                r.append({'text': b['text'], 'callback_data': str(b['data'])[:64]})
        rows.append(r)
    if rows:
        return {'inline_keyboard': rows}
    if msg.get('remove_keyboard'):
        return {'remove_keyboard': True}
    return None


def tg_send(chat_id, msg, token=None):
    token = token or C.TELEGRAM_BOT_TOKEN
    if not token:
        raise NotConfigured('Telegram-бот для покупців не налаштований (немає TELEGRAM_BOT_TOKEN)')
    data = {'chat_id': chat_id, 'text': msg['text'][:4000], 'disable_web_page_preview': True}
    if msg.get('parse_mode'):
        data['parse_mode'] = msg['parse_mode']
    mk = tg_markup(msg)
    if mk:
        data['reply_markup'] = mk
    return _tg(token, 'sendMessage', data)


def tg_answer_callback(callback_id, text=''):
    if C.TELEGRAM_BOT_TOKEN:
        try:
            _tg(C.TELEGRAM_BOT_TOKEN, 'answerCallbackQuery', {'callback_query_id': callback_id, 'text': text[:190]})
        except Exception:
            pass


def tg_remove_buttons(chat_id, message_id):
    if C.TELEGRAM_BOT_TOKEN and message_id:
        try:
            _tg(C.TELEGRAM_BOT_TOKEN, 'editMessageReplyMarkup', {'chat_id': chat_id, 'message_id': message_id,
                                                                 'reply_markup': {'inline_keyboard': []}})
        except Exception:
            pass


def tg_set_webhook():
    if not (C.TELEGRAM_BOT_TOKEN and C.PUBLIC_URL and C.TELEGRAM_WEBHOOK_SECRET):
        raise NotConfigured('Потрібні TELEGRAM_BOT_TOKEN, PUBLIC_URL і TELEGRAM_WEBHOOK_SECRET')
    _tg(C.TELEGRAM_BOT_TOKEN, 'setWebhook', {'url': f'{C.PUBLIC_URL}/api/telegram/webhook',
                                             'secret_token': C.TELEGRAM_WEBHOOK_SECRET,
                                             'allowed_updates': ['message', 'callback_query', 'my_chat_member'],
                                             'drop_pending_updates': False})
    me = _tg(C.TELEGRAM_BOT_TOKEN, 'getMe', {})
    return {'ok': True, 'bot': me.get('username')}


def tg_link(token):
    if not (C.telegram_on() and C.TELEGRAM_BOT_USERNAME):
        return None
    return f'https://t.me/{C.TELEGRAM_BOT_USERNAME}?start={token}'


def owner_send(text):
    if not C.owner_on():
        raise NotConfigured('Сповіщення власнику не налаштовані (OWNER_TG_BOT_TOKEN / OWNER_TG_CHAT_ID)')
    return _tg(C.OWNER_TG_BOT_TOKEN, 'sendMessage', {'chat_id': C.OWNER_TG_CHAT_ID, 'text': text[:4000],
                                                     'disable_web_page_preview': True})


# ---------------- Viber ----------------

def viber_signature_ok(body: bytes, signature: str) -> bool:
    if not C.VIBER_AUTH_TOKEN or not signature:
        return False
    calc = hmac.new(C.VIBER_AUTH_TOKEN.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(calc, signature.strip())


def _viber(path, data):
    try:
        r = http.post(f'{C.VIBER_API}/pa/{path}', data, headers={'X-Viber-Auth-Token': C.VIBER_AUTH_TOKEN}, timeout=20)
    except http.HttpError as e:
        if e.status >= 500 or e.status == 429:
            raise Retry(f'Viber {e.status}', 60)
        raise Permanent(f'Viber {e.status}: {e.body}')
    except OSError as e:
        raise Retry(f'Viber недоступний: {e}', 60)
    st = r.get('status', 0)
    if st == 0:
        return r
    if st in (5, 6, 7):  # receiverNotRegistered, receiverNotSubscribed, publicAccountBlocked
        raise Permanent(f"Viber: {r.get('status_message')} ({st})")
    if st in (9, 12):     # rate limit / service unavailable
        raise Retry(f"Viber: {r.get('status_message')}", 60)
    raise Permanent(f"Viber: {r.get('status_message')} ({st})")


def viber_keyboard(msg):
    btns = []
    for row in msg.get('buttons') or []:
        cols = max(1, 6 // max(1, len(row)))
        for b in row:
            k = {'Columns': cols, 'Rows': 1, 'Text': b['text'], 'TextSize': 'regular', 'BgColor': '#ffffff'}
            if b.get('url'):
                k.update(ActionType='open-url', ActionBody=b['url'])
            else:
                k.update(ActionType='reply', ActionBody=str(b['data']))
            btns.append(k)
    if msg.get('request_contact'):
        btns = [{'Columns': 6, 'Rows': 1, 'Text': '📱 Надіслати мій номер', 'ActionType': 'share-phone', 'ActionBody': 'phone'}]
    return {'Type': 'keyboard', 'DefaultHeight': False, 'Buttons': btns} if btns else None


def viber_send(user_id, msg):
    if not C.viber_on():
        raise NotConfigured('Viber вимкнено (потрібні VIBER_ENABLED=1 і VIBER_AUTH_TOKEN після схвалення бота Viber)')
    data = {'receiver': user_id, 'type': 'text', 'text': msg['text'][:7000],
            'sender': {'name': C.VIBER_BOT_NAME}, 'min_api_version': 7}
    kb = viber_keyboard(msg)
    if kb:
        data['keyboard'] = kb
    return _viber('send_message', data)


def viber_welcome(msg):
    """Відповідь на conversation_started (дозволено одне повідомлення ще до підписки)."""
    d = {'sender': {'name': C.VIBER_BOT_NAME}, 'type': 'text', 'text': msg['text'][:7000], 'min_api_version': 7}
    kb = viber_keyboard(msg)
    if kb:
        d['keyboard'] = kb
    return d


def viber_set_webhook():
    if not C.viber_on():
        raise NotConfigured('Viber вимкнено')
    url = C.VIBER_WEBHOOK_URL or f'{C.PUBLIC_URL}/api/viber/webhook'
    return _viber('set_webhook', {'url': url, 'send_name': True, 'send_photo': False,
                                  'event_types': ['delivered', 'failed', 'subscribed', 'unsubscribed', 'conversation_started']})


def viber_link(token):
    if not (C.viber_on() and C.VIBER_BOT_URI):
        return None
    return f'viber://pa?chatURI={C.VIBER_BOT_URI}&context={token}'
