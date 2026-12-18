"""Черга вихідних повідомлень: без дублікатів (dedupe_key), з повторними спробами, з чесним статусом.
Ніколи не позначає «надіслано», якщо месенджер не підтвердив доставку запиту."""
import json
import sqlite3
import threading
import time

from . import channels, db

MAX_ATTEMPTS = 6


def enqueue(channel, recipient, msg, dedupe_key=None, order_id=None, kind=None, at=None, role='bot'):
    if not recipient:
        return None
    payload = dict(msg)
    payload['_role'] = role
    try:
        return db.ex('INSERT INTO outbox(channel,recipient,payload,dedupe_key,order_id,kind,status,next_at,created_at) '
                     'VALUES(?,?,?,?,?,?,?,?,?)',
                     (channel, str(recipient), json.dumps(payload, ensure_ascii=False), dedupe_key, order_id, kind,
                      'pending', at or db.now(), db.now()))
    except sqlite3.IntegrityError:
        return None  # таке повідомлення вже стоїть у черзі / надіслане


def cancel_pending(order_id, kinds):
    marks = ','.join('?' * len(kinds))
    db.ex(f"UPDATE outbox SET status='skipped', last_error='скасовано' WHERE order_id=? AND status='pending' AND kind IN ({marks})",
          (order_id, *kinds))


def _deliver(row):
    msg = json.loads(row['payload'])
    ch = row['channel']
    if ch == 'telegram':
        return channels.tg_send(row['recipient'], msg)
    if ch == 'viber':
        return channels.viber_send(row['recipient'], msg)
    if ch == 'test':
        raise channels.NotConfigured('тестовий чат з панелі — нікому не надсилається')
    if ch == 'owner':
        return channels.owner_send(msg['text'])
    raise channels.Permanent(f'невідомий канал {ch}')


def process_once(limit=20):
    rows = db.q("SELECT * FROM outbox WHERE status='pending' AND next_at<=? ORDER BY id LIMIT ?", (db.now(), limit))
    for row in rows:
        # «забираємо» рядок, щоб інший потік його не надіслав удруге
        with db.tx():
            cur = db.conn().execute("UPDATE outbox SET status='sending' WHERE id=? AND status='pending'", (row['id'],))
            if cur.rowcount != 1:
                continue
        try:
            res = _deliver(row)
            mid = res.get('message_id') if isinstance(res, dict) else None
            db.ex("UPDATE outbox SET status='sent', sent_at=?, attempts=attempts+1, last_error=NULL WHERE id=?", (db.now(), row['id']))
            msg = json.loads(row['payload'])
            if row['channel'] != 'owner':
                db.ex('INSERT INTO messages(order_id,channel,peer,direction,role,text,meta,created_at) VALUES(?,?,?,?,?,?,?,?)',
                      (row['order_id'], row['channel'], row['recipient'], 'out', msg.get('_role', 'bot'), msg.get('text'),
                       json.dumps({'message_id': mid, 'kind': row['kind']}), db.now()))
                if row['order_id']:
                    db.ex('UPDATE orders SET last_bot_at=? WHERE id=?', (db.now(), row['order_id']))
        except channels.NotConfigured as e:
            db.ex("UPDATE outbox SET status='skipped', last_error=?, attempts=attempts+1 WHERE id=?", (str(e), row['id']))
        except channels.Permanent as e:
            db.ex("UPDATE outbox SET status='failed', last_error=?, attempts=attempts+1 WHERE id=?", (str(e), row['id']))
            db.log_error(f"send:{row['channel']}", f"замовлення {row['order_id']}: {e}")
            _on_permanent(row, str(e))
        except channels.Retry as e:
            _retry(row, str(e), e.after)
        except Exception as e:
            _retry(row, f'{type(e).__name__}: {e}', 60)


def _retry(row, err, after):
    attempts = row['attempts'] + 1
    if attempts >= MAX_ATTEMPTS:
        db.ex("UPDATE outbox SET status='failed', last_error=?, attempts=? WHERE id=?", (err, attempts, row['id']))
        db.log_error(f"send:{row['channel']}", f"замовлення {row['order_id']}: після {attempts} спроб — {err}")
    else:
        db.ex("UPDATE outbox SET status='pending', last_error=?, attempts=?, next_at=? WHERE id=?",
              (err, attempts, db.now() + max(5, after) * attempts, row['id']))


def _on_permanent(row, err):
    """Покупець заблокував бота / відписався — більше не пишемо в цей канал."""
    if row['channel'] == 'telegram':
        db.ex('UPDATE customers SET tg_chat_id=NULL, updated_at=? WHERE tg_chat_id=?', (db.now(), row['recipient']))
    elif row['channel'] == 'viber':
        db.ex('UPDATE customers SET viber_subscribed=0, updated_at=? WHERE viber_user_id=?', (db.now(), row['recipient']))


def worker(stop):
    while not stop.is_set():
        try:
            process_once()
        except Exception as e:
            db.log_error('outbox', str(e))
        stop.wait(1.0)


def start(stop):
    t = threading.Thread(target=worker, args=(stop,), daemon=True, name='outbox')
    t.start()
    return t
