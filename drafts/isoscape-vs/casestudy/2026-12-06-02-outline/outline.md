# isoscape vs. … : outline and comparison table (round 1, December 6, 2026)

Drafted with Claude for Chris's review. Every claim about another tool is in
`../2026-12-06-01-research/sources.md` with its link; the page will cite each one.

## Title (Chris picks)

1. isoscape vs. photoreal 3D, GIS and painted maps (the handoff's suggestion)
2. Why isoscape draws: how it compares with other 3D city maps
3. isoscape beside photoreal 3D, GIS, splats and painted maps

Deck: "Six other ways to make a 3D view of a real place, what each one needs and gives, and
where each one does better than isoscape."

## Outline

1. **Answer first** (one paragraph). isoscape draws a place from open data as one file that any
   browser opens and any printer prints. Anyone can make one without GIS software, every source
   is named on the map, and a map can show a past year. It looks drawn because Chris draws it
   with code.
2. **Figure 1: the 2×2.** Across: needs a GPU and a live service ↔ opens as a plain file.
   Up: drawn ↔ photoreal. isoscape low-right; photoreal tiles and splats high-left; web 3D in the
   middle; GIS and Blender spread by how they are shared; painted tiles drawn-ish, plain file.
   Drawn in code in the site's palette, no logos.
3. **The table** (below).
4. **What isoscape puts first**, one short section each, each with its honest cost:
   - It opens anywhere. One SVG, no GPU, plugin, account or tile service. Cost: big views are
     big files (15 MB downtown, 46 MB the James, 60 MB Gwynn's Island), and a 25 MB file took a
     browser 10 to 20 s; the camera is fixed (pan and zoom only).
   - Anyone can make one. A small JSON file and two commands, or the tutorial's prompt in a
     chat that can run code. Node 22.18 and nothing else; no key, no paid data. Cost: it is
     still a command-line tool.
   - Every feature has a source, and the map counts what it guessed. Cost: in downtown Richmond
     2026, 3,208 of 3,782 building heights are guessed (102 from a height tag, 472 from floors).
   - It can show a year. Traced Sanborn maps and cited history, back to 1737 in Richmond.
     Cost: older years are sketches, and work to make.
   - It prints and lasts. The same file prints at any size; static files cost nothing per
     visitor; the data is open and credited (ODbL for OSM-derived, CC0 for the traces).
   - It is a drawing on purpose. Line, dot and flat tone leave room for labels, counts,
     cutaways and floods, and say plainly that this is drawn from data.
5. **Six sections**, same order as the table, each: what it is (from its makers' pages), where
   it beats isoscape (said plainly first), then the six answers in prose, with links.
   1. Desktop GIS (QGIS, ArcGIS Pro)
   2. Web 3D from open data (MapLibre, CesiumJS with OSM Buildings, Three.js; the Union Square
      build as reported)
   3. Hosted photoreal 3D tiles (Google Photorealistic 3D Tiles; Google Earth): the terms on
      caching, derived content, overlays and print, quoted briefly and linked
   4. AI-painted isometric tiles (Isometric NYC, from its maker's write-up)
   5. Gaussian splats (Spark, SuperSplat; Marble)
   6. Blender renders (and Anthropic's Blender connector)
6. **Which to use when.** Five or six lines: "To walk a street as it looks today, …", "To
   measure or analyze, …", "To print your neighborhood in 1925, …".
7. **How this page was made.** Drafted with Claude, approved by Chris; claims checked on the
   web on December 6, 2026 (prices and terms change); link to the artist statement.
8. **Sources**, grouped by section.

Not on the page unless Chris says so: the WebGL test (branch `test/webgl-view`).

## Table (round 1)

| | To open it | To make one | Where its facts come from | Printing | Cost | How long it lasts |
|---|---|---|---|---|---|---|
| **isoscape** | Any browser; one SVG file, no GPU | Node 22.18 and a small JSON file, or a chat that can run code | OpenStreetMap, public elevation (USGS 3DEP and others), traced Sanborn maps; named and counted on each map; most heights guessed | The same file, at any size | Free tool, open data, static hosting | Static files; open, credited data |
| **Desktop GIS** | The desktop app, or an image or video exported from it | QGIS (free) or ArcGIS Pro (annual license); GIS skills | Whatever data you load; it can measure and query it | Print layouts, any size | QGIS free; ArcGIS licensed by the year | Project files need the software |
| **Web 3D from open data** | A browser with WebGL | Code, plus a tile source, key or account (Cesium ion) | OpenStreetMap buildings and terrain tiles | A screenshot at screen size | Free libraries; tile hosting may bill | As long as its tile sources stay up |
| **Photoreal 3D tiles** | A browser with WebGL, or Google Earth | An API key and a billing account | Google's aerial capture, as of the day it was flown | Terms bar caching and offline use; general print rules allow some uses with attribution | Billed per session after a free allowance | As long as the API and its terms |
| **AI-painted isometric tiles** | A browser (a zoomable tile viewer) | An image model tuned to a style, GPU time, a look at every tile | Painted from renders of a 3D source; the model can invent detail | A raster at the painted size | GPU rental and image-model fees | Static tiles |
| **Gaussian splats** | A browser with WebGL2 or WebGPU; phones handle 1 to 3 million splats | A capture and training, or a prompt to Marble | What the camera saw; generated worlds invent what the prompt leaves out | Rendered frames | Viewers free; Marble from $20 a month, commercial rights from $35 | Files plus a viewer library |
| **Blender renders** | Images or video | Blender and modeling skill (the connector helps with scripts) | Whatever you import or model | Renders at any resolution | Free software; your time and computer | Image files |

## Where each beats isoscape (one line each, for the sections)

- GIS: answers questions (distances, areas, overlays, queries) and edits data; isoscape only
  draws.
- Web 3D: the reader moves the camera, and the scene can update live from its data.
- Photoreal tiles: look like the place, everywhere Google has flown, with no tracing; Google
  Earth also has decades of historical aerial photos.
- Painted tiles: a rich, playful look at city scale, with texture isoscape's line cannot give.
- Splats: the most lifelike capture of a real space, from a phone video; generated worlds
  need no data at all.
- Blender: full control of light, material and camera; any look at all.
