import numpy as np, sys
from PIL import Image
from pyproj import Transformer
Image.MAX_IMAGE_PIXELS=None
X0,Y0=264200,4172250
t=Transformer.from_crs(4267,26918,always_xy=True)
quads={'Johnsons_Springs':(-77.75,37.625),'Hylas':(-77.75,37.625),'Midlothian':(-77.75,37.5),'Westhampton':(-77.625,37.5),'Glen_Allen':(-77.625,37.625),'Bon_Air':(-77.625,37.5)}
def mask_for(name,shape):
    lon0,lat0=quads[name]
    H,W=shape
    ys,xs=np.mgrid[0:H,0:W]
    X=X0+xs*2+1; Y=Y0-ys*2-1
    inv=Transformer.from_crs(26918,4267,always_xy=True)
    lon,lat=inv.transform(X,Y)
    return (lon>=lon0)&(lon<lon0+0.125)&(lat>=lat0)&(lat<lat0+0.125)
out=None
for f in sys.argv[2:]:
    im=np.array(Image.open(f).convert('RGB'))
    name=[k for k in quads if k in f][0]
    m=mask_for(name,im.shape[:2])
    if out is None: out=np.full_like(im,255)
    out[m]=im[m]
Image.fromarray(out).save(sys.argv[1])
