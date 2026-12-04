#!/usr/bin/env python3
"""Below-the-surface research figures for the Richmond Underground review page (round 2):
three ways of seeing under the ground, each drawn in code from the inventory and USGS 3DEP.

    python3 tools/stories/richmond-underground/subsurface.py

1. section-a: a long section A-A' from Capitol Square across Shockoe Valley to Church Hill,
   roughly along Broad Street: today's ground from 3DEP (isoscape's 2 m cache), and every
   inventory feature within 90 m of the line hung at the depth its source gives.
2. depth-ladder: every depth the record gives, on one vertical scale, with its range and
   its confidence word; the coal shafts on a second panel at their own scale.
3. iso-block: an isometric block of Shockoe Valley, cut open on its south face, the ground
   drawn as a thin sheet, with the buried lines hung below it at their inferred depths.

Depth rules (all stated on the figures): a depth is drawn only where a source gives one; where
it is a range, the range is drawn; where only ground is known (the Church Hill Tunnel), the rail
level is INFERRED as a straight line between the ground at its two portals and is marked so; a
line with no depth (the Shockoe arch and box) is drawn at the old valley floor, GUESSED, dotted,
with a question mark. Every number comes from drafts/richmond-underground/research/features.json.
Writes pages/richmond-underground-<name>[-large].webp and adds them to figures.json. Made with Claude.
"""
import io
import json
import math
import os
import subprocess

import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['hatch.linewidth'] = 0.6
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, Polygon as MPoly
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from PIL import Image

import certainty as C

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
RES = os.path.join(ROOT, 'drafts/richmond-underground/research')
PAGES = os.path.join(ROOT, 'pages')
PAPER, INK, MUTE = '#f4f1ea', '#2c2b33', '#78716c'
EARTH, FILL1, FILL2 = '#d9cbb0', '#c9b48e', '#b89c6e'
COL = {'water': '#1d6fa5', 'rail': '#c2410c', 'burial': '#7e22ce', 'build': '#475569', 'ground': '#a16207', 'canal': '#0f766e'}
FT = 0.3048
DEM = '/tmp/dem/ug'
KX = math.cos(math.radians(37.535))
MPD = 111320.0   # meters per degree of latitude (approx.)


def feats():
    return {f['id']: f for f in json.load(open(os.path.join(RES, 'features.json')))['features']}


NUM = {f['id']: n for n, f in enumerate(json.load(open(os.path.join(RES, 'features.json')))['features'], 1)}


def dem():
    if not os.path.exists(DEM + '.json'):
        os.makedirs(os.path.dirname(DEM), exist_ok=True)
        subprocess.run(['node', 'tools/floods/export-dem.ts', 'data/richmond-i195-rocketts',
                        '-77.4400', '37.5220', '-77.4080', '37.5460', DEM], cwd=ROOT, check=True)
    h = json.load(open(DEM + '.json'))
    a = np.fromfile(DEM + '.f32', dtype=np.float32).reshape(h['height'], h['width'])
    return h, a


def zfun(h, a):
    def z(lon, lat):
        x = (lon - h['west']) / (h['east'] - h['west']) * h['width'] - 0.5
        y = (h['north'] - lat) / (h['north'] - h['south']) * h['height'] - 0.5
        i, j = int(round(y)), int(round(x))
        return float(a[min(max(i, 0), h['height'] - 1), min(max(j, 0), h['width'] - 1)])
    return z


def to_m(lon, lat, o):
    return ((lon - o[0]) * MPD * KX, (lat - o[1]) * MPD)


def save(fig, name):
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=200, facecolor=PAPER)
    plt.close(fig)
    im = Image.open(buf).convert('RGB')
    out = []
    for suffix, w in (('-large', 3200), ('', 1600)):
        p = os.path.join(PAGES, f'richmond-underground-{name}{suffix}.webp')
        im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(p, 'WEBP', quality=86)
        out.append(os.path.relpath(p, ROOT))
    return out


# --------------------------------------------------------------------------- tunnel rail level
def tunnel(F, z):
    cs = F['church-hill-tunnel']['geometry']['coordinates']
    o = cs[0]
    pts = [to_m(x, y, o) for x, y in cs]
    s = [0.0]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        s.append(s[-1] + math.hypot(x2 - x1, y2 - y1))
    zw, ze = z(*cs[0]), z(*cs[-1])   # ground at the two portals (3DEP): the INFERRED rail line joins them
    return cs, s, zw, ze


# --------------------------------------------------------------------------- 1. long section
def section(F, z):
    """Section A-A' in the certainty grammar (certainty.py); numbered markers, key list below."""
    A, B = (-77.4352, 37.5398), (-77.4120, 37.5318)       # Capitol Square (west) to Church Hill (east)
    o = A
    bx, by = to_m(*B, o)
    L = math.hypot(bx, by)
    ux, uy = bx / L, by / L
    ss = np.linspace(0, L, int(L / 4))
    g = np.array([z(A[0] + (B[0] - A[0]) * t / L, A[1] + (B[1] - A[1]) * t / L) for t in ss])

    def along(lon_, lat_):
        x, y = to_m(lon_, lat_, o)
        return x * ux + y * uy, abs(-x * uy + y * ux)

    def gz(s_):
        return float(np.interp(s_, ss, g))

    VE = 8.0
    fig = plt.figure(figsize=(16, 10))
    ax = fig.add_axes([0.06, 0.40, 0.92, 0.48])
    bottom = -8
    ax.fill_between(ss, bottom, g, color=EARTH, zorder=1, lw=0)
    ax.plot(ss, g, color=INK, lw=1.6, zorder=8)
    items = []   # (n, s, label lines)

    def mark(n, s_, y_, col):
        ax.annotate(str(n), (s_, y_), xytext=(0, 16), textcoords='offset points', ha='center', fontsize=9, weight='bold', color='white',
                    bbox=dict(boxstyle='circle,pad=0.25', fc=col, ec='white'), arrowprops=dict(arrowstyle='-', color=col, lw=0.8), zorder=12)

    # 5/6 fill over Shockoe Bottom: depth measured at points (two layers); place guessed (one point)
    f = F['shockoe-valley-fill']
    s0, d0 = along(*f['geometry']['coordinates'])
    zg, w = gz(s0), 120
    C.band(ax, s0 - w / 2, s0 + w / 2, zg, zg - 10 * FT, C.FAMILY['ground'], 'measured', 'guessed')
    C.band(ax, s0 - w / 2, s0 + w / 2, zg - 10 * FT, zg - 20 * FT, '#8a6a3a', 'measured', 'guessed')
    C.band(ax, s0 - w / 2, s0 + w / 2, zg - 15 * FT, zg - 20 * FT, C.FAMILY['burial'], 'inferred', 'guessed')
    mark(NUM['shockoe-valley-fill'], s0, zg, C.FAMILY['ground'])
    items.append((NUM['shockoe-valley-fill'], 'Fill over Shockoe Bottom: I-95 fill 7-10 ft over 19th-century fill 8-10 ft (DHR, measured at points; '
                     'place guessed). (6) The 1800 ground, where DHR places the Burial Ground for Negroes, if intact: 15-20 ft down, inferred. Sensitive.'))

    # 3 Shockoe arch and box: place guessed, depth unknown -> curtain
    sc, _ = along(-77.4297, 37.5369)
    C.curtain(ax, sc - 12, sc + 12, gz(sc), 14, C.FAMILY['water'])
    C.outline(ax, [sc - 12, sc + 12], [gz(sc)] * 2, C.FAMILY['water'], 'guessed', lw=2.4, z=9)
    mark(NUM['shockoe-arch-and-box'], sc - 30, gz(sc), C.FAMILY['water'])
    items.append((NUM['shockoe-arch-and-box'], 'Shockoe arch and box sewers: course guessed (follows the old creek); depth not published. '
                     'The FEMA 2025 profiles give the overland path, not the conduit.'))

    # 9 well: place guessed, depth measured (25 found, 30 dug), 10 ft more reported
    f = F['east-marshall-street-well']
    sw, dw = along(*f['geometry']['coordinates'])
    C.band(ax, sw - 5, sw + 5, gz(sw) - 25 * FT, gz(sw) - 30 * FT, C.FAMILY['burial'], 'measured', 'guessed')
    C.band(ax, sw - 5, sw + 5, gz(sw) - 30 * FT, gz(sw) - 40 * FT, C.FAMILY['burial'], 'inferred', 'guessed')
    mark(NUM['east-marshall-street-well'], sw, gz(sw), C.FAMILY['burial'])
    items.append((NUM['east-marshall-street-well'], f'East Marshall Street Well: found 25 ft down, dug to 30 ft (measured); about 10 ft left unexcavated (reported, hatched). '
                     f'Place guessed, projected from {dw:.0f} m off the line. Sensitive.'))

    # 16 Capitol extension: place guessed; 21 ft is the soil columns, not the floor -> inferred band
    f = F['capitol-extension']
    sx, _ = along(*f['geometry']['coordinates'])
    C.band(ax, sx - 40, sx + 40, gz(sx), gz(sx) - 21 * FT, C.FAMILY['build'], 'inferred', 'guessed')
    mark(NUM['capitol-extension'], sx, gz(sx), C.FAMILY['build'])
    items.append((NUM['capitol-extension'], 'Capitol extension: 27,000 sq ft under the south lawn; soil columns to 21 ft below grade, so the floor is somewhere above that '
                      '(inferred). Width and place guessed.'))

    # 10 Lumpkin's: place guessed (marker), depth measured
    f = F['lumpkins-jail-site']
    sl, dl = along(*f['geometry']['coordinates'])
    C.line_at(ax, sl - 15, sl + 15, gz(sl) - 15 * FT, C.FAMILY['ground'], 'measured', 'guessed')
    mark(NUM['lumpkins-jail-site'], sl + 18, gz(sl), C.FAMILY['ground'])
    items.append((NUM['lumpkins-jail-site'], f"Lumpkin's Jail: remains nearly 15 ft below today's ground (measured). Projected from {dl:.0f} m off the line. Sensitive."))

    # 11 Church Hill Tunnel crossing: place inferred (OSM line), rail level inferred, bore guessed
    cs, ts, zwest, zeast = tunnel(F, z)
    best = None
    for k in range(len(cs) - 1):
        p1, p2 = np.array(to_m(*cs[k], o)), np.array(to_m(*cs[k + 1], o))
        e = p2 - p1
        M = np.array([[ux, -e[0]], [uy, -e[1]]])
        if abs(np.linalg.det(M)) < 1e-9:
            continue
        t, u = np.linalg.solve(M, p1)
        if 0 <= u <= 1 and 0 <= t <= L:
            best = (t, ts[k] + u * (ts[k + 1] - ts[k]))
    if best:
        st, at = best
        zr = zwest + (zeast - zwest) * at / ts[-1]
        C.band(ax, st - 5, st + 5, zr + 6.5, zr, C.FAMILY['rail'], 'inferred', 'inferred')
        mark(NUM['church-hill-tunnel'], st, gz(st), C.FAMILY['rail'])
        items.append((NUM['church-hill-tunnel'], f'Church Hill Tunnel, crossed {at:.0f} m in from its west portal: rail level inferred as a straight line between the ground at the '
                          f'two portals ({zwest:.1f} m and {zeast:.1f} m), so about {gz(st) - zr:.0f} m ({(gz(st) - zr) / FT:.0f} ft) under today\'s ground here; '
                          'bore height (6.5 m) guessed. Sensitive.'))

    for name, (lo, la) in {'Capitol Square': (-77.4335, 37.5390), 'Broad and 15th': (-77.4287, 37.5371),
                           'I-95': (-77.4268, 37.5363), '25th St': (-77.4185, 37.5340), 'Church Hill': (-77.4140, 37.5325)}.items():
        s_, _ = along(lo, la)
        ax.text(s_, 60, name, ha='center', fontsize=9, color=MUTE)
        ax.plot([s_, s_], [gz(s_) + 0.5, 58.5], color='#d6d3cd', lw=0.6, zorder=0)
    ax.set_xlim(0, L)
    ax.set_ylim(bottom, 63)
    ax.set_xlabel("meters along A-A' (west to east, roughly along Broad Street)", color=MUTE)
    ax.set_ylabel('meters above sea level', color=MUTE)
    for sp in ('top', 'right'):
        ax.spines[sp].set_visible(False)
    ax.tick_params(colors=MUTE, labelsize=8)
    ax.set_facecolor(PAPER)
    fig.text(0.06, 0.95, "Section A-A': Capitol Square across Shockoe Valley to Church Hill", fontsize=15, weight='bold', color=INK)
    fig.text(0.06, 0.92, f'Vertical scale x{VE:.0f}. Ground from USGS 3DEP. Drawn in the certainty grammar (key below the page\'s figures): outline ink = how sure the place is, '
             'fill = how sure the depth is.', fontsize=9, color=MUTE)
    tx = fig.add_axes([0.06, 0.02, 0.92, 0.29]); tx.axis('off')
    import textwrap
    y = 1.0
    for n, t in sorted(items):
        lines = textwrap.wrap(t, 175)
        tx.text(0, y, f'{n}', fontsize=9, weight='bold', color=INK, va='top')
        tx.text(0.025, y, '\n'.join(lines), fontsize=9, color=INK, va='top')
        y -= 0.065 * len(lines) + 0.05
    tx.text(0, max(y, 0), 'Research figure drawn in code from the inventory; made with Claude. Numbers are inventory numbers.', fontsize=8, color=MUTE, va='top')
    return save(fig, 'section-a'), []


def keyfig():
    fig, ax = plt.subplots(figsize=(14, 6))
    fig.subplots_adjust(0.01, 0.01, 0.99, 0.86)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    C.key(ax, 0.02, 0.0, 0.96, 1.0)
    fig.text(0.02, 0.93, 'The certainty grammar: how sure the place is (outline ink, down) and how sure the depth is (fill, across)', fontsize=14, weight='bold', color=INK)
    fig.text(0.02, 0.885, 'Solid, dashed, dotted ink = place measured, inferred, guessed. Solid band = depth measured; hatched = inferred; '
             'ghost with "?" = guessed; fading curtain = no depth known. Colour is the family, never certainty.', fontsize=9.5, color=MUTE)
    return save(fig, 'certainty-key')


# --------------------------------------------------------------------------- 2. depth ladder
def ladder():
    rows = [  # (label, inventory no., top ft, bottom ft, confidence, colour, sensitive)
        ('Lumpkin\'s Jail remains', NUM['lumpkins-jail-site'], 15, 15, 'measured', COL['ground'], True),
        ('Fill over Shockoe Bottom (both layers)', NUM['shockoe-valley-fill'], 15, 20, 'measured at points', COL['ground'], True),
        ('Burial Ground for Negroes, if intact', NUM['burial-ground-for-negroes'], 15, 20, 'inferred', COL['burial'], True),
        ('Capitol extension soil columns', NUM['capitol-extension'], 21, 21, 'measured (not the floor)', COL['build'], False),
        ('East Marshall Street Well (found / dug)', NUM['east-marshall-street-well'], 25, 30, 'measured', COL['burial'], True),
        ('East Marshall St Well, unexcavated', NUM['east-marshall-street-well'], 30, 40, 'reported', COL['burial'], True),
        ('Federal Reserve excavation', NUM['federal-reserve-bank'], 40, 50, 'measured', COL['build'], True),
        ('VCU steam bore under Leigh St', NUM['capitol-and-mcv-steam-tunnels'], 15, 15, 'measured', COL['rail'], True),
        ('Church Hill Tunnel, rail under the crest', NUM['church-hill-tunnel'], 82, 82, 'inferred (ground only)', COL['rail'], True),
        ('Shockoe Retention Basin, average', NUM['shockoe-retention-basin'], 19.5, 19.5, 'inferred (volume / area)', COL['water'], True),
        ('Hampton/McCloy tunnel', NUM['hampton-mccloy-tunnel'], None, None, 'unknown (14 ft bore)', COL['water'], True),
        ('Shockoe arch and box sewers', NUM['shockoe-arch-and-box'], None, None, 'unknown', COL['water'], True),
    ]
    rows.sort(key=lambda r: (r[2] is None, r[2] or 0))
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(16, 8), gridspec_kw={'width_ratios': [3, 1]})
    fig.subplots_adjust(0.25, 0.08, 0.98, 0.86, wspace=0.35)
    for i, (lab, n, a, b, conf, col, sens) in enumerate(rows):
        y = i
        ax.text(-2, y, f'{lab} ({n})' + ('  *' if sens else ''), ha='right', va='center', fontsize=9.5, color=INK)
        if a is None:
            ax.text(1, y, 'no depth in any source opened', va='center', fontsize=9, color=MUTE, style='italic')
            continue
        ls = '-' if conf.startswith('measured') or conf == 'reported' else (0, (4, 3))
        if a == b:
            ax.plot([a], [y], marker='D', color=col, ms=8)
        else:
            ax.plot([a, b], [y, y], color=col, lw=7, solid_capstyle='butt', ls=ls)
        ax.text((b or a) + 2, y, f'{a:g}' + (f'-{b:g}' if b != a else '') + f' ft  ({conf})', va='center', fontsize=8.5, color=MUTE)
    ax.set_xlim(0, 110)
    ax.set_ylim(len(rows) - 0.5, -0.5)
    ax.set_yticks([])
    ax.set_xlabel('feet below today\'s ground', color=MUTE)
    ax.axvline(0, color=INK, lw=1.5)
    ax.text(0.5, -1.0, 'ground', fontsize=8, color=MUTE)
    for sp in ('top', 'right', 'left'):
        ax.spines[sp].set_visible(False)
    ax.tick_params(colors=MUTE, labelsize=8)
    ax.grid(axis='x', color='#e7e2d8')
    shafts = [('Eureka', 228), ('Edge Hill', 264), ('Gayton', 325), ('Sneed\'s (Deep)', 350), ('Grove (Midlothian)', 623), ('Gayton slope, vertical', 900), ('deepest Henrico shaft', 935)]
    for i, (lab, d) in enumerate(shafts):
        bx.bar(i, d, color='#57340f', width=0.65)
        bx.text(i, d + 15, f'{d}', ha='center', fontsize=8, color=MUTE)
    bx.set_xticks(range(len(shafts)))
    bx.set_xticklabels([s[0] for s in shafts], rotation=60, ha='right', fontsize=8)
    bx.invert_yaxis()
    bx.set_ylabel('feet below the surface', color=MUTE)
    bx.set_title(f"Coal shafts west of the city ({NUM['richmond-coal-basin']}), own scale", fontsize=10, color=INK)
    for sp in ('top', 'right'):
        bx.spines[sp].set_visible(False)
    bx.tick_params(colors=MUTE, labelsize=8)
    fig.text(0.02, 0.95, 'How deep: every depth the record gives, on one scale', fontsize=15, weight='bold', color=INK)
    fig.text(0.02, 0.915, 'Bars are ranges, diamonds single figures; dashed = inferred. * sensitive. Grove Shaft shown at 623 ft, the middle of the '
             '621-625 ft the state gives. Numbers in brackets are inventory numbers. Research figure; made with Claude.', fontsize=9, color=MUTE)
    return save(fig, 'depth-ladder')


# --------------------------------------------------------------------------- 3. isometric block
def block(F, h, a, z):
    """An axonometric block painted far to near: earth faces, then the buried things in the
    certainty grammar, then the ground as a thin wash and mesh, so what lies under shows through."""
    from matplotlib.collections import LineCollection, PolyCollection
    W, S, E, N = -77.4425, 37.5285, -77.4120, 37.5412
    o = (W, S)
    VE, base = 5.0, -20.0
    A, EL = math.radians(28), math.radians(34)
    ca, sa, se, ce = math.cos(A), math.sin(A), math.sin(EL), math.cos(EL)

    def P(x, y, zz):   # local meters -> screen
        return (x * ca - y * sa, (x * sa + y * ca) * se + zz * VE * ce)

    def LL(lon, lat):
        return ((lon - W) * MPD * KX, (lat - S) * MPD)
    nx, ny = int((E - W) * MPD * KX / 10), int((N - S) * MPD / 10)
    lons, lats = np.linspace(W, E, nx), np.linspace(S, N, ny)
    Z = np.array([[z(x, y) for x in lons] for y in lats])
    X = np.array([LL(x, S)[0] for x in lons]); Y = np.array([LL(W, y)[1] for y in lats])
    fig, ax = plt.subplots(figsize=(16, 11))
    fig.subplots_adjust(0, 0, 1, 0.9)
    ax.set_aspect('equal'); ax.axis('off')
    # 1. earth faces: south (j over x at y=0) and west (i over y at x=0)
    for prof, pts in ((Z[0, :], [(X[j], Y[0]) for j in range(nx)]), (Z[:, 0], [(X[0], Y[i]) for i in range(ny)])):
        top = [P(x, y, zz) for (x, y), zz in zip(pts, prof)]
        bot = [P(x, y, base) for (x, y) in pts[::-1]]
        ax.add_patch(MPoly(top + bot, closed=True, fc=EARTH, ec=INK, lw=0.7, zorder=1))
    def gz(lon, lat): return z(lon, lat)

    def ribbon(coords, top_fn, bot_fn, col, depth, where, z0=3):
        """A vertical ribbon under a plan line, between two elevations, in the grammar."""
        pts = [(lon, lat) for lon, lat in coords if W <= lon <= E and S <= lat <= N]
        if len(pts) < 2:
            return
        tops = [P(*LL(lon, lat), top_fn(lon, lat)) for lon, lat in pts]
        bots = [P(*LL(lon, lat), bot_fn(lon, lat)) for lon, lat in pts]
        poly = tops + bots[::-1]
        if depth == 'measured':
            ax.add_patch(MPoly(poly, closed=True, fc=col, alpha=0.5, lw=0, zorder=z0))
        elif depth == 'inferred':
            ax.add_patch(MPoly(poly, closed=True, fc=col, alpha=0.22, lw=0, zorder=z0))
            ax.add_patch(MPoly(poly, closed=True, fill=False, hatch='///', ec=col, lw=0, zorder=z0))
        elif depth == 'unknown':
            steps = 14
            for k in range(steps):
                f1, f2 = k / steps, (k + 1) / steps
                t = [P(*LL(lon, lat), top_fn(lon, lat) + (bot_fn(lon, lat) - top_fn(lon, lat)) * f1) for lon, lat in pts]
                b = [P(*LL(lon, lat), top_fn(lon, lat) + (bot_fn(lon, lat) - top_fn(lon, lat)) * f2) for lon, lat in pts]
                ax.add_patch(MPoly(t + b[::-1], closed=True, fc=col, alpha=0.45 * (1 - f1), lw=0, zorder=z0))
        edge = tops if depth == 'unknown' else bots
        ax.plot([p[0] for p in edge], [p[1] for p in edge], color=col, lw=2.2, ls=C.INK[where], zorder=z0 + 1)
        if depth != 'unknown':
            ax.plot([p[0] for p in tops], [p[1] for p in tops], color=col, lw=1.0, ls=C.INK[where], zorder=z0 + 1)

    def dense(coords, k=10):
        out = []
        for (x1, y1), (x2, y2) in zip(coords, coords[1:]):
            out += [(x1 + (x2 - x1) * i / k, y1 + (y2 - y1) * i / k) for i in range(k)]
        return out + [coords[-1]]
    # Church Hill Tunnel: place inferred; rail level inferred; bore 6.5 m guessed -> hatched ribbon
    cs, ts, zwest, zeast = tunnel(F, z)
    pts, sd = [], []
    for (x1, y1), (x2, y2), s1, s2 in zip(cs, cs[1:], ts, ts[1:]):
        for i in range(20):
            f = i / 20; pts.append((x1 + (x2 - x1) * f, y1 + (y2 - y1) * f)); sd.append(s1 + (s2 - s1) * f)
    rail = dict(zip(pts, [zwest + (zeast - zwest) * s_ / ts[-1] for s_ in sd]))
    ribbon(pts, lambda lo, la: rail[(lo, la)] + 6.5, lambda lo, la: rail[(lo, la)], C.FAMILY['rail'], 'inferred', 'inferred')
    # Shockoe arch and box: place guessed; depth unknown -> curtain to 12 m
    for line in F['shockoe-arch-and-box']['geometry']['coordinates']:
        ribbon(dense(line, 8), gz, lambda lo, la: gz(lo, la) - 12, C.FAMILY['water'], 'unknown', 'guessed')
    # Kanawha Plaza deck: expressway under it; place measured (OSM), depth unknown -> curtain to 8 m
    for line in F['kanawha-plaza-deck']['geometry']['coordinates']:
        ribbon(dense(line, 6), gz, lambda lo, la: gz(lo, la) - 8, C.FAMILY['rail'], 'unknown', 'measured')
    # Great Turning Basin: place inferred; depth unknown -> curtain to 5 m round its outline
    gb = F['great-turning-basin']['geometry']['coordinates'][0]
    ribbon(dense(gb, 8), gz, lambda lo, la: gz(lo, la) - 5, C.FAMILY['canal'], 'unknown', 'inferred')
    # Federal Reserve: place guessed (100 m square); depth 40-50 ft measured -> solid band ring
    fx, fy = F['federal-reserve-bank']['geometry']['coordinates']
    dx, dy = 50 / (MPD * KX), 50 / MPD
    sq = [(fx - dx, fy - dy), (fx + dx, fy - dy), (fx + dx, fy + dy), (fx - dx, fy + dy), (fx - dx, fy - dy)]
    ribbon(dense(sq, 6), lambda lo, la: gz(fx, fy) - 40 * FT, lambda lo, la: gz(fx, fy) - 50 * FT, C.FAMILY['build'], 'measured', 'guessed')
    ribbon(dense(sq, 6), lambda lo, la: gz(fx, fy), lambda lo, la: gz(fx, fy) - 40 * FT, C.FAMILY['build'], 'unknown', 'guessed')
    # points: well (25-30 ft measured, place guessed) and Lumpkin's (15 ft measured, place guessed)
    for fid, d1, d2, col in (('east-marshall-street-well', 25, 30, C.FAMILY['burial']), ('lumpkins-jail-site', 14.5, 15.5, C.FAMILY['ground']),
                             ('capitol-extension', 0, 21, C.FAMILY['build'])):
        lo, la = F[fid]['geometry']['coordinates']
        x, y = LL(lo, la); g0 = gz(lo, la)
        a0, a1 = P(x, y, g0), P(x, y, g0 - d1 * FT)
        b1 = P(x, y, g0 - d2 * FT)
        ax.plot([a0[0], a1[0]], [a0[1], a1[1]], color=col, lw=0.8, ls=C.INK['guessed'], zorder=6)
        if fid == 'capitol-extension':
            ax.add_patch(MPoly([P(x - 40, y, g0), P(x + 40, y, g0), P(x + 40, y, g0 - 21 * FT), P(x - 40, y, g0 - 21 * FT)], closed=True, fill=False, hatch='////', ec=col, lw=0, zorder=5))
        else:
            ax.plot([a1[0], b1[0]], [a1[1], b1[1]], color=col, lw=5, solid_capstyle='butt', zorder=6)
    # 3. ground: thin wash, then a light mesh every 30 m, painted far rows first
    polys, cols_ = [], []
    order = sorted([(i, j) for i in range(ny - 1) for j in range(nx - 1)], key=lambda ij: -(X[ij[1]] * sa + Y[ij[0]] * ca))
    for i, j in order:
        q = [P(X[j], Y[i], Z[i, j]), P(X[j + 1], Y[i], Z[i, j + 1]), P(X[j + 1], Y[i + 1], Z[i + 1, j + 1]), P(X[j], Y[i + 1], Z[i + 1, j])]
        polys.append(q)
    ax.add_collection(PolyCollection(polys, facecolors=(0.96, 0.94, 0.90, 0.16), edgecolors='none', zorder=7))
    segs = []
    for i in range(0, ny, 3):
        segs.append([P(X[j], Y[i], Z[i, j]) for j in range(nx)])
    for j in range(0, nx, 3):
        segs.append([P(X[j], Y[i], Z[i, j]) for i in range(ny)])
    ax.add_collection(LineCollection(segs, colors=(0.45, 0.42, 0.38, 0.35), linewidths=0.35, zorder=8))
    # labels
    lab = [(f"{NUM['church-hill-tunnel']} " + 'Church Hill Tunnel', -77.4170, 37.5300, C.FAMILY['rail']), (f"{NUM['shockoe-arch-and-box']} " + 'Shockoe arch and box', -77.4255, 37.5410, C.FAMILY['water']),
           (f"{NUM['great-turning-basin']} " + 'Great Turning Basin', -77.4320, 37.5352, C.FAMILY['canal']), (f"{NUM['federal-reserve-bank']} " + 'Federal Reserve, hole 40-50 ft', fx, fy - 0.0006, C.FAMILY['build']),
           (f"{NUM['east-marshall-street-well']} " + 'Well 25-30 ft', -77.4299, 37.5398, C.FAMILY['burial']), (f"{NUM['lumpkins-jail-site']} Lumpkin's ~15 ft", -77.4282, 37.5362, C.FAMILY['ground']),
           (f"{NUM['capitol-extension']} " + 'Capitol extension', -77.4335, 37.5384, C.FAMILY['build']), (f"{NUM['kanawha-plaza-deck']} Expressway under Kanawha Plaza", -77.4390, 37.5345, C.FAMILY['rail'])]
    for t, lo, la, col in lab:
        if W <= lo <= E and S <= la <= N:
            px, py = P(*LL(lo, la), gz(lo, la) + 6)
            ax.text(px, py, t, fontsize=9, color=col, weight='bold', zorder=20, bbox=dict(fc=PAPER, ec='none', alpha=0.85, pad=1.5))
    ax.autoscale_view()
    fig.text(0.03, 0.96, 'Shockoe Valley with the ground made thin: what lies under it, drawn in the certainty grammar', fontsize=15, weight='bold', color=INK)
    fig.text(0.03, 0.935, f'Vertical scale x{VE:.0f}; looking north-northeast. Ground from USGS 3DEP as a see-through sheet. Ribbons hang under each line: solid band = depth measured, '
             'hatched = inferred, fading curtain = no depth known; outline ink = how sure the place is. Research prototype drawn in code; made with Claude.', fontsize=9, color=MUTE, wrap=True)
    return save(fig, 'iso-block')


if __name__ == '__main__':
    F = feats()
    h, a = dem()
    z = zfun(h, a)
    out = []
    o1, notes = section(F, z)
    out += o1
    out += ladder()
    out += block(F, h, a, z)
    out += keyfig()
    man = json.load(open(os.path.join(HERE, 'figures.json')))
    man = [m for m in man if m['file'] not in out] + [{'file': f, 'inputs': {'drafts/richmond-underground/research/features.json': 'see git', 'USGS 3DEP via data/richmond-i195-rocketts': DEM}} for f in out]
    json.dump(man, open(os.path.join(HERE, 'figures.json'), 'w'), indent=1)
    print('\n'.join(out))
    print(notes)
