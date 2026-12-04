#!/usr/bin/env python3
"""Options E to H of the Richmond Underground review page, in the certainty grammar (certainty.py).

    python3 tools/stories/richmond-underground/options.py

E  cut-block   the isometric block cut open along section A-A', the section's bands on its face
F  layers      the plan exploded into depth slices, stacked in isometric
G  dated       section A-A' through time: 1800, 1886, 1925, 1960, today, schematic
H  shafts      the coal shafts drawn to scale in elevation, with the city's depths beside them

Every number comes from drafts/richmond-underground/research/features.json; inventory numbers are
looked up there. Research figures drawn in code; made with Claude.
"""
import math
import json
import os
import sys

import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['hatch.linewidth'] = 0.6
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.patches import Polygon as MPoly, Rectangle

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import certainty as C
from subsurface import (EARTH, FT, INK, KX, MPD, MUTE, NUM, PAPER, dem, feats, save, to_m, tunnel, zfun)

HERE = os.path.dirname(os.path.abspath(__file__))
A_, B_ = (-77.4352, 37.5398), (-77.4120, 37.5318)     # section A-A', as in subsurface.py


def frame():
    """Local frame of A-A': u along the line (m), v to its left (north side), back to lon/lat."""
    bx, by = to_m(*B_, A_)
    L = math.hypot(bx, by)
    ux, uy = bx / L, by / L

    def ll(u, v):
        x, y = u * ux - v * uy, u * uy + v * ux
        return A_[0] + x / (MPD * KX), A_[1] + y / MPD

    def uv(lon, lat):
        x, y = to_m(lon, lat, A_)
        return x * ux + y * uy, -x * uy + y * ux
    return L, ll, uv


# ------------------------------------------------------------------------------------ E
def cut_block(F, z):
    L, ll, uv = frame()
    D = 700.0                      # how far the block runs north of the cut
    VE, base = 5.0, -12.0
    Aang, EL = math.radians(-22), math.radians(30)
    ca, sa, se, ce = math.cos(Aang), math.sin(Aang), math.sin(EL), math.cos(EL)

    def P(u, v, zz):
        return (u * ca - v * sa, (u * sa + v * ca) * se + zz * VE * ce)
    nu, nv = int(L / 10), int(D / 10)
    U, V = np.linspace(0, L, nu), np.linspace(0, D, nv)
    Z = np.array([[z(*ll(u, v)) for u in U] for v in V])
    fig, ax = plt.subplots(figsize=(16, 10))
    fig.subplots_adjust(0, 0, 1, 0.88)
    ax.set_aspect('equal'); ax.axis('off')
    # side face (east end) then the front face on the cut
    for prof, pts in ((Z[:, -1], [(U[-1], v) for v in V]),):
        top = [P(u, v, zz) for (u, v), zz in zip(pts, prof)]
        ax.add_patch(MPoly(top + [P(u, v, base) for (u, v) in pts[::-1]], closed=True, fc='#cdbd9f', ec=INK, lw=0.6, zorder=1))
    # buried things behind the face, hung under their lines (drawn before the ground)
    cs, ts, zw, ze = tunnel(F, z)
    pts = []
    for (x1, y1), (x2, y2), s1, s2 in zip(cs, cs[1:], ts, ts[1:]):
        for i in range(20):
            f = i / 20
            pts.append((x1 + (x2 - x1) * f, y1 + (y2 - y1) * f, zw + (ze - zw) * (s1 + (s2 - s1) * f) / ts[-1]))
    tl = [(uv(lo, la), zr) for lo, la, zr in pts]
    tl = [((u, v), zr) for (u, v), zr in tl if 0 <= u <= L and 0 <= v <= D]
    if len(tl) > 1:
        top = [P(u, v, zr + 6.5) for (u, v), zr in tl]; bot = [P(u, v, zr) for (u, v), zr in tl]
        ax.add_patch(MPoly(top + bot[::-1], closed=True, fc=C.FAMILY['rail'], alpha=0.22, lw=0, zorder=2))
        ax.add_patch(MPoly(top + bot[::-1], closed=True, fill=False, hatch='///', ec=C.FAMILY['rail'], lw=0, zorder=2))
        ax.plot([p[0] for p in bot], [p[1] for p in bot], color=C.FAMILY['rail'], ls=C.INK['inferred'], lw=1.6, zorder=3)
    for line in F['shockoe-arch-and-box']['geometry']['coordinates']:
        q = [uv(lo, la) + (z(lo, la),) for lo, la in line]
        q = [(u, v, g) for u, v, g in q if 0 <= u <= L and 0 <= v <= D]
        for k in range(14):
            f1, f2 = k / 14, (k + 1) / 14
            if len(q) > 1:
                t = [P(u, v, g - 12 * f1) for u, v, g in q]; b = [P(u, v, g - 12 * f2) for u, v, g in q]
                ax.add_patch(MPoly(t + b[::-1], closed=True, fc=C.FAMILY['water'], alpha=0.42 * (1 - f1), lw=0, zorder=2))
        if len(q) > 1:
            ax.plot([P(u, v, g)[0] for u, v, g in q], [P(u, v, g)[1] for u, v, g in q], color=C.FAMILY['water'], ls=C.INK['guessed'], lw=2, zorder=3)
    # ground: thin wash and mesh
    polys = []
    for i in range(nv - 1, 0, -1):
        for j in range(nu - 1):
            polys.append([P(U[j], V[i], Z[i, j]), P(U[j + 1], V[i], Z[i, j + 1]), P(U[j + 1], V[i - 1], Z[i - 1, j + 1]), P(U[j], V[i - 1], Z[i - 1, j])])
    ax.add_collection(PolyCollection(polys, facecolors=(0.96, 0.94, 0.90, 0.16), edgecolors='none', zorder=4))
    segs = [[P(U[j], V[i], Z[i, j]) for j in range(nu)] for i in range(0, nv, 3)] + [[P(U[j], V[i], Z[i, j]) for i in range(nv)] for j in range(0, nu, 3)]
    ax.add_collection(LineCollection(segs, colors=(0.45, 0.42, 0.38, 0.35), linewidths=0.35, zorder=5))
    # the cut face, in front of everything: earth, then the section's bands on it (v = 0)
    face = [P(u, 0, z(*ll(u, 0))) for u in U]
    ax.add_patch(MPoly(face + [P(u, 0, base) for u in U[::-1]], closed=True, fc=EARTH, ec=INK, lw=0.8, zorder=6))

    def on_face(u0, u1, top, bot, col, depth, where):
        quad = [P(u0, 0, top), P(u1, 0, top), P(u1, 0, bot), P(u0, 0, bot)]
        if depth == 'measured':
            ax.add_patch(MPoly(quad, closed=True, fc=col, alpha=0.6, lw=0, zorder=7))
        elif depth == 'inferred':
            ax.add_patch(MPoly(quad, closed=True, fc=col, alpha=0.2, lw=0, zorder=7))
            ax.add_patch(MPoly(quad, closed=True, fill=False, hatch='///', ec=col, lw=0, zorder=7))
        elif depth == 'unknown':
            for k in range(14):
                f1, f2 = k / 14, (k + 1) / 14
                q2 = [P(u0, 0, top + (bot - top) * f1), P(u1, 0, top + (bot - top) * f1), P(u1, 0, top + (bot - top) * f2), P(u0, 0, top + (bot - top) * f2)]
                ax.add_patch(MPoly(q2, closed=True, fc=col, alpha=0.42 * (1 - f1), lw=0, zorder=7))
        xs, ys = zip(*(quad + [quad[0]]))
        if depth != 'unknown':
            ax.plot(xs, ys, color=col, lw=1.2, ls=C.INK[where], zorder=8)
    g = lambda u: z(*ll(u, 0))
    fu, _ = uv(*F['shockoe-valley-fill']['geometry']['coordinates'])
    on_face(fu - 60, fu + 60, g(fu), g(fu) - 10 * FT, C.FAMILY['ground'], 'measured', 'guessed')
    on_face(fu - 60, fu + 60, g(fu) - 10 * FT, g(fu) - 20 * FT, '#8a6a3a', 'measured', 'guessed')
    on_face(fu - 60, fu + 60, g(fu) - 15 * FT, g(fu) - 20 * FT, C.FAMILY['burial'], 'inferred', 'guessed')
    su, _ = uv(-77.4297, 37.5369)
    on_face(su - 12, su + 12, g(su), g(su) - 12, C.FAMILY['water'], 'unknown', 'guessed')
    cu, _ = uv(*F['capitol-extension']['geometry']['coordinates'])
    on_face(cu - 40, cu + 40, g(cu), g(cu) - 21 * FT, C.FAMILY['build'], 'inferred', 'guessed')
    lu, _ = uv(*F['lumpkins-jail-site']['geometry']['coordinates'])
    on_face(lu - 15, lu + 15, g(lu) - 14.5 * FT, g(lu) - 15.5 * FT, C.FAMILY['ground'], 'measured', 'guessed')
    # labels
    for t, u, v, zz, col in ((f"{NUM['shockoe-valley-fill']} fill over the old valley floor; {NUM['burial-ground-for-negroes']} the 1800 ground", fu, 0, g(fu) + 10, C.FAMILY['ground']),
                             (f"{NUM['capitol-extension']} Capitol extension", cu, 0, g(cu) + 8, C.FAMILY['build']),
                             (f"{NUM['shockoe-arch-and-box']} Shockoe sewers, depth unknown", su - 220, 140, g(su) + 4, C.FAMILY['water']),
                             (f"{NUM['church-hill-tunnel']} Church Hill Tunnel, rail level inferred", 1060, 0, g(1060) - 20, C.FAMILY['rail'])):
        px, py = P(u, v, zz)
        ax.text(px, py, t, fontsize=9, color=col, weight='bold', zorder=20, bbox=dict(fc=PAPER, ec='none', alpha=0.85, pad=1.5))
    ax.autoscale_view()
    fig.text(0.03, 0.95, "Option E: the block cut open along A-A', the section standing on its face", fontsize=15, weight='bold', color=INK)
    fig.text(0.03, 0.92, f'Vertical scale x{VE:.0f}; the cut runs from Capitol Square (left) to Church Hill (right), looking north. Ground from USGS 3DEP; '
             'the certainty grammar as in its key. Research prototype drawn in code; made with Claude.', fontsize=9, color=MUTE)
    return save(fig, 'cut-block')


# ------------------------------------------------------------------------------------ F
def layers(F, z):
    W, S, E, N = -77.4425, 37.5260, -77.4110, 37.5420
    slices = [('the street', 0, 0), ('0 to 10 ft', 0, 10), ('10 to 30 ft', 10, 30), ('30 to 60 ft', 30, 60), ('deeper than 60 ft', 60, 999), ('depth unknown', None, None)]
    # what goes in which slice: (id, top ft, bottom ft, depth word, place word); None = unknown
    things = [('shockoe-valley-fill', 0, 20, 'measured', 'guessed'), ('burial-ground-for-negroes', 15, 20, 'inferred', 'guessed'),
              ('east-marshall-street-well', 25, 40, 'measured', 'guessed'), ('lumpkins-jail-site', 15, 15, 'measured', 'guessed'),
              ('capitol-extension', 0, 21, 'inferred', 'guessed'), ('federal-reserve-bank', 0, 50, 'measured', 'guessed'),
              ('church-hill-tunnel', 26, 82, 'inferred', 'inferred'), ('shockoe-retention-basin', 0, 19.5, 'inferred', 'guessed'),
              ('shockoe-arch-and-box', None, None, 'unknown', 'guessed'), ('great-turning-basin', None, None, 'unknown', 'inferred'),
              ('kanawha-plaza-deck', None, None, 'unknown', 'measured'), ('haxall-and-canal-culverts', None, None, 'unknown', 'measured'),
              ('gillies-creek-culverts', None, None, 'unknown', 'measured'), ('cso-outfalls', 0, 0, 'measured', 'measured')]
    fam = {'shockoe-valley-fill': 'ground', 'burial-ground-for-negroes': 'burial', 'east-marshall-street-well': 'burial', 'lumpkins-jail-site': 'ground',
           'capitol-extension': 'build', 'federal-reserve-bank': 'build', 'church-hill-tunnel': 'rail', 'shockoe-retention-basin': 'water',
           'shockoe-arch-and-box': 'water', 'great-turning-basin': 'canal', 'kanawha-plaza-deck': 'rail', 'haxall-and-canal-culverts': 'canal',
           'gillies-creek-culverts': 'water', 'cso-outfalls': 'water'}
    sx, sy = 1.0, 0.45    # oblique plan: x to the right, y up-and-right
    GAP = 0.0075

    def P(lon, lat, k):
        x, y = (lon - W) * KX, (lat - S)
        return (x * sx + y * 0.55, y * sy - k * GAP)
    fig, ax = plt.subplots(figsize=(13, 16))
    fig.subplots_adjust(0.02, 0.01, 0.98, 0.93)
    ax.set_aspect('equal'); ax.axis('off')
    W_, H_ = (E - W) * KX, (N - S)
    for k, (name, a, b) in enumerate(slices):
        quad = [P(W, S, k), P(E, S, k), P(E, N, k), P(W, N, k)]
        ax.add_patch(MPoly(quad, closed=True, fc='#efe9dc' if k else '#f7f4ee', ec=INK, lw=0.8, alpha=0.95, zorder=10 * k))
        ax.text(quad[0][0] - 0.0004, quad[0][1] + 0.0008, name, ha='right', fontsize=11, weight='bold', color=INK, zorder=10 * k + 9)
        for tid, t0, t1, dw, pw in things:
            f = F[tid]; g = f.get('geometry')
            if not g:
                continue
            if name == 'depth unknown':
                if t0 is not None:
                    continue
            elif name == 'the street':
                pass
            else:
                if t0 is None or not (t0 < b and t1 > a) and not (t0 == t1 and a <= t0 < b):
                    continue
            col = C.FAMILY[fam[tid]]
            alpha = 0.35 if name == 'the street' else 1.0
            lw = 1.0 if name == 'the street' else 2.2
            if g['type'] == 'Point':
                x, y = g['coordinates']
                if W <= x <= E and S <= y <= N:
                    px, py = P(x, y, k)
                    style = dict(s=70, c=col if dw == 'measured' else 'none', edgecolors=col, linewidths=1.6, alpha=alpha, zorder=10 * k + 5)
                    ax.scatter([px], [py], **style)
                    if dw == 'inferred' and name != 'the street':
                        ax.scatter([px], [py], s=70, c='none', edgecolors=col, hatch='////', linewidths=0, zorder=10 * k + 5)
            else:
                lines = g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']] if g['type'] == 'LineString' else [g['coordinates'][0]]
                for line in lines:
                    q = [P(x, y, k) for x, y in line if W <= x <= E and S <= y <= N]
                    if len(q) > 1:
                        ax.plot([p[0] for p in q], [p[1] for p in q], color=col, lw=lw * (1.5 if dw == 'measured' else 1), ls=C.INK[pw], alpha=alpha, zorder=10 * k + 5)
        if name == 'the street':
            pass
    # the CSO points on the street slice are the City's outfall layer, not drawn here (its own figure)
    lab = [(f"{NUM['federal-reserve-bank']} Fed hole (to 50 ft)", 'federal-reserve-bank', 3), (f"{NUM['east-marshall-street-well']} well (25-40 ft)", 'east-marshall-street-well', 3),
           (f"{NUM['church-hill-tunnel']} tunnel (rail ~26-82 ft, inferred)", 'church-hill-tunnel', 4), (f"{NUM['lumpkins-jail-site']} Lumpkin's (15 ft)", 'lumpkins-jail-site', 2),
           (f"{NUM['shockoe-arch-and-box']} Shockoe sewers", 'shockoe-arch-and-box', 5), (f"{NUM['great-turning-basin']} Great Basin", 'great-turning-basin', 5),
           (f"{NUM['kanawha-plaza-deck']} expressway decks", 'kanawha-plaza-deck', 5),
           (f"{NUM['shockoe-valley-fill']} Shockoe fill (0-20 ft)", 'shockoe-valley-fill', 1), (f"{NUM['capitol-extension']} Capitol extension (to ~21 ft)", 'capitol-extension', 1),
           (f"{NUM['shockoe-retention-basin']} retention basin (to ~19.5 ft)", 'shockoe-retention-basin', 1),
           (f"{NUM['burial-ground-for-negroes']} Burial Ground (15-20 ft)", 'burial-ground-for-negroes', 2)]
    for t, fid, k in lab:
        g = F[fid]['geometry']
        pts = [g['coordinates']] if g['type'] == 'Point' else [p for l in (g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']] if g['type'] == 'LineString' else [g['coordinates'][0]]) for p in l]
        pts = [p for p in pts if W <= p[0] <= E and S <= p[1] <= N]
        if pts:
            x, y = pts[len(pts) // 2]
            px, py = P(x, y, k)
            dy = -0.0012 if fid == 'burial-ground-for-negroes' else 0.0004
            ax.text(px + 0.0004, py + dy, t, fontsize=8.5, color=INK, zorder=10 * k + 9, bbox=dict(fc=PAPER, ec='none', alpha=0.85, pad=1))
    ax.autoscale_view()
    fig.text(0.03, 0.965, 'Option F: downtown exploded into depth slices', fontsize=15, weight='bold', color=INK)
    fig.text(0.03, 0.945, 'Each slice holds what the record places at that depth; a thing spanning slices appears in each. The bottom slice holds everything '
             'with no published depth. Place ink and fill as in the certainty key. Research prototype; made with Claude.', fontsize=9, color=MUTE, wrap=True)
    return save(fig, 'layers')


# ------------------------------------------------------------------------------------ G
def dated(F, z):
    L, ll, uv = frame()
    U = np.linspace(0, L, int(L / 4))
    G = np.array([z(*ll(u, 0)) for u in U])
    fu, _ = uv(*F['shockoe-valley-fill']['geometry']['coordinates'])
    su, _ = uv(-77.4297, 37.5369)
    cs, ts, zw, ze = tunnel(F, z)
    # where the section crosses the tunnel (as in subsurface.section)
    tu = None
    for k in range(len(cs) - 1):
        (u1, v1), (u2, v2) = uv(*cs[k]), uv(*cs[k + 1])
        if v1 * v2 <= 0 and v1 != v2:
            f = v1 / (v1 - v2); tu = (u1 + (u2 - u1) * f, ts[k] + (ts[k + 1] - ts[k]) * f)
    years = [('1800', 'Shockoe Creek open in its valley; the Burial Ground for Negroes in use (from about 1750 or 1799 to 1816); no tunnel, no fill.'),
             ('1886', 'The creek still open (the 1886 Sanborn shows it); the Church Hill Tunnel cut (1873); fill accumulating on the valley floor since mid-century.'),
             ('1925', 'The creek in its sewers (dates disputed: 1917 or 1921-28); 8-10 ft of 19th-century fill over the old floor; the tunnel caves in on Oct. 2.'),
             ('1960', 'I-95 built across the valley on 7-10 ft more fill; the tunnel sealed since 1926 with locomotive 231 inside.'),
             ('today', 'As drawn in section A-A\', with the CSO system and today\'s buildings.')]
    fig, axs = plt.subplots(len(years), 1, figsize=(15, 17), sharex=True)
    fig.subplots_adjust(0.07, 0.04, 0.98, 0.91, hspace=0.42)
    for ax, (yr, note) in zip(axs, years):
        ax.fill_between(U, -8, G, color=EARTH, lw=0, zorder=1)
        ax.plot(U, G, color=INK, lw=1.3 if yr == 'today' else 0.8, ls='-' if yr == 'today' else (0, (1, 2)), zorder=6)
        # The ground of the year at the fill point (DHR): 1800 and 1886 at the old floor, today
        # minus 15-20 ft (mid 17.5, inferred); 1925 on the 19th-century fill, today minus 7-10 ft
        # of I-95 fill (mid 8.5, inferred); 1960 and today as today. Elsewhere today's ground stands in.
        w = 120
        g0 = z(*ll(fu, 0))
        old_top = g0 - 17.5 * FT
        drop = {'1800': 17.5, '1886': 17.5, '1925': 8.5}.get(yr, 0) * FT
        if drop:
            ax.add_patch(Rectangle((fu - w / 2, g0 - drop), w, drop + 0.2, color=PAPER, lw=0, zorder=5))
            C.outline(ax, [fu - w / 2, fu + w / 2], [g0 - drop] * 2, INK, 'inferred', lw=1.8, z=7)
            ax.text(fu + w / 2 + 8, g0 - drop - 1, "ground of " + yr + " here, inferred from DHR's fill depths" + (" (some fill had begun; amount unknown)" if yr == '1886' else ''),
                    fontsize=7.5, color=MUTE, zorder=9)
        if yr == '1925':
            C.band(ax, fu - w / 2, fu + w / 2, g0 - 8.5 * FT, g0 - 17.5 * FT, '#8a6a3a', 'measured', 'guessed')
        if yr in ('1960', 'today'):
            C.band(ax, fu - w / 2, fu + w / 2, g0, g0 - 8.5 * FT, C.FAMILY['ground'], 'measured', 'guessed')
            C.band(ax, fu - w / 2, fu + w / 2, g0 - 8.5 * FT, g0 - 17.5 * FT, '#8a6a3a', 'measured', 'guessed')
        if yr in ('1800', '1886'):
            ax.plot([su - 8, su + 8], [old_top + 1, old_top + 1], color=C.FAMILY['water'], lw=4, zorder=8)
            ax.text(su - 10, old_top + 4, 'creek, open', fontsize=8, color=C.FAMILY['water'], ha='right', zorder=9)
        else:
            C.curtain(ax, su - 10, su + 10, z(*ll(su, 0)), 12, C.FAMILY['water'])
            ax.text(su - 14, z(*ll(su, 0)) - 6, 'creek in sewers,\ndepth unknown', fontsize=8, color=C.FAMILY['water'], ha='right', zorder=9)
        if yr == '1800':
            C.band(ax, fu - w / 2, fu + w / 2, old_top + 1.5, old_top - 0.5, C.FAMILY['burial'], 'inferred', 'guessed')
            ax.text(fu - w / 2, old_top - 4, f"{NUM['burial-ground-for-negroes']} Burial Ground for Negroes (place guessed; DHR: under today's I-95)", fontsize=7.5, color=C.FAMILY['burial'], zorder=9)
        if tu and yr != '1800':
            zr = zw + (ze - zw) * tu[1] / ts[-1]
            C.band(ax, tu[0] - 5, tu[0] + 5, zr + 6.5, zr, C.FAMILY['rail'], 'inferred', 'inferred')
            ax.text(tu[0] + 10, zr + 1, 'tunnel' + (' (caved in Oct. 1925)' if yr == '1925' else ' (sealed, locomotive inside)' if yr in ('1960', 'today') else ''), fontsize=8, color=C.FAMILY['rail'], zorder=9)
        ax.set_ylim(-8, 58)
        ax.set_title(f'{yr}: {note}', loc='left', fontsize=10, color=INK)
        for sp in ('top', 'right'):
            ax.spines[sp].set_visible(False)
        ax.tick_params(colors=MUTE, labelsize=7)
        ax.set_facecolor(PAPER)
    axs[-1].set_xlabel("meters along A-A' (Capitol Square to Church Hill)", color=MUTE)
    fig.text(0.07, 0.965, "Option G: section A-A' through time (schematic)", fontsize=15, weight='bold', color=INK)
    fig.text(0.07, 0.94, "Only today's ground is measured (3DEP). Earlier ground is shown changed only where DHR measured the fill; elsewhere today's ground stands in,\n"
             "dotted. Dates from the inventory. Research prototype; made with Claude.", fontsize=9, color=MUTE)
    return save(fig, 'dated-section')


# ------------------------------------------------------------------------------------ H
def shafts(F):
    city = [('Lumpkin\'s Jail remains', 15, NUM['lumpkins-jail-site']), ('Shockoe Bottom fill, both layers', 20, NUM['shockoe-valley-fill']),
            ('East Marshall Street Well, dug', 30, NUM['east-marshall-street-well']), ('Federal Reserve hole, deepest', 50, NUM['federal-reserve-bank']),
            ('Church Hill Tunnel rail under the crest (inferred)', 82, NUM['church-hill-tunnel'])]
    coal = [('Eureka', 228), ('Edge Hill', 264), ('Gayton', 325), ('Sneed\'s (Deep)', 350), ('Grove, Midlothian (621-625)', 623),
            ('Gayton slope (slanted, 2,200 ft long)', 900), ('deepest Henrico shaft (10 ft across)', 935)]
    fig, ax = plt.subplots(figsize=(15, 12))
    fig.subplots_adjust(0.06, 0.04, 0.98, 0.9)
    n = len(city) + len(coal) + 1
    ax.axhline(0, color=INK, lw=1.6)
    ax.fill_between([-0.6, n], -980, 0, color=EARTH, lw=0, zorder=0)
    x = 0
    for lab, d, num in city:
        ax.add_patch(Rectangle((x - 0.18, -d), 0.36, d, color=C.FAMILY['ground'] if 'Tunnel' not in lab else C.FAMILY['rail'], alpha=0.85 if 'inferred' not in lab else 0.3, hatch='///' if 'inferred' in lab else None, zorder=3))
        ax.annotate(f'{num}. {lab}: {d} ft', (x, -d), xytext=(x + 0.3, -120 - 55 * (x)), fontsize=8, color=INK, va='center',
                    arrowprops=dict(arrowstyle='-', color=MUTE, lw=0.7), bbox=dict(fc=PAPER, ec='none', alpha=0.9, pad=1.5))
        x += 1
    x += 1
    for lab, d in coal:
        if 'slope' in lab:
            ax.add_patch(Rectangle((x - 0.12, -d), 0.24, d, fill=False, hatch='\\\\', ec=C.FAMILY['mine'], lw=1.2, zorder=3))
        else:
            ax.add_patch(Rectangle((x - 0.12, -d), 0.24, d, color=C.FAMILY['mine'], zorder=3))
        ax.text(x, -d - 14, f'{lab}\n{d} ft', ha='center', va='top', fontsize=7.5, color=INK)
        x += 1
    ax.text((len(city) - 1) / 2, 30, 'in the city', ha='center', fontsize=11, weight='bold', color=INK)
    ax.text(len(city) + 1 + (len(coal) - 1) / 2, 30, f"coal shafts west of the city ({NUM['richmond-coal-basin']})", ha='center', fontsize=11, weight='bold', color=INK)
    ax.set_xlim(-0.8, n)
    ax.set_ylim(-1010, 60)
    ax.set_facecolor(PAPER)
    ax.set_ylabel('feet below the surface', color=MUTE)
    ax.set_yticks(range(0, -1001, -100)); ax.set_yticklabels([str(-t) for t in range(0, -1001, -100)])
    ax.set_xticks([])
    for sp in ('top', 'right', 'bottom'):
        ax.spines[sp].set_visible(False)
    ax.tick_params(colors=MUTE, labelsize=8)
    fig.text(0.06, 0.95, 'Option H: how deep Richmond goes, to one scale', fontsize=15, weight='bold', color=INK)
    fig.text(0.06, 0.925, 'Depths to scale, widths not. The hatched bar is a slope, not a shaft: 2,200 ft long, reaching 900 ft down. Coal depths from a compilation the state hosts\n'
             '(secondary) and Virginia Energy (Grove). Where the shafts are is deliberately not shown. Research figure; made with Claude.', fontsize=9, color=MUTE)
    return save(fig, 'shafts')


if __name__ == '__main__':
    F = feats()
    h, a = dem()
    z = zfun(h, a)
    out = cut_block(F, z) + layers(F, z) + dated(F, z) + shafts(F)
    man = json.load(open(os.path.join(HERE, 'figures.json')))
    man = [m for m in man if m['file'] not in out] + [{'file': f, 'inputs': {'drafts/richmond-underground/research/features.json': 'see git', 'USGS 3DEP via data/richmond-i195-rocketts': '/tmp/dem/ug'}} for f in out]
    json.dump(man, open(os.path.join(HERE, 'figures.json'), 'w'), indent=1)
    print('\n'.join(out))
