"""Append the gazetteer table to report-head.md, writing report.md. Run from research/."""
import json
g = json.load(open('gazetteer.json'))['features']
order = {'inside': 0, 'edge': 1, 'context': 2}
g.sort(key=lambda f: (order.get(f['box'].split(' ')[0], 3), -(f['location'].get('lat') or 0)))
def size(s):
    if not s: return ''
    out = []
    for k, v in s.items():
        if isinstance(v, dict) and 'value_ft' in v: out.append(f"{k.replace('_',' ')} {v['value_ft']} ft ({v['m']} m)")
        elif isinstance(v, dict) and 'm' in v: out.append(f"{k.replace('_',' ')} {v['m']} m")
        elif k in ('diameter_m', 'relief_m'): out.append(f"{k[:-2]} {v} m")
        elif k == 'as_recorded': out.append(str(v))
    return '; '.join(out)[:160]
rows = ['| Box | Id | Kind | County | Lat, lon | Size (source units, m) | Now | Loc. conf. |', '|---|---|---|---|---|---|---|---|']
for f in g:
    L = f['location']
    ll = f"{L['lat']}, {L['lon']}" if L.get('lat') else 'line or none'
    now = (f.get('now') or '').replace('|', '/')[:120]
    rows.append(f"| {f['box'].split(' ')[0]} | {f['id']} | {f['kind']} | {f['county']} | {ll} | {size(f.get('size'))} | {now} | {L['confidence']} |")
open('report.md', 'w').write(open('report-head.md').read() + '\n' + '\n'.join(rows) + '\n')
print(len(rows) - 2)
