# WebGL view test: log

## 2026-12-06-01 first view

- 12:15. Chris, after the research answer on rendering approaches (SVG, painted tiles, WebGL,
  photoreal tiles, splats, Blender): "Yes on the small test". The test: the Richmond 2026 scene
  drawn by WebGL, to set against the SVG.
- Scene: `richmond-downtown-time`, year 2026. `export.ts` writes the scene as view meters and
  scene z (height grid 603 × 403, 316 ground polygons, 5,780 ribbons, 3,782 building prisms,
  1,831 bridge pieces), colors from the scene's palette. `viewer.html` draws it with Three.js
  0.160: ground polygons and ribbons painted on one 4096 px canvas laid over the height grid,
  prisms merged into one mesh, a sun with a shadow map, parallel and perspective cameras, a tap
  for a building's name and height. `page.py` fills the page.
- `src/cli.ts`: `loadScene` exported, the only change outside `drafts/`.
- Looked at four headless Chrome renders (software GL): `view-1.jpg` whole frame at isoscape's
  angle, `view-2.jpg` close on the canal and Manchester Bridge, `view-3.jpg` low perspective
  from the south bank with a low sun, `view-4.jpg` phone width (controls then folded by default).
- Sizes: page 4.66 MB (1.08 MB gzipped) plus Three.js 0.67 MB; the archived SVG build of the
  same scene (20261117-093626) is 15.95 MB. 559,392 triangles.
- Faults seen: bridge decks are stepped slabs (each piece's hull at one height); shore edges
  are soft (5 m grid under a painted texture); shadows are coarse (0.9 m per texel); no roof
  shapes, parts with holes are filled, no hillshade bands, contours, rapids, rocks, labels or
  dots; a first frame-time readout measured nothing useful and was removed.
- Not measured: speed on a real phone or laptop (the renders used software GL).
- Shown to Chris as a private artifact, https://claude.ai/artifact/8njHa84XRYa4JPDaw1qWZY
  (`index.html` in this folder is the same page).
- Same hour: handoff to EXPLORER for an "isoscape vs. …" page,
  `ISO-TEST/_xfer/HANDOFF-isoscape-vs.md`, with a line in `sessions/README.md`.
