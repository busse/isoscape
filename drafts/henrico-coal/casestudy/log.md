# Henrico coal: case-study log

The record of how the Henrico coal research was made, kept under Chris's standing rule of
November 21, 2026. Each step has a dated, numbered folder beside this log. Files over about
5 MB stay on the Mac in `ISO-TEST/isoscape-work/henrico-coal/` and are named here.

## 2026-12-06, step 01: the box and the first sources

- 07:18 Chris asked for a new article page on the coal mines and their works in the box of US
  250, Lauderdale Drive, VA 6 and VA 288. 07:23 he ruled that mine locations are not
  sensitive. 08:52 he confirmed the handoff file and started this session, run with Claude
  (Opus 5.5) in a cloud workspace linked to his Mac.
- The box comes from OpenStreetMap road centerlines (Overpass, mail.ru mirror; overpass-api.de
  was at capacity). The code buffers the four roads by 30 m, takes the enclosed face and
  buffers it back, so the edge sits on the centerlines: 18.87 km². Corners: Broad × Lauderdale
  37.653320, −77.621234; Broad × 288 (interchange) 37.664466, −77.656632; Patterson × 288
  (interchange) 37.599811, −77.667203; Patterson × Lauderdale 37.597393, −77.617701.
  `research/data/box.geojson`, `research/tools/box.py`.
- Census TIGER county lines split the box: Goochland 9.69 km², Henrico 9.17 km². Tuckahoe
  Creek, the county line, runs down the middle of the box, so the box holds the creek valley
  and both its banks, not only Henrico.
- Virginia Energy's AML service returns 50 point features inside the box, all in its southern
  third, and none in the northern two thirds.
- Sources opened: Garlock's compilation (2025, state-hosted) and Wilkes, Publication 85
  (1988), whose Plate 1 has a Carbon Hill district inset at large scale. Pub. 85 turned out to
  be online at the state's `commercedocs` path, though the earlier research recorded it as
  "cited, not opened".
- A first look at Lauderdale Drive put most of the Carbon Hill shafts (Saunders, Eureka,
  Gayton, Edge Hill, Barbershop) just east of the box, along Gayton Road. Coalbrook, Cottrell's
  and the Lucy White pits, the Tuckahoe Canal and the railroad's southern grade fall inside.
  See `research/for-chris.md`, question 1.
- Big files on the Mac: `isoscape-work/henrico-coal/raw/` (OSM extracts), `lidar/` (DEM and
  hillshades).

## 2026-12-06, step 02: the lidar pass (about 09:00-09:50)

- 3DEP 1 m, six tiles; one tile returned HTTP 502 twice and came through on the third try.
  Local relief model and multidirectional hillshade (`research/tools/`).
- Automated blobs: 3,102 at ±0.6 m; 470 at ±1 m; 231 of those away from buildings and roads.
  Too many to trust on their own: the review image was then looked at tile by tile (14 tiles,
  `casestudy/.../review-tile-*.png` on the Mac; three small ones in git as
  `06-tiles-t00-t02-t12.png`). Only the south third shows coal earthworks.
- The first look at the south end (`02-first-look-south-hillshade.png`) showed a straight bank
  running northwest-southeast through the pit field, which the AML calls an "old railroad
  grade" (Cm 57). The first trace of it followed a crest-finder at 50 m stations and wandered off
  the bank (`07-marked-mine-ground-round1-wandering-trace.png`); the second is a straight line between the bank's
  visible ends, 940 m. Averaged cross-profiles put it only 0.1-0.3 m above the ground beside it,
  which is less than the single stations (up to 1.8 m) suggested.
- AML points sit 10-40 m from the pits they describe in many places; 26 of 50 match a lidar blob
  within 15 m.

## 2026-12-06, step 03: old maps

- USGS historical sheets as GeoTIFFs (the GeoPDFs would not open: the PDF driver here has no
  renderer). Reprojected to the DEM grid at 2 m and clipped at the quad lines.
- 1890 Goochland 1:125,000: the T&JR runs from Gayton south and southeast through the box,
  about 300 m northeast of the lidar bank.
- 1943 Midlothian: no railroad; one mine symbol 40 m from AML Cm 29 (NOVA swim center shaft).
- Wilkes Plate 1, Carbon Hill inset, rendered at 300 dpi; not georeferenced (for-chris item 4).
- The LVA, UNC, LOC and Yale viewers were not opened: no cloud browser in this session.

## 2026-12-06, step 04: writing and checks (about 09:50-10:10)

- `research/tools/build_gazetteer.py` writes the gazetteer (97 entries: 79 inside, 10 edge, 8
  context; 92 with coordinates); `build_report_table.py` writes the table into `report.md`;
  `check.py` (output in this folder) checks the GeoJSON against the box, that every mine
  feature has coordinates, that every source id is listed, and that no Wikipedia or enthusiast
  site is cited.
- The first check listed three edge shafts (Eureka, Edge Hill, Barbershop) without coordinates;
  they now carry guessed points from the street descriptions, and the Gayton Shaft takes the
  AML point the inventory calls "Gayton emergency" (Ch 2).
- Transfer to the Mac: files sent as images were rewritten in transit (a TIFF part and the PNG
  hillshade came back a few kilobytes larger). The DEM was re-sent gzipped and checks out
  (SHA-256 387f8f96…c12). The PNGs on the Mac may differ from the originals in metadata only;
  their parts and a failed first copy are in `lidar/_to_delete/` for Chris to remove.
- Board: `story-henrico-coal` added at research, waiting on Chris; `board.py check` passes.
- Round 2 of the marked figure (in `research/lidar/`) draws the straight trace; it runs 4-8 m northeast of the bank's crest, inside the trace's stated accuracy.

## 2026-12-06, step 05: widened east, the old maps opened (11:01-11:40)

- 11:01 Chris: widen east to Gayton, Deep Run Park, Raintree and Cedarfield (Three Chopt); use
  Claude in Chrome on any site; readers who know the historic maps and USGS topos should find
  them on the page. The widened area is the land inside US 250, Gaskins Road, VA 6 and VA 288
  (45.46 km²); all four named places fall inside.
- 11:13 Chris approved downloading the five map scans (question and answer in this session).
- LVA: the "Gayton" map is G. W. Brymer's blueprint of March 10, 1896, 1 in = 100 ft, north to
  the left. Its descriptive panel was read from screenshots after a JavaScript read of the page
  was refused by a safety check; the image came through the LVA's IIIF server. Every label in
  the building band was read in seven half-resolution crops (on the Mac in `maps/_working/`).
- The blueprint was fitted to three inventory shafts (Gayton Ch 2, Deep Cm 30, Coalbrook Cm 40)
  by a similarity transform: 0.2523 m per half-resolution pixel against 0.258 from the stated
  scale, residuals 40-120 m. A mirrored fit was tried and rejected: north-left with east at the
  top is a plain rotation, and the text reads correctly.
- UNC (Gilmer): a bot check page cleared by itself after a few seconds; the 818 MB original TIFF
  came down to the Mac. Not georeferenced yet.
- LOC (Redd 1887, 1901, 1916; De Bow 1856) and Yale (De Bow 1858) through their IIIF services.
- USGS 1963 Glen Allen and 1964 Bon Air label an "OLD RAILROAD GRADE" past a pond on Stony Run;
  the lidar shows a straight 1.36 km bank on that line in today's Raintree, and a straight cut
  through the site of county marker HC-4 in Deep Run Park.
- Wide DEM: six more tiles; the review image ran out of memory once at full size and was
  rebuilt in 2,500-px column blocks.
- Gazetteer: 172 entries (127 inside the widened area); `check.py` passes against the wide box.
- 11:35 Chris asked for PNGs to judge the Saunders Shaft placement: `08-` (round 1, labels unreadable), `09-saunders-three-panels-round2.png`, `10-brymer-1896-saunders-as-drawn.png`. The fitted Saunders point falls 28 m from the center of the Discovery UMC footprint in OSM.
- 11:42 Chris: "I remember" the Saunders Shaft at the fitted 1896 point by the church. Recorded in the gazetteer, `legends.md`, `for-chris.md` and `report.md` as his decision, flagged for more confirmation from people connected with the church (Chris to ask; nobody contacted from this session).

## 2026-12-06, step 06: then-and-now strip, first draft (11:48-12:00)

- `strip.py`: one frame across USGS 1890, Brymer 1896 (warped by its fit), USGS 1936/43, USGS
  1963/64 and lidar. Whole area at 16 m/px; Gayton-Coalbrook close-up at 4 m/px. Round 1 of the
  close-up used the plain hillshade, which reads flat at 4 m/px; round 2 swaps in the local
  relief image. Both kept. Sent to Chris: round 2 and the whole-area strip.

## 2026-12-06, step 07: first isoscape render (11:50-12:40)

- `regions/henrico-coal-wide.json`: 8.9 x 7.7 km frame centered on the widened area, camera
  facing north (from the south), no snap, terrain x3, 5 m contours, minimum building 30 m².
- Fetch: 30 OSM tiles (Overpass at capacity; mail.ru mirror answered; five rounds over about 20
  minutes) and 42 3DEP pieces (two 502s, retried). 39,157 OSM elements; 19,956 buildings, 93 with
  levels, the rest guessed heights.
- Build with `--png --width 5200`: about 1 minute; 68 MB SVG. Archived in the explorer as
  20261206-123443-henrico-coal-wide.
- `iso_marks.py` places the gazetteer on the PNG with `isoscape locate` (2,230 vertices). The
  first marked image carried a draft number in its title; rough drafts take none (README), so
  it was redrawn without one.
- Board: the story entry stays at research; the render is a rough draft of a story figure, not
  a plate, so it has no board entry of its own.
