"""Fill viewer.html with a scene written by export.ts.  python3 -I page.py scene.json out.html [three-url orbit-url]"""
import json, sys
scene, out = sys.argv[1], sys.argv[2]
three = sys.argv[3] if len(sys.argv) > 3 else 'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.min.js'
orbit = sys.argv[4] if len(sys.argv) > 4 else 'https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/controls/OrbitControls.js'
import os
here = os.path.dirname(os.path.abspath(sys.argv[0]))
raw = open(scene).read()
d = json.loads(raw)
html = open(os.path.join(here, 'viewer.html')).read()
html = html.replace('__TITLE__', d['title']).replace('__YEAR__', str(d.get('year') or 'today'))
html = html.replace('__THREE__', three).replace('__ORBIT__', orbit).replace('__DATA__', raw.replace('</', '<\\/'))
open(out, 'w').write(html)
print(out, len(html))
