"""Розбір текстового Telegram-сповіщення про замовлення (запасний шлях — основний: структуровані дані з сайту).
Підтримує старий формат («⚡ Нове замовлення (купити в 1 клік) • Товар, розмір XXL (арт. 0093) × 1 = 1499 грн ...»)
і поточний («🔥 НОВЕ ЗАМОВЛЕННЯ #UG-123456 ... Розмір: | Арт: | К-сть: »)."""
import html
import re


def _strip(t):
    t = re.sub(r'<[^>]+>', '', t or '')
    return html.unescape(t)


def parse(text):
    t = _strip(text)
    o = {'items': [], 'source': 'telegram'}
    m = re.search(r'#\s*(UG-\d{6}(?:-\d+)?)', t)
    if m:
        o['order_id'] = m.group(1)
    # старий формат: • Назва, розмір XXL (арт. 0093) × 1 = 1499 грн
    for m in re.finditer(r'•\s*(.+?),\s*розмір\s*([^\s(]+)\s*\(арт\.\s*([^)]+)\)\s*[×x]\s*(\d+)\s*=\s*([\d\s]+)\s*грн', t):
        qty = int(m.group(4))
        o['items'].append({'name': m.group(1).strip(), 'size': m.group(2), 'article': m.group(3).strip(), 'qty': qty,
                           'price': int(re.sub(r'\D', '', m.group(5))) // max(1, qty)})
    # новий формат: • Назва \n Розмір: L | Арт: X | К-сть: 1 шт. | 1 600 ₴
    for m in re.finditer(r'•\s*([^\n]+)\n\s*Розмір:\s*([^|\n]+)\|\s*Арт:\s*([^|\n]+)\|\s*К-сть:\s*(\d+)[^|\n]*\|\s*([\d\s ]+)', t):
        qty = int(m.group(4))
        o['items'].append({'name': m.group(1).strip(), 'size': m.group(2).strip(), 'article': m.group(3).strip(), 'qty': qty,
                           'price': int(re.sub(r'\D', '', m.group(5))) // max(1, qty)})
    for key, pat in (('name', r"(?:Імʼя|Ім'я|Имя|Клієнт):\s*([^\n]+)"), ('phone', r'Телефон:\s*([+\d\s()\-]+)'),
                     ('comment', r'Коментар:\s*([^\n]+)')):
        m = re.search(pat, t)
        if m:
            o[key] = m.group(1).strip()
    m = re.search(r'НП:\s*([^\n]+)', t)
    if m:
        parts = m.group(1).split('Відділення', 1)
        o['city'] = parts[0].strip(' ,')
        o['warehouse'] = ('Відділення' + parts[1]).strip() if len(parts) > 1 else ''
    else:
        mc, mw = re.search(r'Місто:\s*([^\n]+)', t), re.search(r'Нова Пошта:\s*([^\n]+)', t)
        if mc:
            o['city'] = mc.group(1).strip()
        if mw:
            o['warehouse'] = mw.group(1).strip()
    o['no_call'] = bool(re.search(r'НЕ ТЕЛЕФОНУВАТИ|без дзвінка', t, re.I))
    utm = re.findall(r'(utm_\w+):\s*([^\n]+)', t)
    if utm:
        o['utm'] = '\n'.join(f'{k}: {v.strip()}' for k, v in utm)
    return o
