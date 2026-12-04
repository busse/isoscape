"""Bundle every layer for the review map into one JS file (map/map-data.js).
Run from drafts/richmond-underground: python3 -I research/tools/build_map_data.py"""
import json, os, base64
R = 'research'; D = R + '/data/'
REPO = os.path.abspath('../..')
def L(p): return json.load(open(p))
def rnd(c):
    return [rnd(x) for x in c] if isinstance(c[0], list) else [round(c[0], 6), round(c[1], 6)]
def slim(fc, keep=None):
    out = []
    for f in fc['features']:
        if not f.get('geometry'): continue
        g = dict(f['geometry']); g['coordinates'] = rnd(g['coordinates'])
        p = f.get('properties') or {}
        if keep: p = {k: p.get(k) for k in keep if p.get(k) not in (None, '')}
        out.append({'type': 'Feature', 'geometry': g, 'properties': p})
    return {'type': 'FeatureCollection', 'features': out}
layers = {}
layers['features'] = L(R + '/features.json')['features']
layers['osm'] = slim(L(D + 'osm-below-grade-from-caches.geojson'), ['osm', 'name', 'tunnel', 'layer', 'waterway', 'highway', 'railway', 'covered'])
layers['cityTunnel'] = slim(L(D + 'city-tunnel-cso4-5-full-layer.geojson'), ['Layer', 'Entity'])
layers['cso'] = slim(L(D + 'city-cso-outfalls.geojson'), ['CSO_NUMBER', 'NAME', 'total_2013', 'perc_2013'])
layers['streams'] = slim(L(D + 'city-stream-lines-shockoe-cannons-gillies-almond.geojson'), ['StreamName'])
layers['nhd'] = slim(L(D + 'usgs-nhd-james-and-basin-streams.geojson'), ['gnis_name'])
layers['shbg'] = slim(L(D + 'city-shockoe-hill-burying-ground-district.geojson'))
layers['fifth'] = slim(L(D + 'city-5th-street-cemetery.geojson'))
layers['trolley'] = slim(L(D + 'city-trolley-map-1930.geojson'))
layers['aml'] = slim(L(D + 'va-energy-aml-points-raw.geojson'), ['FeatureID', 'FeatureType', 'Priority', 'Comment', 'Reclaimed'])
# history file items already traced in the repo
h = L(os.path.join(REPO, 'history/richmond-downtown.json'))['features']
hist = []
for f in h:
    if f['id'] in ('great-basin', 'great-basin-1886', 'basin-slip-1886', 'kanawha-canal-west', 'kanawha-canal-1886', 'shockoe-creek', 'church-hill-tunnel-approach', 'rp-byrd-street-approach'):
        g = {'type': 'Polygon', 'coordinates': [f['ring'] + [f['ring'][0]]]} if 'ring' in f else {'type': 'LineString', 'coordinates': f['line']}
        hist.append({'type': 'Feature', 'geometry': g, 'properties': {'name': f['name'], 'years': f"{f['from']}-{f['to']}", 'note': f.get('note', '')}})
layers['history'] = {'type': 'FeatureCollection', 'features': hist}
# basemap from isoscape OSM caches: water, major roads, rail, buildings? (water+roads+rail only)
base = {'water': [], 'roads': [], 'rail': []}
seen = set()
for fn in ('data/richmond-i195-rocketts/osm.json', 'data/richmond-downtown/osm.json', 'data/broad-belvidere/osm.json'):
    for e in L(os.path.join(REPO, fn))['elements']:
        if e['type'] != 'way' or 'geometry' not in e or e['id'] in seen: continue
        t = e.get('tags', {}); cs = [[round(q['lon'], 5), round(q['lat'], 5)] for q in e['geometry'] if q]
        if len(cs) < 2: continue
        if t.get('natural') == 'water' or t.get('waterway') == 'riverbank' or t.get('water'):
            if cs[0] == cs[-1]: base['water'].append(cs); seen.add(e['id'])
        elif t.get('highway') in ('motorway', 'trunk', 'primary', 'secondary', 'tertiary', 'residential', 'unclassified'):
            base['roads'].append([1 if t['highway'] in ('motorway', 'trunk', 'primary') else 0, cs]); seen.add(e['id'])
        elif t.get('railway') in ('rail',):
            base['rail'].append(cs); seen.add(e['id'])
layers['base'] = base
imgs = {}
for k, p in (('chProfile', 'casestudy/2026-12-03-03-feature-research/church-hill-tunnel-ground-profile-r1.png'), ('haer', 'casestudy/2026-12-03-03-feature-research/haer-va23-sheet2-section-elevation.png')):
    imgs[k] = 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
layers['images'] = imgs
os.makedirs('map', exist_ok=True)
s = 'window.UG=' + json.dumps(layers, separators=(',', ':')) + ';'
open('map/map-data.js', 'w').write(s)
print(len(s) // 1024, 'KB;', {k: (len(v['features']) if isinstance(v, dict) and 'features' in v else '') for k, v in layers.items() if k != 'features'}, 'base', {k: len(v) for k, v in base.items()})
