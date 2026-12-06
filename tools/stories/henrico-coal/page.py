#!/usr/bin/env python3
"""Write the Henrico coal page, pages/henrico-coal.md, from story.md and the research files.

    python3 -W ignore drafts/henrico-coal/research/tools/build_gazetteer.py   # the gazetteer
    python3 tools/stories/henrico-coal/page.py

story.md holds the prose. {{places}} is filled from drafts/henrico-coal/research/gazetteer.geojson
(every entry, at the precision of its source) and {{sources}} from research/sources.md, so the
coordinates and sources on the page are the research's own. Made with Claude.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
RES = os.path.join(ROOT, 'drafts/henrico-coal/research')

# Short names, as the text cites them. Ids not listed here are cited by their id.
LABEL = {
    'va-energy-aml': 'VA Energy AML', 'wilkes-1988': 'Wilkes 1988', 'garlock-2025': 'Garlock 2025',
    'usgs-3dep': 'USGS 3DEP', 'usgs-goochland-1890': 'USGS 1890', 'usgs-midlothian-1943': 'USGS 1943',
    'usgs-johnsons-springs-1943': 'USGS 1943 (Johnsons Springs)', 'usgs-westhampton-1936': 'USGS 1936 (Westhampton)',
    'usgs-glen-allen-1936': 'USGS 1936 (Glen Allen)', 'usgs-hylas-1963, usgs-midlothian-1964': 'USGS 1963–64 (Hylas, Midlothian)',
    'usgs-glen-allen-1963, usgs-bon-air-1964': 'USGS 1963–64', 'brymer-1896': 'Brymer 1896', 'gilmer-1862': 'Gilmer 1862',
    'redd-1887': 'Redd 1887', 'redd-1901': 'Redd 1901', 'redd-1916': 'Redd 1916', 'debow-1856': 'De Bow 1856',
    'debow-1858': 'De Bow 1858', 'henrico-marker-hc4': 'HMdb', 'osm': 'OpenStreetMap', 'tiger': 'TIGER',
    'jefferson-notes': 'Jefferson, Notes', 'founders-gw-surveys': 'Founders Online', 'lva-peter-jefferson': 'LVA, Peter Jefferson',
    'monticello-peter-jefferson': 'Monticello', 'snac-peter-jefferson': 'SNAC', 'wm-surveyors': 'W&M Surveyors',
    'nps-tuckahoe': 'NPS Tuckahoe', 'va-energy-midlothian': 'VA Energy, Mid-Lothian', 'pawlett-goochland-roads': 'Pawlett',
    'owner-2026-12-06': 'Chris Busse, December 6, 2026', 'manarin-peple-2011': 'Manarin and Peple 2011',
    'manarin-dowdey-1984': 'Manarin and Dowdey 1984', 'heite-1968': 'Heite 1968', 'hernigle-1991': 'Hernigle 1991',
    'hoffman-1988': 'Hoffman 1988', 'trout-1964': 'Trout 1964', 'bruce-2018': 'Bruce 2018',
    'kimball-1866, davis-evans-1938': 'Kimball 1866', 'dispatch-1876-10-18': 'Dispatch 1876',
    'journal-1911-01-20': 'Evening Journal 1911', 'usbm-smith-1912': 'USBM, Smith 1912', 'newsleader-1912-07-18': 'News Leader 1912',
    'whig-1848-07-20': 'Whig 1848', 'enquirer-1858-05-15': 'Enquirer 1858', 'bpw-reports': 'Board of Public Works',
    'va-1840-tuckahoe-canal-case': 'Tuckahoe Canal v. Railroad, 1840', 'fmsm-1989': 'FMSM 1989', 'patents-nugent': 'Nugent',
}
# Opened while drafting the page, after the research files were written.
EXTRA = [
    ('Virginia Places', 'Charles A. Grymes, "Richmond and Alleghany Railroad", Virginia Places',
     '<https://www.virginiaplaces.org/rail/richmondalleghany.html>', 'cited briefly'),
    ('Henrico County', 'County of Henrico, "Old Coal Pit Railroad Bed" (marker HC-4), county locations page',
     '<https://henrico.gov/locations/old-coal-pit-railroad-bed/>', 'County page; cited briefly'),
]


def cell(s):
    return str(s if s is not None else '').replace('|', '/').replace('\n', ' ').strip()


def j(v):
    if isinstance(v, str) and v[:1] in '[{':
        try: return json.loads(v)
        except ValueError: return v
    return v


def label(i):
    return LABEL.get(i, i)


def where(geom):
    """Coordinates as lat, lon at the source's precision: a point; a line's ends; an area's first vertex and size."""
    if not geom: return 'not placed'
    t, c = geom['type'], geom['coordinates']
    if t == 'Point': return f'{c[1]}, {c[0]}'
    if t == 'LineString': return f'{c[0][1]:.5f}, {c[0][0]:.5f} to {c[-1][1]:.5f}, {c[-1][0]:.5f}'
    if t == 'Polygon':
        ring = c[0]
        lat = sum(p[1] for p in ring) / len(ring); lon = sum(p[0] for p in ring) / len(ring)
        return f'{lat:.6f}, {lon:.6f} (area, mean of outline)'
    return t


def size(sz):
    sz = j(sz)
    if not sz: return ''
    if isinstance(sz, dict):
        out = []
        for k, v in sz.items():
            if isinstance(v, dict):
                ft = v.get('value_ft'); m = v.get('m')
                out.append(f"{k.replace('_', ' ')} {ft} ft" + (f' ({m} m)' if m not in (None, '') else '') if ft is not None else f"{k.replace('_', ' ')} {v}")
            else:
                out.append(f"{k.replace('_', ' ')} {v}" if k != 'as_recorded' else str(v))
        return '; '.join(out)
    return str(sz)


def places(only=None):
    geo = {f['properties']['id']: f.get('geometry') for f in json.load(open(os.path.join(RES, 'gazetteer.geojson')))['features']}
    F = [{'properties': p, 'geometry': geo.get(p['id'])} for p in json.load(open(os.path.join(RES, 'gazetteer.json')))['features'] if only is None or only(p)]
    order = {'inside': 0, 'edge': 1, 'context': 2}
    F.sort(key=lambda f: order.get(f['properties']['box'].split(' ')[0], 3))
    rows = ['| # | Place | Coordinates (lat, lon) | Recorded; how sure; sources |', '|---|---|---|---|']
    for n, f in enumerate(F, 1):
        p = f['properties']
        conf = j(p.get('confidence')) or {}
        loc = j(p.get('location')) or {}
        sure = conf.get('location') if isinstance(conf, dict) else conf
        if not sure and isinstance(loc, dict): sure = loc.get('confidence')
        srcs = '; '.join(f"{label(s['id'])}{', ' + s['where'] if s.get('where') else ''}" for s in (j(p.get('sources')) or []))
        place = f"**{cell(p['name'])}**. {cell(p['kind'])}; {cell(p.get('county'))}; {cell(p['box'])}"
        rec = '. '.join(x for x in (cell(size(p.get('size'))), cell(p.get('now'))) if x)
        rows.append(f"| {n} | {place} | {cell(where(f.get('geometry')))} | {rec}{'. ' if rec else ''}*{cell(sure)}*. {cell(srcs)} |")
    return '\n'.join(rows), len(F)


def sources():
    text = open(os.path.join(RES, 'sources.md')).read()
    part = 'opened'
    out = []
    for line in text.splitlines():
        if line.startswith('## Through'): part = 'through'
        if line.startswith('## Not used'): part = 'skip'
        m = re.match(r'^\| ([a-z][^|]*?) \| (.*?) \| (.*?) \| (.*?) \|$', line)
        if not m or m[1] == 'id' or part == 'skip': continue
        i, src, holder, rights = (x.strip() for x in m.groups())
        tag = ' *Through: not opened; facts taken from a source that quotes it.*' if part == 'through' else ''
        out.append((label(i), f"- **{label(i)}**: {src}. {holder}. Rights: {rights}{tag}"))
    for lab, src, url, rights in EXTRA:
        out.append((lab, f'- **{lab}**: {src}. {url}. Opened December 6, 2026. Rights: {rights}'))
    out.sort(key=lambda x: x[0].lower())
    return '\n'.join(x[1] for x in out), len(out)


def main():
    pl, n = places()
    so, k = sources()
    text = open(os.path.join(HERE, 'story.md')).read()
    text = re.sub(r'<!--.*?-->\n?', '', text, flags=re.S)
    text = text.replace('{{places}}', pl).replace('{{sources}}', so)
    left = re.findall(r'\{\{(\w+)\}\}', text)
    assert not left, f'unfilled tokens: {left}'
    # Every short name the text cites must be in the source list.
    names = {re.sub(r'\s+', ' ', x) for x in re.findall(r'\[([^\[\]]+)\]\(#sources\)', text)}
    known = set(LABEL.values()) | {e[0] for e in EXTRA}
    missing = sorted(names - known)
    assert not missing, f'cited but not in sources: {missing}'
    open(os.path.join(ROOT, 'pages/henrico-coal.md'), 'w').write(text)
    words = len(re.findall(r"[A-Za-z][A-Za-z'’-]*", text.split('## Every place')[0].split('\n---\n', 1)[-1]))
    print(f'wrote pages/henrico-coal.md: {n} places, {k} sources, about {words} words before the table')


if __name__ == '__main__':
    main()
