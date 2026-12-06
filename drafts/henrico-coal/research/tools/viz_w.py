import numpy as np, rasterio
from scipy import ndimage
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
dem=rasterio.open('/home/claude/work/lidarw/dem_1m.tif').read(1).astype('float32')
m=np.nanmean(dem); H,W=dem.shape
out=np.zeros((H,W,3),dtype='uint8'); pad=60
for x0 in range(0,W,2500):
    a=max(0,x0-pad); b=min(W,x0+2500+pad)
    z=np.where(np.isnan(dem[:,a:b]),m,dem[:,a:b]).astype('float32')
    gy,gx=np.gradient(z*3)
    slope=np.arctan(np.hypot(gx,gy)); asp=np.arctan2(-gx,gy); del gx,gy
    def hs(az,alt):
        az=np.radians(360-az+90); alt=np.radians(alt)
        return np.sin(alt)*np.cos(slope)+np.cos(alt)*np.sin(slope)*np.cos(az-asp)
    h=np.clip(hs(315,40)*0.5+hs(45,40)*0.25+hs(225,40)*0.25,0,1).astype('float32')
    t=np.clip((z-ndimage.gaussian_filter(z,10))/1.5,-1,1).astype('float32')
    r=np.where(t>0,1,1+t); g=1-np.abs(t)*0.8; bl=np.where(t<0,1,1-t)
    sh=(0.35+0.65*h)
    blk=(np.stack([r*sh,g*sh,bl*sh],-1)*255).clip(0,255).astype('uint8')
    out[:,x0:min(W,x0+2500)]=blk[:,x0-a:x0-a+min(2500,W-x0)]
Image.fromarray(out).save('/home/claude/work/lidarw/viz_lrm_hs_1m.png')
