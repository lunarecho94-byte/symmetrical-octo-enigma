# -*- coding: utf-8 -*-
"""Автооновлення каталогу URBAN (запускає launchd кожні 2 години, див. tools/com.urban.catalog-auto.plist).

1. Шукає новий файл бази MyDrop: ~/urbangrid-site/scratch/mydrop-base*.json або ~/Downloads/mydrop-base*.json
   (вивантаження URBAN_BASE() з кабінету MyDrop). Папка scratch — основна: macOS не дає фоновим програмам
   читати «Завантаження» без окремого дозволу, тому звідти файл може бути не видно (13.12.2026).
2. Якщо файл новіший за оброблений раніше → python3 tools/urban.py base <файл>:
   наявність, розміри й закупівельні ціни; ціна на сайті = закупівля + націнка (tools/data/settings.json);
   товару немає у постачальника → ховається з каталогу (сторінка лишається), розмір закінчився → зникає з вибору.
3. Відправляє зміни на сайт (site_sync.py deploy) — ЛИШЕ якщо змінилися тільки залишки й ціни.
   Якщо в панелі є інші невідправлені зміни власника, автооновлення сайт не чіпає і пише про це в журнал панелі.
Нові товари автоматично НЕ публікуються — це робить власник у панелі. Брендові без підтвердження не публікуються ніколи.
0. Telegram (з 13.12.2026): раз на день між 10:00 і 21:00 — 10 постів товарів сайту в канал @urbangrid_ua (tools/tg_post.py daily).
"""
import glob, json, os, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'tools', 'data')
STATE = os.path.expanduser('~/.urban-auto-state.json')
LOCK = os.path.join(ROOT, '.catalog.lock')
LOG = os.path.join(DATA, 'panel_log.jsonl')
BASES = os.path.expanduser('~/urban-backups/mydrop-bases')
INBOXES = [os.path.join(ROOT, 'scratch'), os.path.expanduser('~/Downloads')]
AUTO_FILES = {'tools/auto_update.py', 'tools/data/tg_posted.json', 'tools/data/stock.json', 'tools/data/mydrop_db.json', 'tools/reports/brands_items.csv',
              'tools/reports/brands_summary.csv', 'tools/data/panel_log.jsonl'}


def log(**kw):
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(json.dumps({'at': time.strftime('%Y-%m-%d %H:%M:%S'), 'action': 'auto', 'ids': [], **kw}, ensure_ascii=False) + '\n')
    print(time.strftime('%F %T'), kw)


def changed():
    out = subprocess.run(['git', 'status', '--porcelain'], cwd=ROOT, capture_output=True, text=True).stdout
    return {l[3:] for l in out.splitlines() if l.strip()}


def telegram_daily():
    try:
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import tg_post
        out = tg_post.daily()
        if out:
            log(note='; '.join(out)[-400:])
    except Exception as e:
        log(note=f'Telegram: помилка щоденних постів — {e}')


def main():
    telegram_daily()
    files = []
    for d in INBOXES:
        try:
            os.listdir(d)
        except PermissionError:
            print('Немає доступу до папки', d, '(macOS не дозволяє фоновій програмі її читати)')
            continue
        except FileNotFoundError:
            continue
        files += glob.glob(os.path.join(d, 'mydrop-base*.json'))
    files.sort(key=os.path.getmtime)
    if not files:
        return print('Немає файлу mydrop-base*.json ні в scratch, ні в Завантаженнях')
    f = files[-1]
    st = json.load(open(STATE)) if os.path.exists(STATE) else {}
    if os.path.getmtime(f) <= st.get('mtime', 0):
        return print('Нової бази немає:', os.path.basename(f))
    if os.path.exists(LOCK) and time.time() - os.path.getmtime(LOCK) < 1800:
        return print('Панель зараз оновлює сайт — спробую наступного разу')
    try:
        json.load(open(f, encoding='utf-8'))['items']
    except Exception as e:
        return log(note=f'файл {os.path.basename(f)} не схожий на базу MyDrop: {e}')
    open(LOCK, 'w').write('auto')
    try:
        subprocess.run(['git', 'pull', '-q', '--ff-only', 'urbangrid_ua', 'main'], cwd=ROOT)
        before = changed() - AUTO_FILES
        r = subprocess.run([sys.executable, 'tools/urban.py', 'base', f], cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            return log(note='помилка оновлення бази: ' + r.stderr[-300:])
        os.makedirs(BASES, exist_ok=True); shutil.copy2(f, os.path.join(BASES, 'auto-' + os.path.basename(f)))
        json.dump({'mtime': os.path.getmtime(f), 'file': f, 'at': time.strftime('%F %T')}, open(STATE, 'w'))
        if before:
            return log(file=os.path.basename(f), note=f'залишки й ціни оновлено локально; сайт не оновлено, бо в панелі є невідправлені зміни ({len(before)}) — натисніть «Оновити сайт»')
        d = subprocess.run([sys.executable, 'tools/site_sync.py', 'deploy', 'Автооновлення залишків і цін з MyDrop'],
                           cwd=ROOT, capture_output=True, text=True, timeout=1500)
        res = json.loads(d.stdout[d.stdout.index('{\n'):]) if '{\n' in d.stdout else {'ok': False, 'log': [d.stderr[-300:]]}
        log(file=os.path.basename(f), version=res.get('version'), ok=res.get('ok'), note='; '.join(res.get('log', []))[-400:])
    finally:
        try: os.remove(LOCK)
        except FileNotFoundError: pass


if __name__ == '__main__':
    main()
