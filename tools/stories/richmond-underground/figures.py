#!/usr/bin/env python3
"""Write the research figures of the Richmond Underground review page
(pages/richmond-underground-*.webp) from the research inventory.

    python3 tools/stories/richmond-underground/figures.py

These are RESEARCH figures, not isoscape renders: plain plan maps drawn in code from
drafts/richmond-underground/research/ (features.geojson and data/), with a basemap of water,
streets and rail from isoscape's own OSM caches. They exist so Chris can review everything the
research found in the standard story-page pattern; the drawings for any published piece come
from isoscape builds once a form is chosen. Line style is location confidence (solid measured,
dashed inferred, dotted guessed), as in "How it's made". Each picture is written at 1600 px and
3200 px (`-large`). `figures.json` beside this script lists every output with its inputs and their
sha256. Made with Claude.
"""
import hashlib
import io
import json
import math
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection, PolyCollection
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
RES = os.path.join(ROOT, 'drafts/richmond-underground/research')
CASE = os.path.join(ROOT, 'drafts/richmond-underground/casestudy')
PAGES = os.path.join(ROOT, 'pages')
PAPER = '#f4f1ea'
INK = '#2c2b33'
GROUP = {'water': '#1d6fa5', 'rail': '#c2410c', 'canal': '#0f766e', 'burial': '#7e22ce',
         'build': '#475569', 'ground': '#a16207', 'mine': '#57340f', 'other': '#64748b'}
MANIFEST = []
KX = math.cos(math.radians(37.53))   # plan maps keep true shape at Richmond's latitude


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def L(p):
    return json.load(open(p))


def group(f):
    k = (f['kind'] + ' ' + f['id']).lower()
    for g, words in (('burial', ('burial', 'human remains')), ('mine', ('coal', 'mine')),
                     ('canal', ('canal', 'lock', 'turning-basin', 'ship')),
                     ('water', ('sewer', 'stream', 'culvert', 'storage', 'outfall', 'reservoir', 'retention')),
                     ('rail', ('railroad', 'highway', 'expressway', 'plaza', 'steam', 'pedestrian', 'proposed')),
                     ('build', ('building', 'vault', 'capitol', 'cellar')), ('ground', ('ground', 'site', 'magazine', 'jail'))):
        if any(w in k for w in words):
            return g
    return 'other'


def style(conf):
    c = (conf or '').lower()
    return '-' if c.startswith('measured') else (0, (6, 4)) if c.startswith('inferred') else (0, (1, 3))


def lines_of(g):
    t, c = g['type'], g['coordinates']
    if t == 'LineString':
        return [c]
    if t == 'MultiLineString':
        return c
    if t == 'Polygon':
        return [c[0]]
    return []


def xy(cs):
    return [(x * KX, y) for x, y in cs]


def basemap(ax):
    seen = set()
    for fn in ('data/richmond-i195-rocketts/osm.json', 'data/richmond-downtown/osm.json', 'data/broad-belvidere/osm.json'):
        p = os.path.join(ROOT, fn)
        if not os.path.exists(p):
            continue
        water, roads, major, rail = [], [], [], []
        for e in L(p)['elements']:
            if e['type'] != 'way' or 'geometry' not in e or e['id'] in seen:
                continue
            seen.add(e['id'])
            t = e.get('tags', {})
            cs = xy([(q['lon'], q['lat']) for q in e['geometry'] if q])
            if len(cs) < 2:
                continue
            if (t.get('natural') == 'water' or t.get('water')) and cs[0] == cs[-1]:
                water.append(cs)
            elif t.get('highway') in ('motorway', 'trunk', 'primary'):
                major.append(cs)
            elif t.get('highway') in ('secondary', 'tertiary', 'residential', 'unclassified'):
                roads.append(cs)
            elif t.get('railway') == 'rail':
                rail.append(cs)
        ax.add_collection(PolyCollection(water, facecolor='#c9dbe6', edgecolor='none', zorder=1))
        ax.add_collection(LineCollection(roads, colors='#ffffff', linewidths=0.8, zorder=2))
        ax.add_collection(LineCollection(major, colors='#ffffff', linewidths=2.0, zorder=2))
        ax.add_collection(LineCollection(rail, colors='#b8b2a8', linewidths=0.6, linestyles=(0, (2, 2)), zorder=2))
    nhd = L(os.path.join(RES, 'data/usgs-nhd-james-and-basin-streams.geojson'))
    ax.add_collection(LineCollection([xy(c) for f in nhd['features'] for c in lines_of(f['geometry'])],
                                     colors='#9dc0d6', linewidths=1.0, zorder=1))


def save(fig, name, inputs):
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=200, facecolor=PAPER)
    plt.close(fig)
    im = Image.open(buf).convert('RGB')
    for suffix, w in (('-large', 3200), ('', 1600)):
        out = os.path.join(PAGES, f'richmond-underground-{name}{suffix}.webp')
        im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(out, 'WEBP', quality=86)
        MANIFEST.append({'file': os.path.relpath(out, ROOT), 'inputs': {i: sha(os.path.join(ROOT, i)) for i in inputs}})


def plan(name, box, title, raw=True, labels=True):
    feats = L(os.path.join(RES, 'features.json'))['features']
    fig, ax = plt.subplots(figsize=(16, 16 * (box[3] - box[1]) / ((box[2] - box[0]) * KX)))
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set_facecolor('#ebe5d8')
    basemap(ax)
    if raw:
        osm = L(os.path.join(RES, 'data/osm-below-grade-from-caches.geojson'))
        ax.add_collection(LineCollection([xy(c) for f in osm['features'] for c in lines_of(f['geometry'])],
                                         colors='#3f3f46', linewidths=1.2, linestyles=(0, (1, 2)), zorder=3))
        st = L(os.path.join(RES, 'data/city-stream-lines-shockoe-cannons-gillies-almond.geojson'))
        ax.add_collection(LineCollection([xy(c) for f in st['features'] for c in lines_of(f['geometry'])],
                                         colors='#2b8cbe', linewidths=1.6, zorder=3))
        tun = L(os.path.join(RES, 'data/city-tunnel-cso4-5-full-layer.geojson'))
        for f in tun['features']:
            for c in lines_of(f['geometry']):
                ax.plot(*zip(*xy(c)), color='#1d6fa5' if f['properties']['Layer'] == 'TUN-CL' else '#dc2626',
                        lw=3 if f['properties']['Layer'] == 'TUN-CL' else 1.2, zorder=4)
        cso = L(os.path.join(RES, 'data/city-cso-outfalls.geojson'))
        for f in cso['features']:
            x, y = f['geometry']['coordinates'][:2]
            ax.scatter([x * KX], [y], s=12 + 6 * (f['properties'].get('perc_2013') or 0), c='#93c5fd', edgecolors='#1d6fa5', lw=0.6, zorder=5)
    for n, f in enumerate(feats, 1):
        g = f.get('geometry')
        if not g:
            continue
        col = GROUP[group(f)]
        if g['type'] == 'Point':
            x, y = g['coordinates']
            if not (box[0] < x < box[2] and box[1] < y < box[3]):
                continue
            ax.scatter([x * KX], [y], s=110, c=col, edgecolors='white', lw=1.5, zorder=7)
            at = (x * KX, y)
        else:
            ls = lines_of(g)
            for c in ls:
                ax.plot(*zip(*xy(c)), color=col, lw=4, ls=style(f['confidence']['location']), zorder=6, solid_capstyle='round')
            if g['type'] == 'Polygon':
                ax.fill(*zip(*xy(g['coordinates'][0])), color=col, alpha=0.15, zorder=5)
            pts = [p for c in ls for p in c]
            at = (sum(p[0] for p in pts) / len(pts) * KX, sum(p[1] for p in pts) / len(pts))
            if not (box[0] * KX < at[0] < box[2] * KX and box[1] < at[1] < box[3]):
                continue
        if labels:
            ax.annotate(str(n), at, xytext=(9, 7), textcoords='offset points', fontsize=11, weight='bold',
                        color='white', zorder=9, bbox=dict(boxstyle='circle,pad=0.25', fc=col, ec='white', lw=1))
    ax.set_xlim(box[0] * KX, box[2] * KX)
    ax.set_ylim(box[1], box[3])
    ax.set_aspect('equal')
    ax.axis('off')
    ax.text(0.01, 0.99, title, transform=ax.transAxes, va='top', fontsize=14, color=INK, weight='bold',
            bbox=dict(fc=PAPER, ec='none', alpha=0.9))
    ax.text(0.01, 0.01, 'Research figure, drawn in code from the sourced inventory (not an isoscape render). '
            'Numbers are the inventory numbers on the page. Line style: solid measured, dashed inferred, dotted guessed. Data: OSM contributors (ODbL), City of Richmond, USGS. Made with Claude.',
            transform=ax.transAxes, fontsize=8, color='#57534e', bbox=dict(fc=PAPER, ec='none', alpha=0.9))
    save(fig, name, ['drafts/richmond-underground/research/features.json'])


def coal():
    pts = L(os.path.join(RES, 'data/va-energy-aml-points-raw.geojson'))['features']
    col = {'VO': '#b91c1c', 'MO': '#c2410c', 'SP': '#a16207', 'PI': '#65a30d'}
    fig, ax = plt.subplots(figsize=(14, 14 * 0.37 / (0.45 * KX)))
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set_facecolor('#ebe5d8')
    basemap(ax)
    for k in ('PI', 'SP', 'MO', 'VO', None):
        sel = [f for f in pts if (f['properties']['FeatureType'] if k else f['properties']['FeatureType'] not in col) == k] if k else \
              [f for f in pts if f['properties']['FeatureType'] not in col]
        ax.scatter([f['geometry']['coordinates'][0] * KX for f in sel], [f['geometry']['coordinates'][1] for f in sel],
                   s=10, c=col.get(k, '#57534e'), label=f"{k or 'other'} ({len(sel)})", zorder=5)
    ax.set_xlim(-77.80 * KX, -77.35 * KX)
    ax.set_ylim(37.33, 37.70)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.legend(loc='lower right', title='Virginia Energy AML features', fontsize=9)
    ax.text(0.01, 0.99, 'Richmond coal basin: the state\'s 842 abandoned-mine features (raw)', transform=ax.transAxes,
            va='top', fontsize=14, weight='bold', color=INK, bbox=dict(fc=PAPER, ec='none', alpha=0.9))
    ax.text(0.01, 0.01, 'VO vertical opening, MO mine opening, SP subsidence pit, PI pit. Sensitive: open shafts on private land. '
            'Source: Virginia Energy AML map service. Research figure, made with Claude.', transform=ax.transAxes, fontsize=8,
            color='#57534e', bbox=dict(fc=PAPER, ec='none', alpha=0.9))
    save(fig, 'coal-basin', ['drafts/richmond-underground/research/data/va-energy-aml-points-raw.geojson'])


def copy_case(src, name):
    p = os.path.join(CASE, src)
    im = Image.open(p).convert('RGB')
    for suffix, w in (('-large', min(3200, im.width * 2)), ('', 1600)):
        out = os.path.join(PAGES, f'richmond-underground-{name}{suffix}.webp')
        im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(out, 'WEBP', quality=88)
        MANIFEST.append({'file': os.path.relpath(out, ROOT), 'inputs': {os.path.relpath(p, ROOT): sha(p)}})


if __name__ == '__main__':
    plan('downtown', (-77.452, 37.522, -77.408, 37.560), 'Downtown, Shockoe Valley and Church Hill: everything found below grade')
    plan('river', (-77.505, 37.505, -77.400, 37.565), 'The river, Byrd Park to Rocketts', labels=True)
    coal()
    copy_case('2026-12-03-03-feature-research/church-hill-tunnel-ground-profile-r1.png', 'church-hill-profile')
    copy_case('2026-12-03-03-feature-research/haer-va23-sheet2-section-elevation.png', 'haer-locks')
    json.dump(MANIFEST, open(os.path.join(HERE, 'figures.json'), 'w'), indent=1)
    print(len(MANIFEST), 'files')
