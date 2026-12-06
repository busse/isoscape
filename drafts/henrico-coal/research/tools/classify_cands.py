import json,math
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union,transform
from shapely.strtree import STRtree
from pyproj import Transformer
fw=Transformer.from_crs(4326,26918,always_xy=True).transform
B=json.load(open('/mnt/user-data/uploads/ISO-TEST/isoscape-work/henrico-coal/raw/osm-buildings-2026-12-06.json'))['elements']
geoms=[]
for e in B:
    g=e.get('geometry')
    if g and len(g)>=4: geoms.append(transform(fw,Polygon([(p['lon'],p['lat']) for p in g])).buffer(20))
O=json.load(open('/home/claude/work/osm2.json'))['elements']
for e in O:
    t=e.get('tags',{})
    if 'highway' in t and e.get('geometry') and len(e['geometry'])>1 and t['highway'] not in ('path','footway','track','bridleway','cycleway'):
        geoms.append(transform(fw,LineString([(p['lon'],p['lat']) for p in e['geometry']])).buffer(14))
dev=STRtree(geoms)
aml=[]
for p in json.load(open('/home/claude/work/aml/L1.geojson'))['features']:
    x,y=fw(*p['geometry']['coordinates']); aml.append((x,y,p['properties']['FeatureID'] or 'unnumbered '+p['properties']['FeatureType'],p['properties']['FeatureType']))
c=json.load(open('/home/claude/work/lidar/cands_raw.json'))
sel=[o for o in c if (o['kind']=='pit' and o['lrm_m']<-1.0 and o['area_m2']>=12) or (o['kind']=='mound' and o['lrm_m']>1.0 and o['area_m2']>=25)]
for o in sel:
    pt=Point(o['x'],o['y'])
    o['developed']=any(geoms[i].contains(pt) for i in dev.query(pt))
    best=min(aml,key=lambda a:math.hypot(a[0]-o['x'],a[1]-o['y']))
    o['nearest_aml']=best[2]; o['nearest_aml_m']=round(math.hypot(best[0]-o['x'],best[1]-o['y']),1)
json.dump(sel,open('/home/claude/work/lidar/cands_sel.json','w'))
from collections import Counter
print(len(sel),Counter((o['kind'],o['inside'],o['developed']) for o in sel))
print('within 30 m of AML',sum(o['nearest_aml_m']<30 for o in sel))
