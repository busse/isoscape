#!/usr/bin/env python3
"""Write the Richmond Underground review page, pages/richmond-underground.md, from story.md and the
research inventory.

    python3 -I drafts/richmond-underground/research/tools/build_features.py   # the inventory
    python3 tools/stories/richmond-underground/figures.py                      # the pictures
    python3 tools/stories/richmond-underground/page.py

story.md holds the prose. {{inventory}}, {{features}}, {{legends}} and {{sources}} are filled here
from drafts/richmond-underground/research/ (features.json, legends.md, tools/sources.json), so
every number on the page is the number in the inventory, with its source. Each source is an H4
under Sources, and each feature's citations link to it. Made with Claude.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
RES = os.path.join(ROOT, 'drafts/richmond-underground/research')
LEAD = ('virginiaplaces-cht', 'virginiaplaces-cso', 'pbs-2026', 'axios-2023', 'structurae-hm')


def anchor(text):
    """GitHub's heading anchor (src/markdown.ts)."""
    return re.sub(r'\s', '-', re.sub(r'[^\w\s-]', '', text.lower()).strip())


def cell(s):
    return str(s or '').replace('|', '/').replace('\n', ' ')


def main():
    feats = json.load(open(os.path.join(RES, 'features.json')))['features']
    src = json.load(open(os.path.join(RES, 'tools/sources.json')))
    used = sorted({s['id'] for f in feats for s in f['sources']} | {r['source'] for f in feats for v in (f['size'] or {}).values() if isinstance(v, dict) for r in v.get('refs', [])} & set(src))
    link = {k: f'[{k}](#{anchor(k)})' for k in used}

    inv = ['| # | Feature | Kind | Location | Depth | Size | Sensitive |', '|---|---|---|---|---|---|---|']
    for n, f in enumerate(feats, 1):
        c = f['confidence']
        inv.append(f"| {n} | [{cell(f['name'])}](#{anchor(f'{n}. ' + f['name'])}) | {cell(f['kind'])} | {cell(c['location'].split(' (')[0])} | "
                   f"{cell(c['depth'].split(' (')[0])} | {cell(c['dimensions'].split(' (')[0])} | {'yes' if f['sensitive'] else ''} |")

    out = []
    for n, f in enumerate(feats, 1):
        out.append(f"### {n}. {f['name']}\n")
        out.append(f"*{f['kind']}*\n")
        if f['sensitive']:
            out.append(f"> **Sensitive.** {f.get('sensitive_why', '')}\n")
        out.append(f['description'] + '\n')
        if f['id'] == 'church-hill-tunnel':
            out.append('::: figure\n![A line chart of the ground surface along the Church Hill Tunnel line, rising from about 24 meters at the west portal to about 51 meters over the middle and falling to about 26 meters at the east portal, with a dashed straight line between the portal levels](richmond-underground-church-hill-profile.webp)\n\n'
                       'Ground over the tunnel line from USGS 3DEP. The dashed line joins the portal ground levels; it is not the rail grade, which no source opened gives.\n:::\n')
        if f['id'] == 'tidewater-connection-locks':
            out.append('::: figure\n![The section-elevation drawing of the Tidewater Connection Locks from HAER VA-23 sheet 2, with dimension strings for the locks](richmond-underground-haer-locks.webp)\n\n'
                       'HAER VA-23, sheet 2 (1971), public domain.\n:::\n')
        d = f['dates'] or {}
        rows = [(k, d[k]) for k in ('built', 'covered', 'altered', 'abandoned', 'rediscovered') if d.get(k)]
        rows += [('now', f.get('now')), ('seen from public ground', f.get('visible_from_public'))]
        c = f['confidence']
        rows += [('confidence', f"location {c['location']}; depth {c['depth']}; size {c['dimensions']}")]
        out.append('| | |\n|---|---|\n' + '\n'.join(f'| {k} | {cell(v)} |' for k, v in rows if v) + '\n')
        nums = [(k, v) for k, v in (f['size'] or {}).items() if isinstance(v, dict)]
        if nums:
            out.append('**Numbers**\n')
            for k, v in nums:
                refs = '; '.join(f"{link.get(r['source'], r['source'])}, {r['where']}: {r['quote_or_figure']}" for r in v.get('refs', []))
                m = f" ({v['m']} m)" if v.get('m') else ''
                out.append(f"- {k.replace('_', ' ')}: **{v['value']}**{m}. {refs}")
            out.append('')
        if f.get('geometry_source'):
            out.append('**Geometry:** ' + '; '.join(f"{link.get(g['source'], g['source'])} {g['where']} {g['quote_or_figure']}".strip() for g in f['geometry_source']) + '\n')
        if f.get('open_questions'):
            out.append('**Open questions**\n')
            out += [f"- {q['q']} *Record:* {q['record']}" for q in f['open_questions']]
            out.append('')
        out.append('**Sources:** ' + ', '.join(link[s['id']] for s in f['sources']) + '\n')

    leg = open(os.path.join(RES, 'legends.md')).read()
    leg = leg[leg.index('\n**'):].strip()

    so = []
    for k in used:
        h, c, u, r = src[k]
        so.append(f"#### {k}\n\n{c}. {h}. <{u}>. Rights: {r}{' **Lead only.**' if k in LEAD else ''}\n")

    text = open(os.path.join(HERE, 'story.md')).read()
    text = re.sub(r'<!--.*?-->\n?', '', text, flags=re.S)
    for k, v in (('inventory', '\n'.join(inv)), ('features', '\n'.join(out)), ('legends', leg), ('sources', '\n'.join(so))):
        text = text.replace('{{' + k + '}}', v)
    left = re.findall(r'\{\{(\w+)\}\}', text)
    assert not left, f'unfilled tokens: {left}'
    open(os.path.join(ROOT, 'pages/richmond-underground.md'), 'w').write(text)
    print(f'wrote pages/richmond-underground.md: {len(feats)} features, {len(used)} sources')


if __name__ == '__main__':
    main()
