import rasterio,sys,numpy as np
from rasterio.warp import reproject,Resampling
from rasterio.transform import from_origin
from PIL import Image
X0,Y0=264200,4172250; W,H=9350//2,8250//2
dst_t=from_origin(X0,Y0,2,2)
for f in sys.argv[1:]:
    with rasterio.open(f) as s:
        out=np.zeros((3,H,W),dtype='uint8')
        for b in range(3):
            reproject(rasterio.band(s,b+1),out[b],dst_transform=dst_t,dst_crs='EPSG:26918',resampling=Resampling.bilinear,src_nodata=None,dst_nodata=0)
        cov=(out.sum(0)>0).mean()
        Image.fromarray(out.transpose(1,2,0)).save(f.replace('.tif','_utm2m_w.png'))
        print(f,s.crs,s.width,s.height,'coverage',round(cov,3))
