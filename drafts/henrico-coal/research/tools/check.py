"""Checks before handing over. Run from research/."""
import json, re, glob
from shapely.geometry import shape
from shapely.ops import transform
from pyproj import Transformer
fw = Transformer.from_crs(4326, 26918, always_xy=True).transform
box = transform(fw, shape(json.load(open('data/box-wide.geojson'))['features'][0]['geometry']))
gj = json.load(open('gazetteer.geojson'))
bad = []
for f in gj['features']:
    g = transform(fw, shape(f['geometry'])); p = f['properties']
    inside = box.intersects(g)
    if p['box'] == 'inside' and not inside: bad.append(('marked inside but outside', p['id']))
    if p['box'] != 'inside' and inside and not p['box'].startswith('edge (named'): bad.append(('inside but marked outside', p['id']))
print('geojson features', len(gj['features']), 'box marking faults', bad)
gz = json.load(open('gazetteer.json'))['features']
mine = [f for f in gz if any(k in f['kind'] for k in ('shaft', 'opening', 'pit', 'slope', 'depression'))]
nocoord = [f['id'] for f in mine if not f['location'].get('lat')]
print('mine features', len(mine), 'without coordinates:', nocoord)
ids = set(re.findall(r'^\| ([a-z0-9-]+(?:, [a-z0-9-]+)*) \|', open('sources.md').read(), re.M))
known = set(i.strip() for s in ids for i in s.split(','))
used = set(s['id'] for f in gz for s in f['sources'])
print('source ids used but not listed:', sorted(used - known))
for fn in glob.glob('*.md') + ['../outline.md']:
    t = open(fn).read()
    for w in ('wikipedia', 'wikitree', 'miningquiz', 'hmdb', 'reddit'):
        for m in re.finditer(w, t, re.I):
            line = t[max(0, t.rfind('\n', 0, m.start())):t.find('\n', m.end())]
            print('mention', fn, w, '::', line.strip()[:140])
