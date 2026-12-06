"""Draw the gazetteer on the isoscape PNG: run `isoscape locate` for every vertex, then mark.
Usage: python3 iso_marks.py <region> <png in> <png out>"""
import json, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import shape
region, src, out = sys.argv[1:4]
R='/home/claude/isoscape/drafts/henrico-coal/research/'
g=json.load(open(R+'gazetteer.json'))['features']
wide=shape(json.load(open(R+'data/box-wide.geojson'))['features'][0]['geometry']).simplify(0.0003)
cty=[shape(f['geometry']) for f in json.load(open(R+'data/tiger-counties-henrico-goochland.geojson'))['features']]
line=cty[0].boundary.intersection(cty[1].boundary).intersection(wide.buffer(0.01))
pts=[]  # (lon,lat)
groups=[]
def add(coords,kind,label=None):
    i=len(pts); pts.extend(coords); groups.append((kind,i,len(coords),label))
add(list(wide.exterior.coords),'outline')
for seg in getattr(line,'geoms',[line]):
    if seg.geom_type=='LineString': add(list(seg.simplify(0.0002).coords),'county')
for f in g:
    G=f['geometry']
    if not G: continue
    if G['type']=='LineString' and ('grade' in f['kind'] or f['id']=='tjrr-1890-line'): add(G['coordinates'],'grade' if 'grade' in f['kind'] else 'line1890')
    elif G['type']=='Point' and f['box']=='inside':
        k=f['kind']
        if f['id'].startswith('aml-') and any(w in k for w in ('opening','pit','spoil','gob')): add([G['coordinates']],'aml')
        elif f['id'] in ('saunders-shaft','coalbrook-slope','marker-hc4','gayton-village') or f['id'].startswith('brymer1896-') and 'shaft' in k:
            add([G['coordinates']],'named',f['name'].split(',')[0].split(':')[0].replace(' on the Brymer map of 1896',''))
args=[f'{lo},{la}' for lo,la in pts]
res=[]
for k in range(0,len(args),200):
    o=subprocess.run(['node','bin/isoscape.js','locate',region,'--']+args[k:k+200],capture_output=True,text=True,cwd='/home/claude/isoscape').stdout
    res+=json.loads(o[o.index('['):])
svg=open(f'/home/claude/isoscape/out/{region}.svg').read(3000)
import re
vb=[float(v) for v in re.search(r'viewBox="([^"]+)"',svg).group(1).split()]
im=Image.open(src).convert('RGB'); s=im.width/vb[2]
P=lambda r:((r['x']-vb[0])*s,(r['y']-vb[1])*s)
d=ImageDraw.Draw(im); F=ImageFont.load_default(size=20)
done=set()
for kind,i,n,label in groups:
    xy=[P(r) for r in res[i:i+n]]
    if kind=='outline': d.line(xy,fill=(200,0,0),width=4)
    elif kind=='county': d.line(xy,fill=(90,90,90),width=2)
    elif kind=='grade': d.line(xy,fill=(120,0,170),width=5)
    elif kind=='line1890': d.line(xy,fill=(160,80,200),width=2)
    elif kind=='aml':
        x,y=xy[0]; d.ellipse([x-5,y-5,x+5,y+5],outline=(0,60,230),width=3)
    elif kind=='named':
        x,y=xy[0]; d.ellipse([x-8,y-8,x+8,y+8],outline=(230,100,0),width=4)
        if label and label not in done:
            done.add(label)
            for dx in (-2,0,2):
                for dy in (-2,0,2): d.text((x+12+dx,y-12+dy),label,fill=(255,255,255),font=F)
            d.text((x+12,y-12),label,fill=(180,60,0),font=F)
d.rectangle([0,0,im.width,58],fill=(255,255,255))
d.text((10,6),'Henrico coal, rough draft (no number; first render): Tuckahoe Creek to Gaskins Road seen from the south; terrain x3; OpenStreetMap buildings and roads; USGS 3DEP ground. Drawn by Chris Busse with isoscape (built with Claude), 2026-12-06.',fill=(0,0,0),font=F)
d.text((10,32),'Red: widened area. Grey: Henrico-Goochland line (Tuckahoe Creek). Purple: railroad grades in the lidar; thin purple: T&JR on the 1890 USGS sheet. Blue: state AML openings, pits and spoil. Orange: named shafts and places.',fill=(0,0,0),font=F)
im.save(out); print(len(pts),'points located', im.size)
