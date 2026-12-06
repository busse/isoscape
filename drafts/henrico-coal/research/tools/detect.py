import numpy as np, json, rasterio
from scipy import ndimage
from shapely.geometry import shape, Point
from shapely.ops import transform
from pyproj import Transformer
X0,Y0=264200,4172250
dem=rasterio.open('/home/claude/work/lidar/dem_1m.tif').read(1)
z=np.where(np.isnan(dem),np.nanmean(dem),dem)
# local relief at two scales
lrm=z-ndimage.gaussian_filter(z,8)
fw=Transformer.from_crs(4326,26918,always_xy=True).transform
bw=Transformer.from_crs(26918,4326,always_xy=True).transform
box=transform(fw,shape(json.load(open('/home/claude/work/box.geojson'))['features'][0]['geometry']))
boxb=box.buffer(250)
# flat water (hydroflattened): slope zero over area -> mask
gy,gx=np.gradient(z); flat=(np.hypot(gx,gy)<0.002)
flat=ndimage.binary_opening(flat,iterations=3)
out=[]
for kind,mask in (('pit',lrm<-0.6),('mound',lrm>0.6)):
    mask&=~ndimage.binary_dilation(flat,iterations=3)
    lab,n=ndimage.label(mask)
    objs=ndimage.find_objects(lab)
    for i,sl in enumerate(objs,1):
        reg=(lab[sl]==i); a=reg.sum()
        if a<6 or a>1500: continue
        h,w=reg.shape
        elong=max(h,w)/max(1,min(h,w))
        fill=a/(h*w)
        if elong>3.5 or fill<0.35: continue   # skip linear (ditches, curbs)
        ys,xs=np.nonzero(reg); cy=ys.mean()+sl[0].start; cx=xs.mean()+sl[1].start
        x=X0+cx+0.5; y=Y0-cy-0.5
        if not boxb.contains(Point(x,y)): continue
        sub=lrm[sl][reg]
        relief=float(sub.min() if kind=='pit' else sub.max())
        # depth relative to rim: max-min of z in a ring
        zz=z[max(0,int(cy)-15):int(cy)+16,max(0,int(cx)-15):int(cx)+16]
        lon,lat=bw(x,y)
        out.append(dict(kind=kind,px=float(cx),py=float(cy),x=round(x,1),y=round(y,1),lon=round(lon,7),lat=round(lat,7),
          area_m2=int(a),diam_m=round(2*np.sqrt(a/np.pi),1),lrm_m=round(relief,2),local_range_m=round(float(zz.max()-zz.min()),2),
          inside=box.contains(Point(x,y))))
json.dump(out,open('/home/claude/work/lidar/cands_raw.json','w'))
from collections import Counter
print(len(out),Counter((o['kind'],o['inside']) for o in out))
