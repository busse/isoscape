"""Big Swamp: the first box (US 250, Lauderdale Drive, Route 6, Route 288) cut out of USGS 1890, Brymer 1896 (fitted), USGS 1936/1943, USGS 1963-64 and 3DEP lidar, each panel also saved alone. Made from strip.py."""
import json, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
from pyproj import Transformer
Image.MAX_IMAGE_PIXELS=None
fw=Transformer.from_crs(4326,26918,always_xy=True)
X0,Y0=264200,4172250
F=ImageFont.load_default(size=18); FS=ImageFont.load_default(size=14)
def txt(d,xy,t,c=(0,0,0),f=F):
    for dx in (-2,0,2):
        for dy in (-2,0,2): d.text((xy[0]+dx,xy[1]+dy),t,fill=(255,255,255),font=f)
    d.text(xy,t,fill=c,font=f)
SRC={'1890':('/home/claude/work/topo/VA_Goochland_188956_1890_125000_geo_utm2m_w.png',2),
     '1943':('/home/claude/work/topo/mosaicw_1936_43.png',2),
     '1963':('/home/claude/work/topo/mosaicw_1963_64.png',2),
     'lidar':('/home/claude/work/lidarw/hillshade_md_1m.png',1),'lrm':('/home/claude/work/lidarw/viz_lrm_hs_1m.png',1)}
cache={}
def grid(key,x0,y1,w,h,res):
    path,r=SRC[key]
    if path not in cache: cache[path]=Image.open(path).convert('RGB')
    im=cache[path]
    box=(int((x0-X0)/r),int((Y0-y1)/r),int((x0-X0+w)/r),int((Y0-y1+h)/r))
    return im.crop(box).resize((int(w/res),int(h/res)),Image.LANCZOS)
# Brymer fit
P={'g':(3612,1691),'c':(10886,1711),'d':(8474,1885)}
G={'g':(-77.637601,37.625371),'c':(-77.6385118,37.6087583),'d':(-77.639757,37.614553)}
src=np.array([complex(*P[k]) for k in P]); dst=np.array([complex(*fw.transform(*G[k])) for k in P])
(a,b),*_=np.linalg.lstsq(np.vstack([src,np.ones(3)]).T,dst,rcond=None)
BR=np.array(Image.open('/mnt/user-data/uploads/ISO-TEST/isoscape-work/henrico-coal/maps/lva1896_half.jpg').convert('RGB'))
def brymer(x0,y1,w,h,res):
    W,H=int(w/res),int(h/res); ys,xs=np.mgrid[0:H,0:W]
    z=((x0+(xs+.5)*res)+1j*(y1-(ys+.5)*res)-b)/a
    ok=(z.real>=0)&(z.real<BR.shape[1])&(z.imag>=0)&(z.imag<BR.shape[0])
    out=np.full((H,W,3),235,'uint8')
    out[ok]=BR[z.imag[ok].astype(int),z.real[ok].astype(int)]
    return Image.fromarray(out)
wb=json.load(open('/home/claude/isoscape/drafts/henrico-coal/research/data/box.geojson'))['features'][0]['geometry']['coordinates'][0]
gz=json.load(open('/home/claude/isoscape/drafts/henrico-coal/research/gazetteer.json'))['features']
def outline(im,x0,y1,res,marks):
    d=ImageDraw.Draw(im)
    P=lambda lo,la:(lambda x,y:((x-x0)/res,(y1-y)/res))(*fw.transform(lo,la))
    d.line([P(*c) for c in wb],fill=(210,0,0),width=3)
    if marks:
        for f in gz:
            g=f['geometry']
            if not g or g['type']!='Point': continue
            if f['id'].startswith('aml-') and 'opening' in f['kind'] or f['id'] in ('saunders-shaft','coalbrook-slope'):
                x,y=P(*g['coordinates']); d.ellipse([x-3,y-3,x+3,y+3],outline=(0,70,255),width=2)
    return im
PANELS=[('1890','USGS Goochland 1:125,000, 1890'),('brymer','Brymer blueprint, March 10, 1896 (LVA), fitted'),('1943','USGS 1:24,000, 1936 and 1943'),('1963','USGS 1:24,000, 1963 and 1964'),('lrm','3DEP lidar: local relief, red high, blue low (today\'s ground)')]
def strip(x0,y1,w,h,res,out,title,marks):
    panes=[]
    for k,lab in PANELS:
        if marks and k=='lidar': k,lab='lrm','3DEP lidar 2019-20: local relief (red high, blue low)'
        im=brymer(x0,y1,w,h,res) if k=='brymer' else grid(k,x0,y1,w,h,res)
        im=outline(im,x0,y1,res,marks and k in ('lidar','lrm'))
        d=ImageDraw.Draw(im); txt(d,(6,6),lab,f=FS if im.width<450 else F); panes.append(im)
    pw,ph=panes[0].size; gap=12
    S=Image.new('RGB',(5*pw+4*gap,ph+48),'white'); d=ImageDraw.Draw(S)
    for i,p in enumerate(panes): S.paste(p,(i*(pw+gap),48))
    txt(d,(4,4),title,f=F)
    txt(d,(4,26),f'North up; {res:g} m per pixel; red = the Big Swamp box (US 250, Lauderdale Drive, Route 6, Route 288). Made in code, 2026-12-06.',f=FS)
    S.save(out); print(out,S.size)
    return panes

import os
D=sys.argv[1]; os.makedirs(D,exist_ok=True)
xs,ys=zip(*[fw.transform(*c) for c in wb])
m=200; x0,y1=min(xs)-m,max(ys)+m; w,h=max(xs)-min(xs)+2*m,max(ys)-min(ys)+2*m
panes=strip(x0,y1,w,h,8,f'{D}/big-swamp-maps-strip.png','Big Swamp then and now: US 250 to Patterson Avenue, Route 288 to Lauderdale Drive',False)
for k,lab in PANELS:
    im=brymer(x0,y1,w,h,4) if k=='brymer' else grid(k,x0,y1,w,h,4)
    im=outline(im,x0,y1,4,False); im.save(f'{D}/big-swamp-{k}.png'); print(k,im.size)
