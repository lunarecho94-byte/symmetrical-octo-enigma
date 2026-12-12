# -*- coding: utf-8 -*-
"""Бренди магазину URBAN і розпізнавання бренду в назві товару постачальника.

Правило публікації брендового товару (рішення власника 13.12.2026):
  товар з назвою бренду потрапляє на сайт ЛИШЕ якщо для нього є запис у tools/data/brand_proofs.json
  (підтвердження оригінальності від постачальника). Без підтвердження — у чергу tools/data/pending_brand.json,
  на сайті не публікується і за оригінал не видається.
"""
import re

# slug → (назва на сайті, регулярний вираз для пошуку в назві/описі постачальника)
BRANDS = {
    'nike':             ('Nike',            r'\bnike\b|найк'),
    'adidas':           ('Adidas',          r'\badidas\b|адідас|адидас'),
    'puma':             ('Puma',            r'\bpuma\b|пума'),
    'new-balance':      ('New Balance',     r'new\s*balance|\bnb\s?\d{3}\b'),
    'the-north-face':   ('The North Face',  r'north\s*face|\btnf\b'),
    'columbia':         ('Columbia',        r'columbia|columbua|коламбія'),
    'tommy-hilfiger':   ('Tommy Hilfiger',  r'tommy|hilfiger'),
    'calvin-klein':     ('Calvin Klein',    r'calvin|\bck\b'),
    'lacoste':          ('Lacoste',         r'lacoste|лакост'),
    'hugo-boss':        ('Hugo Boss',       r'\bhugo\b|\bboss\b|\bhug\b'),
    'jordan':           ('Jordan',          r'\bjordan\b|джордан'),
    'reebok':           ('Reebok',          r'reebok|рібок'),
    'champion':         ('Champion',        r'champion'),
    'ea7':              ('EA7',             r'\bea7\b|emporio\s*armani\s*ea7'),
}

# Інші бренди, які трапляються в асортименті постачальників. Їх не продаємо без підтвердження,
# але й не публікуємо як «без бренду» — щоб чужий бренд не потрапив на сайт непомітно.
OTHER_BRANDS = r'moncler|armani|stone\s*island|ralph|polo\b|loro|burberry|burb\b|monc\b|guess|diesel|amiri|palm\s*angels|stussy|стуссі|supreme|bape|corteiz|trapstar|vetements|carhartt|кархарт|arc.?teryx|patagonia|prada|dior|gucci|guc\b|balenc|chrome\s*hearts|karl|lagerfeld|valentino|canada\s*goose|c\.?\s*p\.?\s*company|marcelo\s*burlon|miu\b|celine|brunello|stefano|vivienne|lonsdale|sad\s*boyz|converse|dickies|levi|under\s*armour|kappa|salomon|merrell|ugg\b|vans\b|ami\b|mertra|alo\b|saint\b|dolce|chrom\b|polar\b|полар|manto|terrex|new\s*york|\bny\b'

_RX = {k: re.compile(v[1], re.I) for k, v in BRANDS.items()}
_OTHER = re.compile(OTHER_BRANDS, re.I)

def detect(text):
    """Повертає (slug бренду зі списку або None, чи згадано інший сторонній бренд)."""
    t = text or ''
    for slug, rx in _RX.items():
        if rx.search(t):
            return slug, False
    return None, bool(_OTHER.search(t))

def name(slug):
    return BRANDS[slug][0] if slug in BRANDS else ''
