import json,sys,numpy as np
from PIL import Image,ImageDraw
from pyproj import Transformer
Image.MAX_IMAGE_PIXELS=None
X0,Y0=264200,4172250
t=Transformer.from_crs(4326,26918,always_xy=True)
def px(lon,lat):
    x,y=t.transform(lon,lat); return x-X0, Y0-y
def draw(src,out,crop=None,scale=1.0,aml=True,box=True,cands=None,labels=False,extra=None):
    im=Image.open(src).convert('RGB')
    if crop: im=im.crop(crop)
    ox,oy=(crop[0],crop[1]) if crop else (0,0)
    if scale!=1: im=im.resize((int(im.width*scale),int(im.height*scale)),Image.LANCZOS)
    d=ImageDraw.Draw(im)
    f=lambda p:((p[0]-ox)*scale,(p[1]-oy)*scale)
    if box:
        b=json.load(open('/home/claude/work/box_wide.geojson'))['features'][0]['geometry']['coordinates'][0]
        d.line([f(px(*c)) for c in b],fill=(255,0,0),width=max(1,int(3*scale*2)))
    if aml:
        for L,col in ((1,(0,90,255)),):
            for p in json.load(open('/home/claude/work/aml/L1.geojson'))['features']:
                x,y=f(px(*p['geometry']['coordinates'])); r=max(3,6*scale)
                d.ellipse([x-r,y-r,x+r,y+r],outline=col,width=2)
                if labels and p['properties']['FeatureID']: d.text((x+r+1,y-r),p['properties']['FeatureID'],fill=col)
    if cands:
        for c in cands:
            x,y=f((c['px'],c['py'])); r=max(3,5*scale)
            col=(0,170,0) if c['kind']=='mound' else (255,140,0)
            d.rectangle([x-r,y-r,x+r,y+r],outline=col,width=2)
            if labels: d.text((x+r+1,y),c['id'],fill=col)
    if extra:
        for (lon,lat,txt,col) in extra:
            x,y=f(px(lon,lat)); d.text((x,y),txt,fill=col)
    im.save(out)
if __name__=='__main__':
    draw('/home/claude/work/lidar/hillshade_md_1m.png','/home/claude/work/lidar/ov_all.png',scale=0.16)
