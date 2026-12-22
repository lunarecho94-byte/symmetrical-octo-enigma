# -*- coding: utf-8 -*-
"""Однаковий вигляд фото товарів: прибирає однотонні (білі/сірі) смуги по боках або зверху-знизу,
які постачальники додають, щоб зробити фото квадратним, і заповнює місце розмитим продовженням фото —
так само, як у решти фото URBAN (1000×1000 WebP).

  python3 tools/photo_fix.py            — перевірити й виправити всі assets/img/w-*.webp (повторний запуск нічого не псує)
  python3 tools/photo_fix.py --dry      — лише показати, скільки фото має смуги
У коді: trim_bars(im) — обрізати смуги з будь-якого фото перед складанням 1000×1000 (використовує site_sync.square).
"""
import os, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, 'assets', 'img')


def _bars(a):
    g = a.astype(np.int16); H, W, _ = g.shape
    uni = lambda line, ref: (np.abs(line - ref).max(axis=-1) <= 3).mean() > 0.99
    L, R, T, B = 0, W, 0, H
    ref = g[H // 2, 0]
    while L < W // 3 and uni(g[:, L], ref): L += 1
    ref = g[H // 2, W - 1]
    while R > W * 2 // 3 and uni(g[:, R - 1], ref): R -= 1
    ref = g[0, W // 2]
    while T < H // 3 and uni(g[T, :], ref): T += 1
    ref = g[H - 1, W // 2]
    while B > H * 2 // 3 and uni(g[B - 1, :], ref): B -= 1
    m = 0.025
    pillar = T <= 0.003 * H and B >= H * 0.997 and L >= m * W and (W - R) >= m * W
    letter = L <= 0.003 * W and R >= W * 0.997 and T >= m * H and (H - B) >= m * H
    if pillar and R - L > W * 0.15: return (L, 0, R, H)
    if letter and B - T > H * 0.15: return (0, T, W, B)
    return None


def trim_bars(im):
    """Фото без бокових або верхньо-нижніх однотонних смуг (якщо їх немає — те саме фото)."""
    box = _bars(np.asarray(im.convert('RGB')))
    return im.crop(box) if box else im


def compose(im):
    im = im.convert('RGB'); W, H = im.size
    sc = max(1000 / W, 1000 / H)
    bg = im.resize((max(1, round(W * sc)), max(1, round(H * sc))), Image.LANCZOS)
    bg = bg.crop(((bg.width - 1000) // 2, (bg.height - 1000) // 2, (bg.width - 1000) // 2 + 1000, (bg.height - 1000) // 2 + 1000))
    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(40))).enhance(1.05)
    bg = Image.blend(bg, Image.new('RGB', (1000, 1000), 'white'), 0.35)
    s2 = min(1000 / W, 1000 / H)
    fg = im.resize((max(1, round(W * s2)), max(1, round(H * s2))), Image.LANCZOS)
    bg.paste(fg, ((1000 - fg.width) // 2, (1000 - fg.height) // 2))
    return bg


def fix_all(dry=False):
    n = 0
    for f in sorted(os.listdir(IMG)):
        if not f.startswith('w-') or not f.endswith('.webp'): continue
        p = os.path.join(IMG, f)
        im = Image.open(p).convert('RGB')
        box = _bars(np.asarray(im))
        if not box: continue
        n += 1
        if not dry: compose(im.crop(box)).save(p, 'WEBP', quality=82, method=4)
    print(f'Фото зі смугами: {n}' + (' (не змінено)' if dry else ' — виправлено'))
    return n


if __name__ == '__main__':
    sys.exit("Застаріло: з 22.12.2026 фото складає photo_fill.py без розмитих смуг") if "--force" not in sys.argv else fix_all('--dry' in sys.argv)
