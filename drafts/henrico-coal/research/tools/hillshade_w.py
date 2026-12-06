import numpy as np, rasterio, glob
from rasterio.merge import merge
from scipy import ndimage
from PIL import Image
srcs=[rasterio.open(f) for f in sorted(glob.glob('/home/claude/work/lidarw/*.tif'))]
dem,tr=merge(srcs,nodata=-9999)
dem=dem[0].astype('float32'); dem[dem<-1000]=np.nan
prof=srcs[0].profile; prof.update(height=dem.shape[0],width=dem.shape[1],transform=tr,compress='deflate',nodata=np.nan,predictor=3)
with rasterio.open('/home/claude/work/lidarw/dem_1m.tif','w',**prof) as o: o.write(dem,1)
z=np.nan_to_num(dem,nan=np.nanmean(dem))
gy,gx=np.gradient(z)
slope=np.arctan(np.hypot(gx,gy)); asp=np.arctan2(-gx,gy)
def hs(az,alt):
    az=np.radians(360-az+90); alt=np.radians(alt)
    return np.sin(alt)*np.cos(slope)+np.cos(alt)*np.sin(slope)*np.cos(az-asp)
# multidirectional: weighted 4 azimuths
m=(hs(315,35)*0.4+hs(270,35)*0.2+hs(0,35)*0.2+hs(225,35)*0.2)
m=np.clip(m,0,1)
Image.fromarray((m*255).astype('uint8')).save('/home/claude/work/lidarw/hillshade_md_1m.png')
# local relief model
sm=ndimage.gaussian_filter(z,15)
lrm=z-sm
np.save('/home/claude/work/lidarw/lrm.npy',lrm.astype('float32'))
l=np.clip((lrm+1.5)/3,0,1)
Image.fromarray((l*255).astype('uint8')).save('/home/claude/work/lidarw/lrm_1m.png')
print(dem.shape,tr,np.nanmin(dem),np.nanmax(dem))
