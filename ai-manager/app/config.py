"""Налаштування AI-менеджера URBAN. Усі ключі — лише зі змінних оточення сервера (Railway → Variables).
У коді й у git ключів немає: репозиторій публічний."""
import os


def _b(name, default=False):
    v = os.environ.get(name)
    if v is None or v == '':
        return default
    return v.strip().lower() in ('1', 'true', 'yes', 'on', 'так')


def _i(name, default):
    try:
        return int(os.environ.get(name, '') or default)
    except ValueError:
        return default


class C:
    # Сервер
    PORT = _i('PORT', 8080)
    DB_PATH = os.environ.get('DB_PATH', '/data/urban-ai.sqlite3')
    PUBLIC_URL = os.environ.get('PUBLIC_URL', '').rstrip('/')          # адреса цього сервера, напр. https://ai.urbangrid.com.ua
    SITE_URL = os.environ.get('SITE_URL', 'https://urbangrid.com.ua').rstrip('/')
    TZ = 'Europe/Kyiv'

    # Адмінка
    ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', '')
    ADMIN_SECRET = os.environ.get('ADMIN_SECRET', '')                  # випадковий рядок для підпису входу

    # Claude
    ANTHROPIC_API_KEY = os.environ.get('ANTHROPIC_API_KEY', '')
    ANTHROPIC_MODEL = os.environ.get('ANTHROPIC_MODEL', 'claude-sonnet-5-5')
    ANTHROPIC_BASE = os.environ.get('ANTHROPIC_BASE', 'https://api.anthropic.com').rstrip('/')
    AI_MAX_PER_HOUR = _i('AI_MAX_PER_HOUR', 30)                        # відповідей Claude одному покупцю за годину

    # Telegram: бот для покупців (новий, публічний) і бот сповіщень власника (той самий, що в сайту)
    TELEGRAM_BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', '')
    TELEGRAM_BOT_USERNAME = os.environ.get('TELEGRAM_BOT_USERNAME', '').lstrip('@')
    TELEGRAM_WEBHOOK_SECRET = os.environ.get('TELEGRAM_WEBHOOK_SECRET', '')
    TELEGRAM_API = os.environ.get('TELEGRAM_API', 'https://api.telegram.org').rstrip('/')
    OWNER_TG_BOT_TOKEN = os.environ.get('OWNER_TG_BOT_TOKEN', '')
    OWNER_TG_CHAT_ID = os.environ.get('OWNER_TG_CHAT_ID', '')
    OWNER_NOTIFY_NEW = _b('OWNER_NOTIFY_NEW', False)                  # сайт уже сам шле «нове замовлення»

    # Viber (вимкнено, доки Viber не схвалить бота і власник не погодиться на 100 €/міс)
    VIBER_ENABLED = _b('VIBER_ENABLED', False)
    VIBER_AUTH_TOKEN = os.environ.get('VIBER_AUTH_TOKEN', '')
    VIBER_WEBHOOK_URL = os.environ.get('VIBER_WEBHOOK_URL', '')
    VIBER_BOT_URI = os.environ.get('VIBER_BOT_URI', '')                # chatURI бота для посилання viber://pa?chatURI=...
    VIBER_BOT_NAME = os.environ.get('VIBER_BOT_NAME', 'URBAN')
    VIBER_API = os.environ.get('VIBER_API', 'https://chatapi.viber.com').rstrip('/')

    # Monobank (особистий ключ api.monobank.ua) — бачить надходження в банку
    MONO_TOKEN = os.environ.get('MONO_TOKEN', '')
    MONO_JAR_URL = os.environ.get('MONO_JAR_URL', '')                  # https://send.monobank.ua/jar/XXXX
    MONO_WEBHOOK_SECRET = os.environ.get('MONO_WEBHOOK_SECRET', '')
    MONO_API = os.environ.get('MONO_API', 'https://api.monobank.ua').rstrip('/')

    # Нова Пошта
    NP_API_KEY = os.environ.get('NP_API_KEY', '')
    NP_API = os.environ.get('NP_API', 'https://api.novaposhta.ua/v2.0/json/')

    # Поведінка
    PREPAY = _i('PREPAY', 150)
    LINK_TTL_HOURS = _i('LINK_TTL_HOURS', 168)
    REMIND_AFTER_MIN = _i('REMIND_AFTER_MIN', 180)
    OWNER_ALERT_AFTER_MIN = _i('OWNER_ALERT_AFTER_MIN', 360)
    CHANNEL_LINK_ALERT_MIN = _i('CHANNEL_LINK_ALERT_MIN', 30)
    QUIET_FROM = _i('QUIET_FROM', 21)     # нагадування не шлемо з 21:00
    QUIET_TO = _i('QUIET_TO', 9)          # до 9:00 (Київ)
    CATALOG_REFRESH_SEC = _i('CATALOG_REFRESH_SEC', 600)
    WORKERS = _b('WORKERS', True)         # фонові потоки (у тестах вимикаються)

    @classmethod
    def telegram_on(cls):
        return bool(cls.TELEGRAM_BOT_TOKEN)

    @classmethod
    def viber_on(cls):
        return cls.VIBER_ENABLED and bool(cls.VIBER_AUTH_TOKEN)

    @classmethod
    def ai_on(cls):
        return bool(cls.ANTHROPIC_API_KEY)

    @classmethod
    def mono_on(cls):
        return bool(cls.MONO_TOKEN)

    @classmethod
    def owner_on(cls):
        return bool(cls.OWNER_TG_BOT_TOKEN and cls.OWNER_TG_CHAT_ID)
