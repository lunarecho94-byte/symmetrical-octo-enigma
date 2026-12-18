"""База даних AI-менеджера (SQLite на томі Railway). Одна база — єдиний облік замовлень з усіх джерел."""
import json
import os
import re
import sqlite3
import threading
import time

from .config import C

_local = threading.local()
LOCK = threading.RLock()

STATUSES = ['NEW', 'WAITING_PHONE', 'WAITING_CHANNEL_LINK', 'WAITING_CONFIRMATION', 'CONFIRMED',
            'WAITING_PAYMENT', 'PAID', 'PREPARING', 'SHIPPED', 'DELIVERED', 'CANCELLED', 'NEEDS_MANAGER']
FINAL = ('DELIVERED', 'CANCELLED')

SCHEMA = """
CREATE TABLE IF NOT EXISTS orders (
  id TEXT PRIMARY KEY,
  source TEXT NOT NULL,
  dedupe_key TEXT UNIQUE,
  customer_name TEXT, phone TEXT, city TEXT, warehouse TEXT,
  items_json TEXT NOT NULL DEFAULT '[]',
  total INTEGER NOT NULL DEFAULT 0,
  prepay INTEGER NOT NULL DEFAULT 0,
  utm TEXT, comment TEXT, no_call INTEGER DEFAULT 0, page TEXT,
  status TEXT NOT NULL DEFAULT 'NEW',
  payment_status TEXT NOT NULL DEFAULT 'UNPAID',
  delivery_status TEXT NOT NULL DEFAULT 'NOT_SHIPPED',
  ttn TEXT, np_status TEXT,
  channel TEXT, tg_chat_id TEXT, viber_user_id TEXT,
  ai_enabled INTEGER NOT NULL DEFAULT 1,
  warnings TEXT,
  reminded_at INTEGER, owner_alerted_at INTEGER, last_customer_at INTEGER, last_bot_at INTEGER,
  created_at INTEGER NOT NULL, updated_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS orders_phone ON orders(phone);
CREATE INDEX IF NOT EXISTS orders_status ON orders(status);

CREATE TABLE IF NOT EXISTS customers (
  phone TEXT PRIMARY KEY,
  name TEXT,
  tg_chat_id TEXT, viber_user_id TEXT,
  viber_subscribed INTEGER DEFAULT 0,
  consent INTEGER DEFAULT 0, consent_at INTEGER,
  marketing_consent INTEGER DEFAULT 0,
  unsubscribed INTEGER DEFAULT 0,
  auto_off INTEGER DEFAULT 0,
  lang TEXT,
  created_at INTEGER, updated_at INTEGER
);
CREATE INDEX IF NOT EXISTS customers_tg ON customers(tg_chat_id);
CREATE INDEX IF NOT EXISTS customers_viber ON customers(viber_user_id);

CREATE TABLE IF NOT EXISTS link_tokens (
  token_hash TEXT PRIMARY KEY,
  order_id TEXT NOT NULL,
  channel TEXT NOT NULL,
  expires_at INTEGER NOT NULL,
  used_at INTEGER, used_by TEXT,
  created_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS peers (
  channel TEXT NOT NULL, peer TEXT NOT NULL,
  phone TEXT, name TEXT, lang TEXT,
  state TEXT, state_data TEXT,
  ai_calls_json TEXT DEFAULT '[]',
  created_at INTEGER, updated_at INTEGER,
  PRIMARY KEY (channel, peer)
);

CREATE TABLE IF NOT EXISTS messages (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  order_id TEXT, channel TEXT, peer TEXT,
  direction TEXT NOT NULL,           -- in | out | system | owner
  role TEXT,                         -- customer | bot | ai | manager | system
  text TEXT, meta TEXT,
  created_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS messages_peer ON messages(channel, peer, id);
CREATE INDEX IF NOT EXISTS messages_order ON messages(order_id, id);

CREATE TABLE IF NOT EXISTS outbox (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  channel TEXT NOT NULL, recipient TEXT NOT NULL,
  payload TEXT NOT NULL,
  dedupe_key TEXT UNIQUE,
  order_id TEXT, kind TEXT,
  status TEXT NOT NULL DEFAULT 'pending',   -- pending | sent | failed | skipped
  attempts INTEGER NOT NULL DEFAULT 0,
  next_at INTEGER NOT NULL,
  last_error TEXT,
  created_at INTEGER NOT NULL, sent_at INTEGER
);
CREATE INDEX IF NOT EXISTS outbox_due ON outbox(status, next_at);

CREATE TABLE IF NOT EXISTS events (
  source TEXT NOT NULL, event_id TEXT NOT NULL, received_at INTEGER NOT NULL,
  PRIMARY KEY (source, event_id)
);

CREATE TABLE IF NOT EXISTS status_log (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  order_id TEXT NOT NULL, field TEXT NOT NULL, old TEXT, new TEXT, by TEXT, note TEXT, at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS pending_changes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  order_id TEXT NOT NULL, field TEXT NOT NULL, item_index INTEGER, value TEXT NOT NULL,
  summary TEXT, status TEXT NOT NULL DEFAULT 'pending', created_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS payments (
  id TEXT PRIMARY KEY,
  account TEXT, amount INTEGER, comment TEXT, description TEXT, time INTEGER,
  order_id TEXT, matched_by TEXT, created_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS errors (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  area TEXT NOT NULL, message TEXT NOT NULL, at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT);
"""


def now():
    return int(time.time())


def conn():
    c = getattr(_local, 'c', None)
    if c is None:
        d = os.path.dirname(C.DB_PATH)
        if d:
            os.makedirs(d, exist_ok=True)
        c = sqlite3.connect(C.DB_PATH, timeout=30, isolation_level=None, check_same_thread=False)
        c.row_factory = sqlite3.Row
        c.execute('PRAGMA journal_mode=WAL')
        c.execute('PRAGMA busy_timeout=30000')
        c.execute('PRAGMA foreign_keys=ON')
        _local.c = c
    return c


def init():
    with LOCK:
        conn().executescript(SCHEMA)
        if get_setting('ai_enabled') is None:
            set_setting('ai_enabled', '1')


def reset_thread_conn():
    c = getattr(_local, 'c', None)
    if c is not None:
        c.close()
        _local.c = None


def q(sql, args=()):
    return [dict(r) for r in conn().execute(sql, args).fetchall()]


def one(sql, args=()):
    r = conn().execute(sql, args).fetchone()
    return dict(r) if r else None


def ex(sql, args=()):
    with LOCK:
        cur = conn().execute(sql, args)
        return cur.lastrowid


class tx:
    """Транзакція з блокуванням: with tx(): ..."""
    def __enter__(self):
        LOCK.acquire()
        conn().execute('BEGIN IMMEDIATE')
        return self

    def __exit__(self, et, e, tb):
        try:
            conn().execute('ROLLBACK' if et else 'COMMIT')
        finally:
            LOCK.release()
        return False


def get_setting(k, default=None):
    r = one('SELECT value FROM settings WHERE key=?', (k,))
    return r['value'] if r else default


def set_setting(k, v):
    ex('INSERT INTO settings(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value', (k, str(v)))


def seen_event(source, event_id):
    """Ідемпотентність: True, якщо подію вже обробляли (повторний вебхук нічого не дублює)."""
    try:
        ex('INSERT INTO events(source,event_id,received_at) VALUES(?,?,?)', (source, str(event_id), now()))
        return False
    except sqlite3.IntegrityError:
        return True


_PHONE = re.compile(r'(\+?38)?0\d{9}')


def mask(s):
    """Для журналів: ховаємо номери телефонів."""
    s = str(s)
    return re.sub(r'(\+?\d{3,5})\d{4,6}(\d{2})', r'\1****\2', s)


def log_error(area, message):
    msg = mask(message)[:1500]
    try:
        ex('INSERT INTO errors(area,message,at) VALUES(?,?,?)', (area, msg, now()))
    except Exception:
        pass
    print(f'[error] {area}: {msg}', flush=True)


def order(oid):
    o = one('SELECT * FROM orders WHERE id=?', (oid,))
    if o:
        o['items'] = json.loads(o.get('items_json') or '[]')
    return o


def customer(phone):
    return one('SELECT * FROM customers WHERE phone=?', (phone,)) if phone else None
