# Richmond Underground: case-study log

The running record of the research for a possible "Richmond Underground" piece. One dated,
numbered folder per step beside this file. Board entry: `research-richmond-underground`.
Times are Eastern. Research done with Claude (Opus 5.5) in a cloud session, working alone from
Chris's written brief; Chris was offline and was asked nothing.

## 2026-12-03

### 01. Brief and setup (15:24 to 15:30) · `2026-12-03-01-setup-and-brief/`

- Brief received as a text file (`brief.txt`). Read CLAUDE.md, AGENTS.md, the README's stages
  and board sections, How it's made ("Measured, inferred, guessed"), the floods page and the
  floods research notes (Shockoe Creek watershed, the arch and box, the retention basin), and
  the existing history file (`history/richmond-downtown.json`: Great Basin, canal, open
  Shockoe Creek, Church Hill Tunnel approach), all reused rather than redone.
- **Push refused.** Attaching the repository with push access was denied by the session's
  safety check; read access worked. The branch was built locally and is delivered as a git
  bundle (see `../research/for-chris.md`, item 12). Nothing touched main, cloudflare,
  cf-preview, the site or the store.
- Overpass (four mirrors) failed; OSM below-grade ways were pulled from isoscape's own caches
  (`../research/tools/osm_below_grade.py`, 136 ways).
- No cloud browser was available; the desktop bridge came and went. All work by web search,
  page fetch and direct downloads.

### 02. Broad pass (15:30 to about 15:40 of tool time) · `2026-12-03-02-broad-pass/`

- About 20 web searches across the brief's leads. First list of 22 features, committed
  (`feature-list.md`).

### 03. Feature research (to about 16:00 of tool time) · `2026-12-03-03-feature-research/`

- **City ArcGIS org found** (services1.arcgis.com/k3vhq11XkBNeeOfM, 857 services). Useful
  layers: "Tunnel" (the Hampton/McCloy CSO tunnel centerline, a CAD import with shaft
  entities, which were dropped), Stream_Lines, CSO_Outfalls, the Shockoe Hill district, the
  1930 trolley map. No license stated on any.
- **DPU documents**: Final Plan Report 2024, 2025 Integrated Report, 2022 General Assembly
  report: capacities, the tunnel's 5,400 ft and 14 ft, 15 MG in-line in the arch and box.
- **HAER VA-23** data pages and 8 drawings (public domain): lock sizes, 13.8 ft lift, measured
  lengths on sheet 2 (`haer-va23-sheet2-section-elevation.png`, contact sheet).
- **HAER VA-67** (Fifth Street Viaduct): the Shockoe sewer program under Saville, 1921-25,
  and the enclosed Bacon's Quarter Branch under the valley floor.
- **The Fed**: the Bank's 1975 and 1976 annual reports on FRASER give three levels below grade
  plus a garage and a hole 40-50 ft deep (`frb-richmond-ar-1975-p17.png`, the page image for
  the record).
- **Church Hill Tunnel**: Richmond Planet, Oct. 10, 1925 (Library of Congress ALTO OCR, kept
  here) gives the engine about 75 ft from the 18th Street entrance. Ground profile along the
  OSM line from the cached 3DEP grid (`church-hill-tunnel-ground-profile-r1.png`, data JSON):
  ground rises to about 51 m against 24 and 26 m at the portals. Rail grade unknown.
- **Burial grounds and the well**: DHR's validation report (fill 8-10 ft plus 7-10 ft), the
  2022 NR nomination for the Shockoe Hill district (more than 22,000 burials), the EMSW
  Family Representative Council report (over 50 people; 25-30 ft; about 10 ft unexcavated).
- **Brewery cellars**: NR nomination with vault sizes and coordinates.
- **Coal basin**: Virginia Energy's AML service (842 points in the basin box); raw points kept
  out of git; a 0.02-degree count grid made instead.
- **Dead ends**: HathiTrust 403 (Engineering News-Record 1917); Lumpkin's report PDF 504;
  FEMA FIS URL 404 (copy already on the Mac); Chronicling America OCR 403 (ALTO worked);
  gis.richmondgov.com no answer; no source for surviving streetcar rails; Connection Railroad
  tunnel only as a lead.

### 04. Writing and checks · `../research/`

- `features.json` (24 features) and `features.geojson` (17 with geometry) built by
  `research/tools/build_features.py`; `sources.md`, `report.md`, `for-chris.md`,
  `legends.md`, `data/README.md`.
- Self-check (see step folder 04 notes in this log): GeoJSON loads, all vertices inside
  -77.8..-77.3, 37.3..37.75; no feature cites Wikipedia or an enthusiast site as the source of
  a number (Virginia Places is marked "lead only" wherever it appears); no access or security
  detail; report numbers traced to features.json.
- Board: `research-richmond-underground` added; `board.py check` passes.
- `board.py page` was run and then reverted: pages/board.md on main was stale (last written
  November 26), so regenerating it pulled in other entries' changes too. Left for the
  coordinator to regenerate on main.

### 05. Review map: "total coverage" (15:47 to about 16:05) · `2026-12-03-05-review-map/`

- **15:47, Chris:** "We want total coverage. I want to see it all visually, then we can work to
  redacts things I may not want published as final. Everything we're doing here is from public
  sources."
- Taken as: show every layer, including the two held back (the City tunnel layer's shaft and
  structure entities; Virginia Energy's 842 raw mine points), and add a redaction preview.
  Both raw files are now in `research/data/` with a note.
- A short extra research pass added four features (28 in all): the 1913-1940 steam and
  service tunnels under Capitol Square and the MCV campus (no route sought), the Byrd Park
  Reservoir, the expressway under buildings, the 13th Street tunnel proposal and buried bridge.
- `map/index.html` (Leaflet from cdnjs, no tiles; basemap drawn from isoscape's OSM caches and
  USGS NHD), built by `research/tools/build_map_data.py` into `map/template.html`. Checked in a
  headless browser: no console errors; three screenshots kept here (round 1). Published as a
  private artifact for Chris.

## 2026-12-04

### 06. Standard pattern: unlisted review page (06:42 to about 07:15) · `2026-12-04-06-story-page/`

- **06:42, Chris:** online at his computer; offered a local working folder; "I do want to move away
  from the Claude Artifact toward our standard pattern for the other work we do with Isoscape."
  Asked which folder and whether the pattern is the floods one (an unlisted story page written by
  `tools/stories/<story>/page.py`, tried in the local preview). Answers: he will add the folder
  himself; yes, the unlisted story page.
- `tools/stories/richmond-underground/` (story.md, page.py, figures.py, figures.json) writes
  `pages/richmond-underground.md` (unlisted, shop: false, images: link) and ten research figures
  (`pages/richmond-underground-*.webp`, 1600 and 3200 px). The figures are plan maps drawn in code
  from the inventory and say so; isoscape renders come once a form is chosen. Map markers are the
  page's inventory numbers (round 1 used names, which collided in Shockoe Valley).
- `isoscape explorer` built the static page; checked in a headless browser (no errors;
  screenshots here). `npm test`: 311 pass.
- The artifact page from step 05 is superseded; `map/` stays in the record. Left for Chris: the
  local preview (`ISO-TEST/_preview/`) and the push, once his folder is connected.

### 07. FEMA flood profiles from the Mac (06:50 to 07:05) · `2026-12-04-07-fema-profiles/`

- Chris connected `ISO-TEST` (06:49). His isoscape checkout there is on main at 900cc46 (Nov. 22)
  with uncommitted work, so it was left alone; the branch bundle and a preview tarball went to
  `ISO-TEST/_xfer/`, and the review page was unpacked to `ISO-TEST/_preview/richmond-underground/`
  (index.html, p/, s/), as the floods editorial preview was.
- Read the 2025 FIS (510129V000C) from `isoscape-work/richmond-floods/sources/fema-fis/`. Profiles
  37P-40P are scanned pages 126-129. **Dead end for depth:** the "stream bed" line is the
  overland flow path, at street level (Main St about 20 ft NAVD vs 18.8 ft lidar at Main and 17th;
  Franklin about 19 ft vs 21.8 ft), consistent with FEMA's note that flooding was mapped along
  overland reaches. The conduit inverts are in the SWMM input, "archived project documentation".
  The other PDF there (510129V000.pdf) is the 1998 FIS, which has no Shockoe study. FEMA's portal
  returns a script page, not the PDF, to a direct request.
- 37P kept here (FEMA, public domain), in two halves.

### 08. Seeing below the surface (06:57 to about 07:40) · `2026-12-04-08-below-the-surface/`

- **06:57, Chris:** "do another pass at advancing the visuals ... We haven't visualized map cross
  sections nor things 'below the surface' ... Help me explore some options."
- **06:59, Chris:** "aligning the renderings of different certainties using a set of standard
  visual designs, with differences in approach per design system aligned to the categories of
  the certainty with which we can render a given underground area."
- Built `tools/stories/richmond-underground/certainty.py`, the **certainty grammar**: two axes,
  place (outline ink: solid measured, dashed inferred, dotted guessed) and depth (fill: solid band
  measured, hatched inferred, ghost with "?" guessed, fading curtain unknown); colour by family
  only. Mapping to the cutaway engine's part confidence written into the module.
- `subsurface.py` draws, in that grammar: a key; **Option A** a long section A-A' (Capitol Square
  to Church Hill, 3DEP, x8); **Option B** an isometric block of Shockoe Valley by a new small
  renderer (own axonometric projection, painted far to near: earth faces, buried ribbons, then the
  ground as a thin wash and mesh); **Option C** a depth ladder with the coal shafts beside it.
  Options D to H described in a table on the page, not drawn.
- Rounds: section r1 at x4 was flat and its labels collided (moved to numbered markers and a list
  under the figure, x8). Block r1 in matplotlib 3D could not show anything under an opaque
  surface; r2 replaced it with the painter's renderer; r3 widened it west to take in the Fed and
  Kanawha Plaza, fixed the Shockoe line drawn as a loop (two segments joined), raised the vertical
  scale to x5. Three hand-typed inventory numbers in the figures were wrong (12, 14, 22 for 17, 19,
  25): every number is now looked up from features.json.
- Finding from the section: A-A' meets the Church Hill Tunnel 102 m in from its west portal,
  where the inferred rail lies only about 8 m (26 ft) under the ground.
- Stale text fixed: the FEMA profiles no longer offered as a source of the sewer inverts.
- Preview round 3 at `ISO-TEST/_preview/richmond-underground-r3/`.

## 09. Options D to H drawn or tried (2026-12-04)

Folder: `2026-12-04-09-options-d-h/`

- **07:08, Chris:** "are you able to add any of D-H? Also, I would like a new feature for articles:
  ... an image gallery preview lightbox of all figures (a figure index?) in the article."
- The figure index is a site change, on its own branch `site/figure-index` (log in
  `drafts/site-figure-index/`), merged into this branch so the preview shows it. The underground
  page gets it automatically (14 figures); `page-top-figure-index.png` is the top of the page.
- `options.py` draws E to H in the certainty grammar, every number from features.json:
  **E** the block cut along A-A' (section on the front face); **F** downtown in depth slices, with
  a bottom slice for everything that has no published depth; **G** section A-A' for 1800, 1886,
  1925, 1960 and today, earlier ground lowered only where DHR measured fill; **H** the city's
  depths beside the coal shafts on one scale, no shaft locations.
- Rounds: H r1 labels collided and the Gayton slope drawn as a slant read as a shaft; r2 uses
  leader labels and a hatched bar called a slope. F r1 left several items unlabeled; r2 labels
  each at its first slice. E's tunnel label moved onto the face beside the tunnel.
- **D tried, time-boxed.** The tunnel's first 380 m as 18 parts in a test history file
  (`richmond-underground-test.json`, `regions/richmond-underground-tunnel-test.json`, both kept
  here, removed from the tree). The engine drew them as solids standing on the map
  (`option-d-engine-test.png`): it draws the ground as a flat plan under every part and cannot
  open it, and `section.ts` skips parts that carry an elevation. Using the engine for buried
  things needs a see-through or cut ground: a site decision for Chris, recorded on the page.
- Preview round 4 at `ISO-TEST/_preview/richmond-underground-r4/`.

## Step 10, December 4, 2026: published, unlisted (`2026-12-04-10-publish/`)

- Chris, 08:12: "Publish the figure index and the page as they stand: no redaction, page stays unlisted (public by link only)." On main he chose: merge both branches, hold the Annual companion.
- The planning session fetched the bundle, merged `site/figure-index` and `research/richmond-underground` onto origin/main (312 tests pass, typecheck clean), and pushed main and both branches. The Annual's companion commits stay on the local branch `hold/annual-companion`, unpushed.
- Site: built from the merged main onto a clean copy of the live branch, checked with `previews.py` (0 problems), looked at the page and the floods page at 1280 and 390 px, pushed `cf-preview`, checked it, then pushed `cloudflare` (site commit 61e9a3e).
- Live: https://isoscape.chrisbusse.com/p/richmond-underground (200; `noindex`; absent from the sitemap and the nav; "All 14 figures" present). `previews.py` on the live site: 364 pages, 0 problems.
- Not done: `tools/site/forward.py` (an unlisted page gets no forward from the old address). The page's wording is unchanged, deck included ("A review page for Chris; not for publication."). The flags in `research/for-chris.md` stay open.

## Step 11, December 4, 2026: handoff to the promo session

- Chris, 13:38: he wants a "research preview / request for input" post with the ISOSCAPE-PROMO session ("Do other people have sources? ... What do you know about?").
- The planning session wrote `drafts/richmond-underground/HANDOFF-promo.md` (copied to `ISO-TEST/_xfer/HANDOFF-richmond-underground-promo.md`): what the research has, the gaps a post can ask about, five decisions that are his (where the post sends people, how replies come in, channels, figures, credit), and the rules that bind it. Nothing was posted or sent.

## Step 12, December 4, 2026: the page becomes a research preview

- The promo session's return handoff (`ISO-TEST/_xfer/HANDOFF-richmond-underground-promo-return.md`) records Chris's answers: the Threads post links the existing page; four page edits (title, deck, about box, a "What would help" section with the grouped asks). Chris in the planning session, 14:02: "go".
- Edited `tools/stories/richmond-underground/story.md`, regenerated the page with `page.py` (28 features, 63 sources), 312 tests pass. Previewed on cf-preview, then pushed live. The page stays unlisted and `noindex`.
- Added a link-preview image (`pages/richmond-underground-social.jpg`, cut from the iso-block figure, the post's lead image): before this the page's card showed the 1925 downtown map, and Reply 1 of the thread relies on the card.

## Step 13, December 5, 2026: a reader's photograph, and what it measures (`turning-basin-photo/`)

- The Threads post brought its first lead: a reader's late aunt's photographs. The promo session handed over one photograph as the Federal Reserve Bank's excavation (`ISO-TEST/_xfer/HANDOFF-underground-fed-excavation.md`), asking for sizes from it and a sub-page.
- The planning session's first look did not support that: the print's back is stamped "Kodak ... OCT 1983" (the Bank was occupied in 1978), and the pit holds a boat laid out with a tape and markers. Construction of the James Center began in 1983 on the Great Turning Basin and uncovered boats. Told Chris before measuring. Chris, 10:43: re-aim at the Turning Basin, "with the page presenting the analysis in a way that is respectful to his memory".
- Measured from the horizon and the bulldozer (`analysis.py`, 200,000 samples over ranged inputs; `numbers.json`): pit floor 8.3 m (7.4 to 9.5) below the far street; boat timbers showing 15 m (14 to 17), about 50 ft, which fits a batteau; camera 1.8 m above the far street, as a standing person's would be. The lagging boards could not be counted at this copy's resolution.
- Drafted `page-draft.md` in Chris's voice and `section.svg`. Not in `pages/`, not published. The photograph and the gridded enlargements stay out of git, in `ISO-TEST/_xfer/underground-fed-photo/`, until the family says whether and how it may be shown. No one is named in the repository.
- Open: where the family says it was taken; the skyline buildings (to place the camera); a flat scan of the print; consent and the form of credit.
- 10:59: Chris sent a screenshot of two Threads replies the promo session's check had not logged. Mitchell Lee, December 4: "She photographed the excavation work for James Center and captured one of the galleons long sunk in the turning basin", and, with the photograph, "From 1983. By Rachel Brackett". That confirms the place and year the planning session had inferred, and names the photographer. `page-draft.md` now says so and credits her. Showing the photograph on the site still waits on his yes.
