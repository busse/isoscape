import numpy as np, rasterio
from scipy import ndimage
from PIL import Image
dem=rasterio.open('/home/claude/work/lidar/dem_1m.tif').read(1)
z=np.where(np.isnan(dem),np.nanmean(dem),dem)
gy,gx=np.gradient(z*3)  # 3x exaggeration
slope=np.arctan(np.hypot(gx,gy)); asp=np.arctan2(-gx,gy)
def hs(az,alt):
    az=np.radians(360-az+90); alt=np.radians(alt)
    return np.sin(alt)*np.cos(slope)+np.cos(alt)*np.sin(slope)*np.cos(az-asp)
h=np.clip(hs(315,40)*0.5+hs(45,40)*0.25+hs(225,40)*0.25,0,1)
lrm=z-ndimage.gaussian_filter(z,10)
t=np.clip(lrm/1.5,-1,1)
r=np.where(t>0,1,1+t); g=1-np.abs(t)*0.8; b=np.where(t<0,1,1-t)
rgb=np.stack([r,g,b],-1)*(0.35+0.65*h[...,None])
Image.fromarray((np.clip(rgb,0,1)*255).astype('uint8')).save('/home/claude/work/lidar/viz_lrm_hs_1m.png')
