"""Mark the Big Swamp box (US 250, Lauderdale Drive, Route 6, Route 288) and its names on an isoscape PNG.

Usage, from the repo root: python3 drafts/henrico-coal/research/tools/big_swamp_marks.py <year> <png in> <png out>
Places every point with `isoscape locate`, so the marks sit where the scene draws the ground.
"""
import json, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

Image.MAX_IMAGE_PIXELS = None
year, src, out = sys.argv[1:4]
R = 'drafts/henrico-coal/research/'
ring = json.load(open(R + 'data/box.geojson'))['features'][0]['geometry']['coordinates'][0]

# lon, lat, text, kind (road, water, place, county)
LABELS = [
    (-77.6405, 37.6632, 'WEST BROAD STREET (US 250)', 'road'),
    (-77.6420, 37.5992, 'PATTERSON AVENUE (ROUTE 6)', 'road'),
    (-77.6648, 37.6300, 'ROUTE 288', 'road'),
    (-77.6405, 37.6212, 'LAUDERDALE DRIVE', 'road'),
    (-77.6515, 37.6400, 'Big Swamp', 'water'),
    (-77.6490, 37.6180, 'Tuckahoe Creek', 'water'),
    (-77.6491, 37.6560, 'Little Tuckahoe Creek', 'water'),
    (-77.6352, 37.6098, 'Copperas Creek', 'water'),
    (-77.6405, 37.6078, 'Coalbrook', 'place'),
    (-77.6370, 37.6025, 'pit field', 'place'),
    (-77.6424, 37.6557, 'Nuckols Farm', 'place'),
    (-77.6600, 37.6230, 'GOOCHLAND', 'county'),
    (-77.6380, 37.6380, 'HENRICO', 'county'),
]

pts = [f'{lon},{lat}' for lon, lat in ring] + [f'{lon},{lat}' for lon, lat, _, _ in LABELS]
res = json.loads(subprocess.run(['node', 'bin/isoscape.js', 'locate', 'big-swamp', '--year', year, '--'] + pts,
                                capture_output=True, text=True, check=True).stdout)
svg = open(src.replace('.png', '.svg')).read(3000)
vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
im = Image.open(src).convert('RGB')
k = im.width / vb[2]
xy = [((r['x'] - vb[0]) * k, (r['y'] - vb[1]) * k) for r in res]
d = ImageDraw.Draw(im)
INK, WATER, RED = (40, 40, 44), (40, 90, 140), (178, 34, 34)
w = max(3, round(im.width / 900))
box = xy[:len(ring)]
for i in range(len(box) - 1):  # a dashed outline
    (x0, y0), (x1, y1) = box[i], box[i + 1]
    n = max(1, int(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 // (w * 4)))
    for s in range(0, n, 2):
        a, b = s / n, min(1, (s + 1) / n)
        d.line([(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a), (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)], fill=RED, width=w)
base = im.width / 3400
F = {'road': ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', round(30 * base)),
     'water': ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-MediumItalic.otf', round(34 * base)),
     'place': ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', round(32 * base)),
     'county': ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', round(40 * base))}
for (lon, lat, text, kind), (x, y) in zip(LABELS, xy[len(ring):]):
    f = F[kind]
    col = WATER if kind == 'water' else RED if kind == 'road' else INK
    l, t, r, b = d.textbbox((0, 0), text, font=f)
    d.text((x - (r - l) / 2, y - (b - t) / 2), text, font=f, fill=col, stroke_width=max(2, round(5 * base)), stroke_fill=(250, 248, 242))
im.save(out)
print(out, im.size)
