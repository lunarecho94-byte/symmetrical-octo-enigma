# -*- coding: utf-8 -*-
"""Фото на всю рамку (22.12.2026, рішення власника: «всі фото однакового розміру, під рамку»).
Замість розмитих смуг по боках — саме фото:
  • верх (куртки, худі, светри, жилети, аксесуари): квадрат вирізається так, щоб річ була в центрі;
  • штани, костюми, повний зріст, яким не вистачає місця: нічого не обрізаємо, а продовжуємо фон у боки.
fill(im, mask, full) — im: фото без смуг (BGR), mask: 0..255 де річ/людина (або None), full: зберегти на всю висоту.
"""
import numpy as np
try: import cv2  # потрібен лише для fill(); для нових фото вистачає simple()
except ImportError: cv2 = None

N = 1000


def fg_box(mask, w, h):
    m = cv2.resize(mask, (w, h)) > 110
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    k, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if k < 2: return None
    big = max(st[1:, 4]); keep = [i for i in range(1, k) if st[i, 4] > big * .08]
    x0 = min(st[i, 0] for i in keep); y0 = min(st[i, 1] for i in keep)
    x1 = max(st[i, 0] + st[i, 2] for i in keep); y1 = max(st[i, 1] + st[i, 3] for i in keep)
    return (x0, y0, x1, y1) if (x1 - x0) * (y1 - y0) > .04 * w * h else None


def smooth_bg(strip):
    """Наскільки фон рівний: 0 — гладкий, більше — фактура чи предмети."""
    s = strip.astype(np.float32); return float(np.abs(s - cv2.GaussianBlur(s, (0, 0), 12)).mean())


def widen(im, need, box, stretch=False):
    """Додати need пікселів ширини фоном: смуга фону біля краю розтягується (рівний фон) або віддзеркалюється (фактура)."""
    h, w = im.shape[:2]; fl, fr = box[0], w - box[2]
    ml, mr = max(0, fl - 10), max(0, fr - 10)
    if ml + mr < 1: return None
    if ml < 14: ml = 0
    if mr < 14: mr = 0
    if not (ml and mr): return None
    left = need // 2 + (w - box[2] - fl) // 2  # щоб річ стала по центру
    left = int(np.clip(left, need * .25, need * .75)); right = need - left
    def side(strip, extra):  # strip: край зліва назовні = стовпець 0
        m = strip.shape[1]
        if stretch or smooth_bg(strip) < 4.5 or m < 40:
            if (m + extra) / m > 9: return None
            x = np.linspace(0, 1, m + extra) ** 1.0 * (m - 1)
            return cv2.remap(strip, np.tile(x.astype(np.float32), (h, 1)), np.tile(np.arange(h, dtype=np.float32)[:, None], (1, m + extra)), cv2.INTER_LINEAR)
        if extra > 2.2 * m: return None
        out = strip
        while out.shape[1] < m + extra: out = np.hstack([strip[:, ::-1] if ((out.shape[1] // m) % 2) else strip, out])
        return out[:, out.shape[1] - (m + extra):]
    L = side(im[:, :ml], left); R = side(im[:, w - mr:][:, ::-1], right)
    if L is None or R is None: return None
    return np.hstack([L, im[:, ml:w - mr], R[:, ::-1]])


def fill(im, mask, full, stretch=False):
    h, w = im.shape[:2]; how = 'crop'
    if w > h:  # горизонтальне: беремо середину
        x = (w - h) // 2; im = im[:, x:x + h]
    elif h > w:
        box = fg_box(mask, w, h) if mask is not None else None
        if box is None: y = (h - w) // 2 if not full else (h - w) // 2; im = im[y:y + w]; how = 'mid'
        else:
            pad = int(.03 * h); y0, y1 = max(0, box[1] - pad), min(h, box[3] + pad); fh = y1 - y0
            if fh <= w:
                y = int(np.clip((y0 + y1) // 2 - w // 2, 0, h - w)); im = im[y:y + w]
            else:
                r = None
                if full or w / h < .6:
                    y1b = y1; part = im[y0:y1b]; r = widen(part, part.shape[0] - w, box, stretch)
                if r is not None: im = r; how = 'wide'
                elif full:  # штани на людині: важливіший низ, комплект: верх
                    y = y0 if full == 'top' else y1 - w; im = im[max(0, y):max(0, y) + w]; how = 'crop-' + str(full)
                else: im = im[y0:y0 + w]; how = 'crop-top'
    s = im.shape[0]
    im = cv2.resize(im, (N, N), interpolation=cv2.INTER_LANCZOS4 if s < N else cv2.INTER_AREA)
    if s < N * .9: im = cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 1.3), -.35, 0)
    return im, how


def simple(im):
    """Нові фото при імпорті (без нейромережі, PIL): рівний фон по боках — продовжуємо його, інакше вирізаємо квадрат із середини."""
    from PIL import Image, ImageFilter
    im = im.convert('RGB'); w, h = im.size
    if w > h: im = im.crop(((w - h) // 2, 0, (w - h) // 2 + h, h))
    elif h > w * 1.02:
        m = max(8, round(w * .07)); a = np.asarray(im).astype(np.float32); need = h - w
        flat = all(np.abs(np.diff(s, axis=1)).mean() < 2.2 and s.std(axis=1).mean() < 7 for s in (a[:, :m], a[:, w - m:]))
        if flat:
            l = need // 2; o = Image.new('RGB', (h, h)); o.paste(im, (l, 0))
            o.paste(im.crop((0, 0, m, h)).resize((m + l, h), Image.BICUBIC), (0, 0))
            o.paste(im.crop((w - m, 0, w, h)).resize((m + need - l, h), Image.BICUBIC), (l + w - m, 0)); im = o
        else: y = round((h - w) * .4); im = im.crop((0, y, w, y + w))
    s = im.size[0]; im = im.resize((N, N), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(1.2, 60, 2)) if s < N * .9 else im
