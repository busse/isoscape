"""Pull below-grade features (tunnel=*, layer<0, covered waterways) out of OpenStreetMap JSON
(Overpass `out geom` form) into GeoJSON. Usage: osm_below_grade.py OUT.geojson IN.json [IN.json ...]"""
import json, sys

def below(t):
    lay = t.get('layer', '')
    return ('tunnel' in t and t['tunnel'] != 'no') or lay.startswith('-') or \
        (t.get('covered') == 'yes' and 'waterway' in t) or t.get('location') == 'underground'

out, seen = [], set()
for f in sys.argv[2:]:
    d = json.load(open(f))
    for e in d.get('elements', []):
        t = e.get('tags', {})
        if e.get('type') != 'way' or not below(t) or 'geometry' not in e:
            continue
        if e['id'] in seen:
            continue
        seen.add(e['id'])
        coords = [[round(p['lon'], 7), round(p['lat'], 7)] for p in e['geometry'] if p]
        if len(coords) < 2:
            continue
        geom = {'type': 'LineString', 'coordinates': coords}
        if coords[0] == coords[-1] and len(coords) > 3 and ('building' in t or 'area' in t):
            geom = {'type': 'Polygon', 'coordinates': [coords]}
        out.append({'type': 'Feature', 'geometry': geom,
                    'properties': {'osm': f"way/{e['id']}", **t, '_from': f}})
json.dump({'type': 'FeatureCollection',
           'license': 'ODbL 1.0, (c) OpenStreetMap contributors',
           'features': out}, open(sys.argv[1], 'w'), indent=0)
print(len(out), 'features')
