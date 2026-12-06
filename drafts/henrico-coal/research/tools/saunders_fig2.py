import json, numpy as np
from PIL import Image, ImageDraw, ImageFont
F=ImageFont.load_default(size=17); F2=ImageFont.load_default(size=20)
def txt(d,xy,t,c,f=None):
    f=f or F
    for dx in (-2,-1,0,1,2):
        for dy in (-2,-1,0,1,2): d.text((xy[0]+dx,xy[1]+dy),t,fill=(255,255,255),font=f)
    d.text(xy,t,fill=c,font=f)
from pyproj import Transformer
Image.MAX_IMAGE_PIXELS=None
fw=Transformer.from_crs(4326,26918,always_xy=True)
X0,Y0=264200,4172250
# frame: 700 x 700 m around the fitted Saunders point
cx,cy=fw.transform(-77.6382,37.6298); S=700; R=1.0  # 1 m/px
fx0,fy1=cx-S/2,cy+S/2
def topx(lon,lat):
    x,y=fw.transform(lon,lat); return ((x-fx0)/R,(fy1-y)/R)
# panel A: lidar
viz=Image.open('lidarw/viz_lrm_hs_1m.png').crop((int(fx0-X0),int(Y0-fy1),int(fx0-X0)+S,int(Y0-fy1)+S))
# panel B: USGS 1963-64 (2 m grid, same origin)
u=Image.open('topo/mosaicw_1963_64.png').convert('RGB')
usgs=u.crop((int((fx0-X0)/2),int((Y0-fy1)/2),int((fx0-X0)/2)+S//2,int((Y0-fy1)/2)+S//2)).resize((S,S),Image.LANCZOS)
# panel C: Brymer warped by the similarity fit
P={'g':(3612,1691),'c':(10886,1711),'d':(8474,1885)}
G={'g':(-77.637601,37.625371),'c':(-77.6385118,37.6087583),'d':(-77.639757,37.614553)}
src=np.array([complex(*P[k]) for k in P]); dst=np.array([complex(*fw.transform(*G[k])) for k in P])
A=np.vstack([src,np.ones(3)]).T; (a,b),*_=np.linalg.lstsq(A,dst,rcond=None)
br=np.array(Image.open('/mnt/user-data/uploads/ISO-TEST/isoscape-work/henrico-coal/maps/lva1896_half.jpg').convert('RGB'))
ys,xs=np.mgrid[0:S,0:S]; Z=(fx0+xs*R)+1j*(fy1-ys*R); z=(Z-b)/a
u_=np.clip(z.real.astype(int),0,br.shape[1]-1); v_=np.clip(z.imag.astype(int),0,br.shape[0]-1)
inside=(z.real>=0)&(z.real<br.shape[1])&(z.imag>=0)&(z.imag<br.shape[0])
bw_=br[v_,u_]; bw_[~inside]=255
brym=Image.fromarray(bw_.astype('uint8'))
O=json.load(open('osm2.json'))['elements']
def overlay(im,roads=True,light=False):
    im=im.convert('RGB'); d=ImageDraw.Draw(im)
    if roads:
        for e in O:
            t=e.get('tags',{})
            if 'highway' in t and e.get('geometry') and t['highway'] not in ('footway','path','service'):
                d.line([topx(g['lon'],g['lat']) for g in e['geometry']],fill=(90,90,90) if not light else (255,255,255),width=1)
            if t.get('name')=='Discovery United Methodist Church' and e.get('geometry'):
                d.line([topx(g['lon'],g['lat']) for g in e['geometry']],fill=(0,140,0),width=3)
    pts=[('Saunders Shaft, fitted 1896 map',-77.638305,37.63089,(255,110,0)),
         ('Old Shaft (red ring, 1896)',-77.638128,37.627685,(255,110,0)),
         ('Shaft, no bldgs (1896)',-77.638403,37.632437,(255,110,0)),
         ('AML Ch 1: reclaimed shaft (California Dr)',-77.638066,37.629552,(0,70,255)),
         ('Gayton Rd x Lauderdale Dr',-77.6383728,37.6321178,(0,0,0))]
    for n,lo,la,c in pts:
        x,y=topx(lo,la); d.ellipse([x-7,y-7,x+7,y+7],outline=c,width=3); txt(d,(x+11,y-9),n,c)
    x,y=topx(-77.638305,37.63089); d.ellipse([x-120,y-120,x+120,y+120],outline=(255,110,0),width=1)
    return im
panels=[(overlay(viz),'3DEP lidar 2019-20, local relief over hillshade'),(overlay(usgs),'USGS 1:24,000 Glen Allen 1963 / Bon Air 1964'),(overlay(brym,light=False),'Brymer blueprint, March 10, 1896 (LVA), fitted; North up here')]
W=S*3+40; out=Image.new('RGB',(W,S+60),'white'); d=ImageDraw.Draw(out)
for i,(p,t) in enumerate(panels):
    out.paste(p,(i*(S+20),55)); txt(d,(i*(S+20)+4,26),t,(0,0,0),F2)
txt(d,(4,2),'Saunders Shaft: where the 1896 map puts it. 700 m frames, north up, 1 px = 1 m. Orange: fitted 1896 features (ring = +/-120 m). Blue: state AML point. Green: Discovery UMC footprint (OSM).',(0,0,0),F2)
out.save('/home/claude/isoscape/drafts/henrico-coal/casestudy/2026-12-06-05-widened/09-saunders-three-panels-round2.png')
print(out.size)
