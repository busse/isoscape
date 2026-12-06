# isoscape vs. …: claims checked on December 6, 2026

Each lead from the planning session's handoff, re-checked on the web. "Kept" claims go on the
page with the link; "dropped" ones do not appear.

## isoscape itself (checked in the code and the live site)

- No runtime dependencies; Node >= 22.18 (`package.json`: devDependencies only). Kept.
- A place is `regions/<name>.json`; `fetch` then `build`. No key: OpenStreetMap through public
  Overpass mirrors (`src/osm.ts`), elevation from the sources in `src/dem-sources.ts`, each with
  a credit and license. Kept.
- The PNG render needs `rsvg-convert` (README); the SVG needs only Node. Kept as a caveat.
- For a lay person the real path is the tutorial's: a chat that can run code
  (`pages/explore-with-chat.md`). Kept.
- Height sources, downtown Richmond 2026 (build 20261116-212421, meta.json): 3,782 buildings;
  102 heights from a height tag, 472 from floor counts, 3,208 guessed. Kept: the page must say
  most heights are guessed.
- SVG sizes on the live site: downtown 2026 about 15 MB; the James (I-195 to Rocketts) about
  46 MB; Gwynn's Island about 60 MB. CLAUDE.md "Known limits": a 25 MB SVG took a browser
  10 to 20 s to open. Kept as a caveat.

## Google Photorealistic 3D Tiles (terms read)

- Setup: review the terms, a billing account, enable the Map Tiles API, an API key.
  https://developers.google.com/maps/documentation/tile/3d-tiles — kept.
- Map Tiles API Policies: no pre-fetch, index, store or cache except as the terms allow;
  offline uses listed as not allowed; overlays allowed only if not "extracted, traced, or
  otherwise derived by hand or machine" from the tiles; attributions aggregated and shown;
  Print section names only Street View (not for print).
  https://developers.google.com/maps/documentation/tile/policies — kept.
- Google Maps Platform Terms 3.2.3: (a) no scraping, (b) no caching, (c) no creating content
  from Google Maps Content, e.g. tracing outlines or building 3D or terrain models; (vii) no
  training AI models. Last modified August 26, 2026. https://cloud.google.com/maps-platform/terms — kept.
- Printing: Google's geo guidelines allow Maps/Earth content in print in some cases (books up
  to 5k copies; periodicals; business documents), with attribution; not as cover art or in
  books over 5k copies. https://about.google/brand-resource-center/products-and-services/geo-guidelines/
  — kept, as "Google's general rules for print", without claiming they cover tiles rendered in
  one's own app (not stated anywhere read).
- Billing per root-tile request (usage and billing page). Exact price not stated on the page;
  left out. https://developers.google.com/maps/documentation/tile/usage-and-billing — kept.
- Google Earth historical imagery: back as far as about 80 years; 3D buildings turn off when
  historical imagery is on. https://blog.google/products/earth/3-imagery-updates-to-google-earth-and-maps/,
  https://developers.google.com/maps/documentation/earth/historical-imagery — kept.

## Isometric NYC

- Maker's page: Nano Banana / Nano Banana Pro, Veo, Gemini 3 Pro, Opus 4.5; coding agents
  Claude Code, Gemini CLI, Cursor; fine-tuned Qwen/Image-Edit on ~40 input/output pairs (~4 h,
  ~$12); painted from renders of the Google Maps 3D tiles API; consistency "at best 50/50"
  before fine-tuning; ~40k tiles; manual review and fixes; rented H100 under $3/h; served with
  OpenSeaDragon on GitHub Pages. https://cannoneyed.com/projects/isometric-nyc — kept.
- Date: Show HN and press, January 2026 (Gigazine, January 23, 2026). Kept as "January 2026".
- "About 2 GB of paintings that open with roughly 400 KB": not stated on the maker's page.
  Dropped.
- "Projects that followed": one aggregator article only. Dropped.

## Web 3D from open data

- MapLibre GL JS: 3D terrain, building extrusions; WebGL2 with a WebGL1 fallback.
  https://maplibre.org/projects/gl-js/ , https://maplibre.org/maplibre-gl-js/docs/examples/display-buildings-in-3d/ — kept.
- CesiumJS (Apache 2.0) with Cesium OSM Buildings from Cesium ion: needs an ion account and
  access token; ion free for non-commercial use. https://cesium.com/learn/cesiumjs-learn/cesiumjs-quickstart/ ,
  https://cesium.com/platform — kept.
- Union Square: PhiloLabs, Claude Fable 5.1 agents, Three.js from OpenStreetMap and reference
  photos, about two hours and $33 as reported. https://thenewstack.io/ai-agents-3d-playwright/
  (Sep 3, 2026) — kept as "reported". One write-up questions what the two hours measure
  (commit history); say "as reported".
- "Explorable Midtown Manhattan in four days": only a repost of a viral thread, and it used
  Blender and a GPU server. Dropped.
- ArcGIS Manhattan Skyscraper Explorer filters buildings by year built: web 3D can show a
  year where year-built data exists. https://developers.arcgis.com/javascript/latest/showcase/manhattan-skyscraper-explorer — kept.

## Gaussian splats

- Spark (World Labs): MIT, Three.js, WebGL2, streaming LOD since 2.0 (April 2026).
  https://github.com/sparkjsdev/spark , https://worldlabs.ai/blog/spark-2.0 — kept.
- Spark's own splat budgets: Android 1–2 M, iPhone 1–3 M, computer 1–5 M.
  https://sparkjs.dev/docs/performance/ — kept (replaces "3 million struggle on phones").
- PlayCanvas Engine 2.19 / SuperSplat: WebGPU renderer and streaming, June 3, 2026.
  https://blog.playcanvas.com/new-in-supersplat-webgpu-and-streaming-bring-huge-performance-wins — kept.
- Marble (World Labs): worlds from text, image, video or panorama; Free tier up to 4
  generations; Standard $20/month; commercial rights from the $35 Pro plan; launch post says
  from a prompt Marble "must invent all the details" not given.
  https://worldlabs.ai/blog/marble-world-model , https://docs.worldlabs.ai/marble/support/account-billing ,
  TechCrunch launch piece — kept; prices "at the time of writing".

## Blender

- Anthropic's Blender connector, April 28, 2026; built by the Blender developers on MCP;
  analyzes and debugs scenes, batch scripts. https://www.anthropic.com/news/claude-for-creative-work — kept.
- "Reviews call it good at scene assembly, materials, lighting; weak at modeling": no review
  found to cite. Dropped.

## Desktop GIS

- QGIS 3D map view: terrain from a raster, vertical scale, lights, shadows, export as image or
  .obj. https://docs.qgis.org/testing/en/docs/user_manual/map_views/3d_map_view.html — kept.
- ArcGIS Pro: annual user-type licenses; Personal Use is non-commercial.
  https://www.esri.com/en-us/arcgis/products/arcgis-pro/buy — kept (no price quoted).

## The WebGL test (branch test/webgl-view)

Not used: Chris has not judged it. Asked with the outline.
