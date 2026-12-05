#!/usr/bin/env python3
"""Sizes read from one family photograph of a dig (print dated OCT 1983). Made in code with Claude.

    python3 -I analysis.py            prints the ranges and writes numbers.json

Method: single-view measurement from the horizon. For a point on level ground at image row y,
and the top of an upright object of height h standing there at row yt:
    h / Hc = (y - yt) / (y - yh)
where yh is the horizon row and Hc the camera's height above that ground. Ground positions
follow from the same rows and the lens's focal length f (in pixels), with the camera's pitch
taken from yh. Every input is a range; the script draws 200,000 samples and reports the 5th,
50th and 95th percentiles. Pixel positions are in the photograph as received (1584 x 1188 px,
a phone picture of a print), picked on gridded enlargements.
"""
import json, math, random
random.seed(7)
W, H = 1584, 1188
cx, cy = W / 2, H / 2
N = 200_000
def tri(lo, mode, hi): return random.triangular(lo, hi, mode)
out = {k: [] for k in ('Hc', 'wall', 'cam_over_street', 'boat', 'floor_below_street_ft', 'wall_ft', 'boat_ft')}
for _ in range(N):
    yh = random.gauss(85, 12)                 # horizon: head height of a person on the far street, +-
    h = tri(2.9, 3.05, 3.3)                   # bulldozer, ground to top of ROPS canopy, m (class range)
    y_base = random.gauss(578, 8)             # ground under the canopy's center
    y_top = random.gauss(428, 5)              # canopy top, center
    Hc = h * (y_base - yh) / (y_base - y_top) # camera above the pit floor at the bulldozer
    yb = random.gauss(265, 6); yt = random.gauss(117, 4)   # far wall, right: base and top
    wall = Hc * (yb - yt) / (yb - yh)
    f = random.uniform(1500, 2300)            # 35 mm camera, 35 to 55 mm lens, print cropped a little
    th = math.atan2(cy - yh, f)               # pitch below level
    def ground(x, y):
        # ray through pixel, camera pitched down by th; intersect the floor Hc below
        dx, dy, dz = (x - cx), (y - cy), f
        Y = dy * math.cos(th) + dz * math.sin(th)       # down
        Z = -dy * math.sin(th) + dz * math.cos(th)      # forward
        t = Hc / Y
        return dx * t, Z * t
    x1, z1 = ground(415 + random.gauss(0, 10), 645 + random.gauss(0, 5))
    x2, z2 = ground(1150 + random.gauss(0, 10), 830 + random.gauss(0, 5))
    boat = math.hypot(x2 - x1, z2 - z1)
    out['Hc'].append(Hc); out['wall'].append(wall); out['cam_over_street'].append(Hc - wall); out['boat'].append(boat)
    out['wall_ft'].append(wall / 0.3048); out['boat_ft'].append(boat / 0.3048); out['floor_below_street_ft'].append(wall / 0.3048)
def pct(v):
    v = sorted(v); return [round(v[int(len(v) * p)], 1) for p in (0.05, 0.5, 0.95)]
res = {k: pct(v) for k, v in out.items()}
json.dump({'inputs': 'see analysis.py', 'p05_p50_p95': res}, open('numbers.json', 'w'), indent=1)
for k, v in res.items(): print(f'{k:24s} {v}')
