#!/usr/bin/env python3
"""Turn downloaded addresses into a small data file for the page.

    python3 scripts/pack.py extent LON LAT [KM]                     print the box to download
    python3 scripts/pack.py pack ID LON LAT KM addresses.gpkg       write docs/data/ID.json

Keeps one point per location (a 4000 x 4000 grid over the box) and the leading
digits of its house number. The box is a square KM kilometres wide.
"""
import base64, json, math, random, re, sqlite3, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GRID = 4000


def box(lon, lat, km):
    dy = km / 2 / 111.2
    dx = dy / math.cos(math.radians(lat))
    return lon - dx, lon + dx, lat - dy, lat + dy


def point(blob):
    """x, y of a GeoPackage point: a header, an optional envelope, then WKB."""
    start = 8 + {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}[(blob[3] >> 1) & 7]
    return struct.unpack_from('<dd' if blob[start] == 1 else '>dd', blob, start + 5)


def highest_real(numbers):
    """The last number before a jump of more than 1.5x in the top 1%.

    Typing errors and placeholders (256715, 9998) sit far above the rest."""
    n = sorted(numbers)
    for low, high in zip(n[len(n) * 99 // 100:], n[len(n) * 99 // 100 + 1:]):
        if high > low * 1.5:
            return low
    return n[-1]


def pack(city, lon, lat, km, gpkg):
    x0, x1, y0, y1 = box(lon, lat, km)
    db = sqlite3.connect(f'file:{gpkg}?mode=ro', uri=True)
    table, column = db.execute('select table_name, column_name from gpkg_geometry_columns').fetchone()
    seen, rows = {}, 0
    for blob, number in db.execute(f'select "{column}", number from "{table}"'):
        rows += 1
        x, y = point(blob)
        x, y = round((x - x0) / (x1 - x0) * GRID), round((y1 - y) / (y1 - y0) * GRID)
        if not (0 <= x <= GRID and 0 <= y <= GRID):
            continue
        digits = re.match(r'\s*(\d+)', number or '')
        n = min(int(digits[1]), 65535) if digits else 0
        if (x, y) not in seen or (n and (not seen[x, y] or n < seen[x, y])):
            seen[x, y] = n
    top = highest_real([n for n in seen.values() if n])
    dropped = sum(n > top for n in seen.values())
    points = [(x, y, n if n <= top else 0) for (x, y), n in seen.items()]
    random.Random(1).shuffle(points)
    data = base64.b64encode(b''.join(struct.pack('<HHH', *p) for p in points)).decode()
    out = ROOT / 'docs/data' / f'{city}.json'
    out.write_text(json.dumps({'id': city, 'lon': lon, 'lat': lat, 'km': km, 'raw': rows, 'n': len(points), 'd': data}))
    print(f'{out.name}: {rows} addresses, {len(points)} locations, {sum(p[2] > 0 for p in points)} with a number, highest {top}, {dropped} dropped as errors')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['extent'] and len(a) in (3, 4):
        print('%.5f,%.5f,%.5f,%.5f [EPSG:4326]' % box(float(a[1]), float(a[2]), float(a[3]) if len(a) == 4 else 4))
    elif a[:1] == ['pack'] and len(a) == 6:
        pack(a[1], float(a[2]), float(a[3]), float(a[4]), a[5])
    else:
        sys.exit(__doc__)
