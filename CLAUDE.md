# isoscape — working contract

Read README.md for what this is. This file is the rules for changing it. Notes for agents helping
someone use isoscape (the reference site and the shop) are in AGENTS.md:

@AGENTS.md

## Conventions

- **View meters.** Everything after `view.toView` is in meters on the view plane: E′ across the
  frame (left → right), N′ into it (near → far). The camera looks along +N′, so *nearer means
  smaller N′*. Screen y grows downward. Don't introduce a second coordinate system.
- **Ring orientation.** Building outers are counter-clockwise and holes clockwise, in view
  meters, so the outward normal of edge a→b is (dy, −dx) for both. A wall is visible when that
  normal has a negative N′ component.
- **Palettes hold every color and line weight.** No hex values outside `palette.ts`.
- **No runtime dependencies.** Node ≥ 22.18 runs the TypeScript directly, so keep to erasable
  syntax: no enums, no namespaces, no parameter properties. `npm run typecheck` enforces it.
- **The cache is the source.** `build` never touches the network. Only `fetch` does.
- **Two heights.** `terrain.elevation(p)` is meters above sea level, used for contours, slopes
  and rapids. `terrain.z(p)` is scene height: (elevation − datum) × exaggeration, used for
  drawing. Building heights and bridge clearances are true meters added to scene z.
- **Strip seams.** Strips lap toward the camera only (by up to 8 m), into ground the next strip
  repaints, so no seam shows at any zoom and no lap covers a standing item. Never lap away from
  the camera.
- **Say how the work was done.** Chris is the artist and draws the maps. isoscape is the tool
  he draws with, built with Claude; Claude is software he runs on it (see
  `pages/artist-statement.md` and his talk). So "I drew", "I traced" and "drawn by Chris
  Busse" in his voice are right. What is never right is claiming manual work: nothing is drawn,
  traced, modeled or set "by hand", and machine work is never "hand-drawn". Where it helps,
  say the work was done with Claude or in code. Anything Claude drafts for publication says so,
  and may point to the artist statement.
- **Claude is a tool.** (Chris's standing rule, November 27, 2026.) In the work and in every
  word written about it, never anthropomorphize Claude or any AI. It is software Chris uses, as
  his talk "Humans, Art, Tools, and AI" and his artist statement say: he sets the rules, looks at
  what comes back and decides what to keep. So Claude is never a collaborator, partner,
  colleague, co-author, reader or "the two of them", and nothing is done "together" with it.
  Chris (or the studio, the project, a round, a test, a check, the code) is the one that acts;
  Claude is the instrument ("with Claude", "in a Claude session", "he uses Claude to ..."). Give
  software only mechanical verbs (runs, draws, fills, counts, writes, flags, lists, returns),
  never mental or social ones (decides, notices, understands, sees, reads, catches, misses,
  judges, agrees, makes a mistake). A session, an inspection or a check is a thing that is run,
  not someone: "the inspection lists 13 faults", never "the inspector found". Errors belong to
  the output or the process ("the first pass did not show it", "accepting them without a look
  was a mistake"), not to an agent. Write in the active voice with people and concrete things as
  subjects; do not hide who acted behind passives.
- **Keep the case-study record.** (Chris's standing rule, November 21, 2026.) Preserve the work
  as it goes so its development can be told later: every render, chart, map and draft that was
  shown to Chris or looked at, every round of it (write each round to a new file, never over
  the last), the notes, the questions put to Chris with his answers, decisions, dead ends,
  fixes and timings. Keep them in `drafts/<piece>/casestudy/`: one dated, numbered folder per
  step (`2026-11-21-02-edge-test/`) and a running `log.md`, next to the piece's `effort.md`.
  Files over about 5 MB stay on the Mac in `ISO-TEST/isoscape-work/<piece>/casestudy/`, and
  the log says where. Commit the record with the work it describes.
- **Pages say what the code does.** `pages/how-its-made.md` describes the pipeline with real
  numbers (thresholds, defaults, distances). When you change one of those in the code, change
  the page in the same commit.
- **Ground paints in strips, far to near,** and items slot in after the strip holding their
  near edge (`flushTo` in `render.ts`). Anything new on the ground goes into `paintStrip`,
  clipped to the strip, densified and draped, never painted as one whole polygon.

## The loop

Never judge a change from the numbers alone. Look at it:

```sh
node bin/isoscape.js build <region> --png --width 3400
# then view out/<region>.png, or crop it: magick out/<region>.png -crop 1200x800+X+Y crop.png
node bin/isoscape.js info <region>     # counts and height sources
npm test && npm run typecheck
```

Before publishing any change to shared drawing code, run `npm run check:visual` and look at
`out/check/index.html` (see "Visual check" in the README).

Every build lands in the explorer (`out/index.html`). When iterating, pass
`--note "<what changed>"` so the explorer says what each build was for, and compare against
the previous one (`C`) before judging. Use `--no-archive` for throwaway checks.

## Where to change what

| To change | Edit |
|---|---|
| what is fetched | `overpassQuery` in `osm.ts` |
| what a tag means (ground kind, road width, height guess) | `classify.ts` |
| camera, snap | `view.ts`, `chooseBearing` in `scene.ts` |
| how a building or bridge is drawn | `extrude` / `bridgePieces` in `scene.ts` |
| what occludes what | `compare` in `order.ts` |
| SVG structure, layers, the viewer page | `render.ts` |
| colors, weights, dot size | `palette.ts` |
| elevation fetch and storage | `dem.ts` |
| an elevation source (URL, decoding, reprojection, credit) | `dem-sources.ts`; TIFF decoding in `rasters.ts` |
| lattice towers, roof shells | `spire`, `isLatticeTower`, `isShellRoof` in `scene.ts` |
| height grid, river surface, rocks, rapids, contours | `terrain.ts` |
| hillshade light, rapids marks, strip painting | `paintStrip` in `render.ts` |
| a place | `regions/<name>.json` |
| the build archive, git stamping, thumbnails | `archive.ts` |
| the explorer page | `explorer.ts` |
| a content page (How it's made, About, a new one) | `pages/<slug>.md`; see "Adding a page" in the README |
| how pages are loaded and linked; the Markdown subset | `pages.ts`, `markdown.ts` |
| the compare divider, shared by the viewer's Compare mode and a page's `::: compare` figure | `src/compare.ts` |
| the per-build "How this view was made" text | `makeStory` in `story.ts`, shared by the explorer and the static map pages (it links to `pages/how-its-made.md` section ids) |
| the static pages for search engines (`p/`, `m/`, `sitemap.xml`), their URLs, head tags and JSON-LD | `static-pages.ts`; shared CSS from `explorer.ts`; "Static pages and search" in the README |
| building an old commit into the archive | `backfill.ts` |
| dated series: year built, era rules, curated history | `history.ts`, `asOf` in `scene.ts`, `history/<series>.json` |
| ground put back before a later cut or fill | `ground` in `history/<series>.json`; `restoreGround`, `lowerGround` in `terrain.ts` |
| tracing fire-insurance maps (georeference, trace, lifespans) | `tools/sanborn/*.py` → `history/sanborn/` |
| a pick-out (`--with`: buildings in a polygon or a count's ids) or an island (one polygon drawn alone) | `Highlight`, `Island` in `history.ts`; `switches` in `history/<series>.json`; drawn in `scene.ts`, `render.ts` |
| a story page's text, numbers, charts and views | `tools/stories/<story>/`: `story.md` → `page.py` → `pages/<slug>.md` (never edit the page itself); `charts.py`, `views.py`, `timeline.ts`; counts in one data file (Jackson Ward: `tools/sanborn/jw/counts.json`) |
| a set: a big map framed by numbered boxes, its prints and page | `sets/<name>.json`, `tools/sets/set.py`; "Making a set" in the README |
| one building modeled close up (parts, tracks, canopies, trains) | `tools/stations/<name>.py` → `history/<name>.json`; `src/parts.ts` |
| a cutaway: the cut plane, sections, plan, flat section, its sheet | `cutaway` in `regions/<name>.json`; `src/cutaway.ts`, `src/cutaway-scene.ts`, `src/section.ts`; `cutaways/<name>.json`, `tools/cutaway/sheet.py`; "Cutaways" in the README |
| release records: what each sold design was made from, and how to remake it | `tools/release/` → `releases/` |
| stages, the production board, asset versions, the inspection checklist | `catalog/pipeline.json`, `tools/release/board.py` (→ `pages/board.md`); "Stages and the board" in the README |
| plate numbers, the taxonomy, the printed title block | `catalog/plates.json`, `tools/release/plates.py`, `tools/print/titleblock.py`, `tools/release/stamp.py`; "Plates" in the README |
| a published piece corrected or redrawn | `pages/changes.md` (and the store's `changes_page.py`): every change, dated, with the piece's version |
| the visual check: watched views, crops, tolerance, its report | `tools/check/views.json`, `tools/check/visual.py`; baseline in `tools/check/baseline/` |
| a flood (experimental): the fill, floodwalls, ponds, counts; its drawing and colors | `src/flood.ts`; `floods`, `floodwalls` in `regions/<name>.json`; buildings, bridges, walls in `scene.ts`; the flood layers in `paintStrip` in `render.ts`; `flood` and `FLOOD_STYLES` in `palette.ts`; the spill-path analysis, the d1 region, plates and counts in `tools/floods/` (→ `regions/richmond-floods-d1.json`, `drafts/richmond-floods/counts.json`); "Floods" in the README |
| strict occlusion (convex pieces, x-ray band masks, the painted-over check) | `occlusion` in `regions/<name>.json`; `convexPieces` in `geom.ts`; `src/occlusion.ts`; `flushUnder` in `render.ts`; `compare` in `order.ts`; `tools/floods/d3/occlusion.ts` |
| ground a missing levee may protect (`unknown`), bridge decks under a flood, the river's color on a flood plate | `unknown` in a flood in `regions/<name>.json`; the unknown field in `scene.ts` (flood setup) and `paintStrip` in `render.ts`; deck pieces under water in `scene.ts` (`underFlood`); the water color at the top of `renderSvg` |
| traced footprints under a building of the year (`tracedCovered`), traced buildings and piers in a flood | `tracedCovered` in `regions/<name>.json`; `coveredShare` and the traced loop in `scene.ts`; pier bands in `bridgePieces` in `scene.ts`; `tools/floods/rc1/covered.ts` |
| a flood series' sheets at print size and every word on them, with sources (the Gaston rain panel: `rain` in `notes.py`) | `tools/floods/rc1/notes.py` → `drafts/richmond-floods/notes.json`; `tools/floods/rc1/sheet.py`; `tools/floods/d3/boxes.json` |
| a rain pool held behind a wall (`citySide`) | `citySide` in a pond in `regions/<name>.json`; `PondSpec`, `fillFlood` in `src/flood.ts`; pond setup in `scene.ts` |
| a flood series' period city: presence calls from dated photographs, lifespans from them, the unconfirmed look | `tools/floods/period/` → `history/evidence/richmond-floods.json`; `evidenceEnd`, `evidenceStart`, `applyEvidence` in `history.ts`; `paleItem` in `scene.ts`; `unconfirmed-*` in `FLOOD_STYLES`; "Floods" in the README |
| placing streetcar lines from named corners | `tools/streetcars/build.py` (routes in `tools/streetcars/routes.json`) |

## Stages

Image work moves rough draft → working draft (d1, d2 …) → final draft (rc1, rc2 …) → final
production, each only through its gate: Chris says it is worth pursuing; Chris approves the look;
Chris approves release. Stories move research → outline → fact check → outside review →
published. The board, `catalog/pipeline.json`, says where everything is; keep it current with
`tools/release/board.py set`, and `board.py check` must pass. See "Stages and the board" in the
README for the stages, the inspection checklist and the board.

- A plate version (title block, store) is given only at final production. Drafts never appear in
  the store, on the Changes pages or in a title block.
- Files and builds carry an asset version, MAJOR.MINOR.PATCH: MAJOR the edition (the only number
  the block prints), MINOR a revision of the art within an unsold edition, PATCH the same art
  re-stamped; drafts are prereleases of the next edition (`1.0.0-d2`, `4.0.0-rc1`).
- A final draft gets one inspection against the README's fixed checklist, at most one fix round
  and a targeted recheck. Faults seen only up close go on the design's accepted-faults list and
  are not reported again; nothing in "Known limits" is reported either.
- A third fix round at any stage needs Chris's say-so (`budget_note`).
- After release, changes are batched into planned editions with a stated reason: factual
  correction, wall-visible fault, or improvement.
- Version numbers printed before November 18, 2026 stay as they are.

## Release records

Every design for sale must stay revisitable. Publishing or redrawing one is not done until
`tools/release/record.py <store> <design> --release` has written its record and
`tools/release/check.py <store> <design> --rebuild` passes; commit `releases/` with the board.
**Frozen once sold:** an edition that any order includes is never changed; the next change is a
new edition (`-vN` files, catalog `version`, `pages/changes.md`). An edition with no orders, as
the store's counts say (`orders.py counts`, then `board.py orders`; "unknown" counts as sold),
may be replaced in place by corrected art as a revision (`-v3.1` files, catalog
`asset_version`, record kind `revision`), with a dated line on `pages/changes.md` if it is on
sale. A piece released but not for sale (no plate, no store) gets an editorial record instead:
`record.py --editorial` and `check.py --editorial`. See "Release records" and "Stages and the
board" in the README.

## Known limits

- The hillshade is drawn as 24 nested bands each way, traced between 5 m grid nodes, so at
  extreme zoom a band's edge shows as a faint step in shade, and its bends as short straight
  runs.
- Rapids come from the lidar's water surface, read along the channel over 200 m and only
  10 m or more from shore, so they sit where the hydro-flattening put its steps (on the James
  the north channel beside Belle Isle reads level, its drop all at the dam below). A polygon
  far off from the real channel can still produce false falls.
- Big regions make big SVGs (the I-195 to Rocketts view is about 36 MB; at 25 MB it took a
  browser 10–20 s to open). Use the `--png` render for quick looks.
- One bad OSM tag must never break a build: parse every numeric tag defensively (one
  building's `building:min_level` is "federal").
- Bridge ways that fork at a junction ramp at the fork if no other bridge way touches it.
- Skyways (footbridges up to 80 m with an end at a building) are not drawn: OSM rarely gives
  their floor. Side-by-side ways of one street are grouped into one deck (`groupDecks`), but only
  where they run within 15 m of each other their whole length; a sidewalk that turns off its
  street partway keeps its own profile and can sit a little apart in height.
- Buildings must sit wholly inside the frame to be drawn. Bridges are cut at the plate's
  edges.
- A dated series shows only surviving buildings plus what is curated in `history/`; every
  curated item and era rule must cite a source (or say plainly that it is approximate).
  Traced Sanborn buildings that fall on water, within 12 m of a viaduct's center line, on a
  track, or under ground more than 3 m above their floor near a later road (8 m anywhere) are
  left out whole, not trimmed; their heights are assumed from their material.
- Ground put back before a later work (`ground` in a history file) is an estimate: inside its
  outline the lidar is replaced by a membrane from the rim and the streets that crossed at grade,
  or narrow banks are taken down (25 m opening). Relief smaller than the outline's width (a
  knoll, a ravine head) is lost; in Jackson Ward the error is about 2 m (95%) mid-trench and 3 to
  4 m or more at its ends, and the I-95 bench on the Shockoe Valley side and the Leigh Street cut are kept as measured.
- Outside the US, terrain is only as fine as its source: Copernicus is a 30 m *surface* model
  (trees and roofs included), and Terrain Tiles is 30 m SRTM in much of the world. Every source
  must carry its credit and license in `dem-sources.ts`; the maps, explorer and prints use them.
- Concave footprints that interlock can form an ordering cycle, which is broken by depth (a
  region with `occlusion: "strict"` draws them as convex pieces instead; see `src/occlusion.ts`).
- With terrain, water mapped as an area narrower than a grid cell, with no grid node inside it,
  is not drawn; where the lidar finds mapped water more than 1.5 m above the river, or a bar
  in midstream, the shore there follows the 5 m grid (smoothed) rather than the outline.
