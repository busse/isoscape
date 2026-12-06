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
