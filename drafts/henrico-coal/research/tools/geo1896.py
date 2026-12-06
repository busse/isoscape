"""Similarity fit (no mirror) of the 1896 Brymer 'Gayton' blueprint (LVA FL4173537, half-res px)
to AML points for the shafts the inventory names. Prints residuals and transformed features."""
import numpy as np, json, sys
from pyproj import Transformer
fw=Transformer.from_crs(4326,26918,always_xy=True); bw=Transformer.from_crs(26918,4326,always_xy=True)
P={'Gayton Shaft':(3612,1691),'Coalbrook Slope (head)':(10886,1711),'Deep Shaft':(8474,1885),'Air Shaft':(8405,1976),
 'Saunders Shaft':(1212,1438),'Old Shaft (red, near Eggette Plant)':(2615,1595),'Old Shaft, no buildings':(5412,1560),
 'Shaft, no buildings (1 mile to North Gayton)':(535,1358),'Commissary':(4296,1514),'Locomotive House':(4861,1645),
 'Hotel':(7035,2125),'Coke ovens':(10603,1650),'Shaft by fan house, Coalbrook':(11211,2302),'Eggette Plant':(2640,1680),'Old Stone (no buildings)':(5800,1170)}
G={'Gayton Shaft':(-77.637601,37.625371),'Coalbrook Slope (head)':(-77.6385118,37.6087583),'Deep Shaft':(-77.639757,37.614553)}
src=np.array([complex(*P[k]) for k in G]); dst=np.array([complex(*fw.transform(*G[k])) for k in G])
# least squares z' = a*z + b
A=np.vstack([src,np.ones(len(src))]).T
sol,*_=np.linalg.lstsq(A,dst,rcond=None); a,b=sol
print('m/px',round(abs(a),4),'rotation deg',round(np.degrees(np.angle(a)),1))
for k in G:
    r=abs(a*complex(*P[k])+b-complex(*fw.transform(*G[k]))); print('residual',k,round(r,1),'m')
out=[]
for k,v in P.items():
    z=a*complex(*v)+b; lon,lat=bw.transform(z.real,z.imag); out.append((k,round(lat,6),round(lon,6)))
    print(k,round(lat,6),round(lon,6))
json.dump({'m_per_px':abs(a),'rotation_deg':float(np.degrees(np.angle(a))),'points':out},open(sys.argv[1],'w'),indent=1)
