# Henrico coal: research report

Research stage, December 6, 2026; widened at 11:01 the same day to Gaskins Road on the east. Research run with Claude in a cloud session at Chris's
direction; no one was contacted, nothing was signed into. Every fact below carries a source id
from `sources.md`; every feature is in `gazetteer.json` / `gazetteer.geojson` at full precision.
Confidence words follow *How it's made* (measured, inferred, guessed).

## The widened area (December 6, 11:01)

Chris widened the area east to take in Gayton, Deep Run Park, Raintree and Cedarfield. The
widened area is the land enclosed by US 250 (West Broad Street), Gaskins Road, VA 6 (Patterson
Avenue) and VA 288, 45.46 km², in `data/box-wide.geojson`. The first box (to Lauderdale Drive)
is kept as `data/box.geojson`; each gazetteer entry says whether it lies in it (`first_box`).
What the widening adds:

- **The whole Carbon Hill line.** Saunders, Eureka, Gayton, Edge Hill, Barbershop and Deep
  shafts are now inside. The Brymer blueprint of March 10, 1896 (Library of Virginia, 1 in = 100
  ft) shows them with every building of the works and the company village; fitted to three
  state-inventory shafts it places 15 named features within about 120 m [brymer-1896].
- **Saunders Shaft: Chris's decision, to be confirmed.** The fitted 1896 point falls about 30 m
  from the middle of the Discovery United Methodist Church building. Chris remembers the shaft
  there and accepted the point on December 6 (11:42); the page should present it as his
  decision with the 1896 map behind it, and more confirmation is wanted from people who know
  the church site.
- **The Deep Run district's southern end.** Nine Cedarfield shafts "reclaimed by others"
  (located by the state from an engineers' map) and a shaft and subsidence "reclaimed Broad St
  emergency" by Gaskins Road [va-energy-aml].
- **The Henrico (Coal Pit) Railroad.** A straight cut beside county marker HC-4 in Deep Run Park
  and a 1.36 km bank past the pond in Raintree, the line the 1963-64 USGS sheets label "OLD
  RAILROAD GRADE" [usgs-3dep; henrico-marker-hc4; usgs-glen-allen-1963; usgs-bon-air-1964].
- **The village of Gayton** (Kingsley), recorded by the state in 1968 [heite-1968 through
  garlock-2025].
- **The historic maps and topos** for context on the page: see `maps.md`.

## The answer first (first box)

The box (US 250, Lauderdale Drive, VA 6, VA 288; 18.87 km², half Goochland and half Henrico,
with Tuckahoe Creek, the county line, down the middle) holds the **southern end of the Carbon
Hill coal district and the head of the coal's way to Richmond**, not its famous shafts.

- **What was here.** The Coalbrook Slope (Carbon Hill No. 1), driven about 1848 and worked into
  the 1910s, with workings under Tuckahoe Creek into Goochland [wilkes-1988 p.13;
  garlock-2025 pp.85-94]; a field of shallow pits and shafts south of Copperas Creek; the Lucy
  White (Woodward) pits by Patterson Avenue, worked for household coal from about 1762 [hernigle-1991
  through garlock-2025 pp.39-40]; the dredged creek navigation of 1828 from Broad Branch down
  [wilkes-1988 p.6]; and the Tuckahoe and James River Railroad of 1839-40, rebuilt in 1893-94
  [hoffman-1988 through garlock-2025 pp.174-183].
- **What remains.** The state's abandoned-mine inventory recorded 50 point features and 4
  subsidence areas inside the box in 2011-2012 and 2019, every one of them in its southern
  third, between Lakewood Manor and Patterson Avenue [va-energy-aml]. The lidar shows the pits
  with their spoil rings, the Coalbrook bank, and a 940 m railroad grade [usgs-3dep]. Two shafts
  were filled by the state as emergencies (Cm 36, Cm 40). One open hole about 2 ft across (Cm
  39) and a dry shaft 30 ft across and 20 ft deep with slumping sides (Cm 20) were recorded in
  2012.
- **The famous shafts are on the edge.** Saunders, Eureka, Gayton, Edge Hill, Barbershop and
  the Deep Shaft line Gayton Road just east of Lauderdale Drive, 0-700 m outside the box
  [wilkes-1988 Plate 1; va-energy-aml]. The box's eastern edge runs along the Carbon Hill line.
- **The northern two thirds** (Broad Street to Gayton Road and the Goochland slopes west of the
  creek) hold no coal feature in any record opened or in the lidar. The Deep Run Turnpike of 1802
  is its north edge [garlock-2025 p.166].
- **Washington and Jefferson.** Neither surveyed land in the box on the records opened. Peter
  Jefferson, Thomas's father, was a Goochland surveyor and lived at Tuckahoe 1745-52, but the
  creek land was patented 1714-23, before his time. See `land.md`.

## How complete the box is

| Part of the box | Coverage | Basis |
|---|---|---|
| Mine ground south of Copperas Creek and at Coalbrook (0.46 km² within 100 m of a recorded feature, about 2.4% of the box) | high for surface features | 50 AML points, 4 areas, 26 matched in lidar, 16 more lidar entries (3 in no record) |
| Creek bottom, Broad Branch to Patterson Avenue | low | navigation known only by description; no landing, dam or cut located |
| Henrico side, Gayton Road to Broad Street | moderate (negative) | lidar shows no coal earthworks; developed since the 1960s, so filled shafts could hide; AML lists none |
| Goochland side, 288 to the creek | moderate (negative) | lidar and AML show none; West Creek's 1990s grading |
| Underground | low | Wilkes's 1914 skeletal map of Coalbrook exists (Fig. 12) but is not georeferenced |
| East extension (Lauderdale to Gaskins) | moderate | 19 AML points; Brymer 1896 fitted; lidar viewed in 2 km tiles and three close crops, no automated candidate pass; almost all developed since the 1960s |
| Owners and patents | low | four unverified 1714-23 patent abstracts; Woodward tract chain from deed books (through Hernigle) |

## What can be drawn in isoscape, and how sure

- **Measured:** the ground (3DEP 1 m); every AML point and area; the railroad grade where the
  lidar shows it; the creek and county line; today's roads and buildings.
- **Inferred:** the railroad's line on to Patterson Avenue (1890 sheet, ±150 m); the identity of
  pits as Coalbrook, Lucy White or Cottrell's; the navigation along the creek channel.
- **Guessed:** landings, the dam above Route 6, Woodward's Bridge, the Saunders and Edge Hill
  shaft positions, any underground line.
- **Depths:** shafts and slopes have recorded depths (Coalbrook slope 2,400 ft along a 16-35°
  dip; Engine Shaft 185 ft; Deep Shaft about 200 ft) [wilkes-1988 p.13], but no position for the
  bottom of any of them. A section can show them only as recorded lengths on an assumed line.

## Possible forms for the article and its maps (none chosen)

1. **A dated series of the box's south end** (about 1840, 1896, 1943, today): canal and
   tramway; the standard-gauge railroad and the 1896 plant (once the LVA map is read); the empty
   1943 sheet with its one mine symbol; Lakewood Manor and West Creek over the pit field. *Needs:*
   the 1896 map and Gilmer 1862 georeferenced. *Cannot show:* buildings at Coalbrook before 1896.
2. **A plate with the workings under today's streets.** The lidar ground from Lauderdale Drive to
   the creek, every AML point at its place and size, and Wilkes's 1914 Coalbrook map laid under
   it, dipping west beneath the creek. *Needs:* Fig. 12 georeferenced; a decision on drawing an
   underground plan whose position is inferred.
3. **A section along the railroad grade**, from the Saunders Shaft south to Patterson Avenue,
   with the recorded shaft and slope depths hung under it to scale. *Needs:* the grade's whole
   line (1890 and 1901 maps). *Cannot show:* true positions of shaft bottoms.
4. **A set: the box as a big map with numbered boxes** (the set tooling): Coalbrook, the pit
   field, the Lucy White pits, the grade and trough, the navigation's head at Broad Branch, the
   Carbon Hill shafts on the edge, the Deep Run Turnpike. Each box with its one sourced fact.

## Gaps that matter most

1. **Georeferencing Gilmer 1862 and Redd 1887/1901/1916**, now downloaded: they would place the
   1862 "Shaft" labels, the owners' tracts and the railroads on today's ground.
2. **Wilkes Plate 1 inset and Fig. 12, georeferenced**: would place locations 1-10 and the
   Coalbrook workings and settle Lucy White against Cottrell's.
3. **The creek navigation in the box**: Trout 1964 and a close lidar look at the floodplain.
4. **Primary records for the deaths of 1909-1912**: USBM Bulletin 586 and the Richmond papers,
   with names where they give them.
5. **Patent images** for the 1714-23 grants.

## The gazetteer

Generated from `gazetteer.json` by `tools/build_report_table.py`. Box: inside, edge (named in the
record as on Lauderdale Drive or within 250 m), context (up to 1.5 km).
