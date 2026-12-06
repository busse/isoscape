import json,sys
from shapely.geometry import LineString,box,Point,mapping
from shapely.ops import unary_union,transform
from pyproj import Transformer
d=json.load(open(sys.argv[1]))
fw=Transformer.from_crs(4326,32618,always_xy=True).transform
bw=Transformer.from_crs(32618,4326,always_xy=True).transform
lines=[]
for e in d['elements']:
    lines.append(transform(fw,LineString([(g['lon'],g['lat']) for g in e['geometry']])))
u=unary_union(lines).buffer(30)
c=transform(fw,Point(-77.655,37.63))
area=transform(fw,box(-77.70,37.58,-77.60,37.68)).difference(u)
parts=[g for g in getattr(area,'geoms',[area]) if g.contains(c)]
p=parts[0].buffer(30).simplify(5)
print('area km2',p.area/1e6)
g=transform(bw,p)
print(g.bounds)
json.dump({"type":"FeatureCollection","features":[{"type":"Feature","properties":{"name":"Henrico coal box: US 250, Lauderdale Dr, VA 6, VA 288 (road centerlines, OSM 2026-12-06)"},"geometry":mapping(g)}]},open(sys.argv[2],'w'))
