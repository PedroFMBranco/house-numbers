#!/usr/bin/env python3
"""Put the city data into src/page.html and write docs/index.html, which works on its own."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CITIES = ['venice', 'amsterdam', 'san-francisco', 'paris', 'buenos-aires']

page = (ROOT / 'src/page.html').read_text()
assert page.count('/*CITIES*/') == 1
data = '[' + ','.join((ROOT / f'data/{c}.json').read_text() for c in CITIES) + ']'
out = ROOT / 'docs/index.html'
out.write_text(page.replace('/*CITIES*/', data))
print(f'{out.relative_to(ROOT)}: {out.stat().st_size // 1024} KB')
