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

| Box | Id | Kind | County | Lat, lon | Size (source units, m) | Now | Loc. conf. |
|---|---|---|---|---|---|---|---|
| inside | aml-dg16 | vertical opening (shaft or air shaft) | Henrico | 37.6453383, -77.5733785 |  | reclaimed Broad St emergency (state inventory, 2011-06-29) | measured |
| inside | aml-dg15 | vertical opening (shaft or air shaft) | Henrico | 37.6452917, -77.5735568 |  | reclaimed Broad St subsidence (state inventory, 2011-06-29) | measured |
| inside | aml-dg63 | pit | Henrico | 37.6442483, -77.5747885 |  | possible mine feature, cuts railroad in half, large rock covering pit (put there on purpose?) (state inventory, 2012-01- | measured |
| inside | aml-dg5 | vertical opening (shaft or air shaft) | Henrico | 37.634037, -77.5835539 |  | Previously reclaimed shaft, shaft reclaimed by others | measured |
| inside | aml-dg72 | pit | Henrico | 37.633855, -77.5836335 |  | Cedarfield shaft 5, reclaimed by others, location approximate based on map provided by engineers (state inventory, 2012- | measured |
| inside | aml-dg71 | pit | Henrico | 37.633795, -77.5834868 |  | Cedarfield shaft 4, reclaimed by others, location approximate based on map provided by engineers (state inventory, 2012- | measured |
| inside | aml-dg70 | pit | Henrico | 37.6337083, -77.5837901 |  | Cedarfield shaft 6, reclaimed by others, location approximate based on map provided by engineers (state inventory, 2012- | measured |
| inside | aml-dg69 | pit | Henrico | 37.6335517, -77.5836518 |  | Cedarfield shaft 8, reclaimed by others, location approximate based on map provided by engineers (state inventory, 2012- | measured |
| inside | aml-dg68 | pit | Henrico | 37.633545, -77.5838135 |  | Cedarfield shaft 7, reclaimed by others, location approximate based on map provided by engineers (state inventory, 2012- | measured |
| inside | aml-dg66 | pit | Henrico | 37.6327733, -77.5840418 |  | Cedarfield shaft 14, reclaimed by others, location approximate based on map provided by engineers (state inventory, 2012 | measured |
| inside | aml-dg67 | pit | Henrico | 37.6326217, -77.5838501 |  | Cedarfield shaft 13, reclaimed by others, location approximate based on map provided by engineers (state inventory, 2012 | measured |
| inside | aml-dg65 | pit | Henrico | 37.6325967, -77.5840035 |  | Cedarfield shaft 12, reclaimed by others, location approximate based on map provided by engineers (state inventory, 2012 | measured |
| inside | aml-dg64 | pit | Henrico | 37.6325767, -77.5840268 |  | Cedarfield shaft 11, reclaimed by others, location approximate based on map provided by engineers (state inventory, 2012 | measured |
| inside | brymer1896-shaft-no-buildings-1-mile-to-north-gayton | shaft (1896 map) | Henrico | 37.632437, -77.638403 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | saunders-shaft | shaft | Henrico | 37.63089, -77.638305 | 220 ft shaft; Coke seam at 200 ft; 20 ft sump | Developed land; see the AML points along Gayton Road (Ch 1, Ch 2, Cm 29-32). | inferred (1896 map fit) and owner recollection; awaiting confirmation |
| inside | brymer1896-saunders-shaft | shaft (1896 map) | Henrico | 37.63089, -77.638305 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | aml-ch1 | vertical opening (shaft or air shaft) | Henrico | 37.6295525, -77.6380661 |  | reclaimed shaft, reclaimed by owner (state inventory, 2012-03-02) | measured |
| inside | brymer1896-old-shaft-red-near-eggette-plant | shaft (1896 map) | Henrico | 37.627685, -77.638128 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | brymer1896-eggette-plant | works building (1896 map) | Henrico | 37.627615, -77.637891 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | eureka-shaft | shaft | Henrico | 37.6275, -77.6382 | 230 ft to the Coke seam (Wilkes); 288 ft (Kimball 1866) | Developed land; see the AML points along Gayton Road (Ch 1, Ch 2, Cm 29-32). | guessed |
| inside | brymer1896-gayton-shaft | shaft (1896 map) | Henrico | 37.62541, -77.638047 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | aml-ch2 | vertical opening (shaft or air shaft) | Henrico | 37.625371, -77.6376006 |  | reclaimed Gayton emergency (state inventory, 2012-03-02) | measured |
| inside | gayton-shaft | shafts and slope | Henrico | 37.625371, -77.637601 | Breaker/Orchard shaft 180 ft; new shaft 325 ft; slope 1000 ft at 30 degrees; longest level 3000 ft | Developed land; see the AML points along Gayton Road (Ch 1, Ch 2, Cm 29-32). | measured (AML GPS) |
| inside | marker-hc4 | historical marker | Henrico | 37.62535, -77.58603 |  | Standing (as of HMdb's 2010 photographs). | inferred |
| inside | gayton-village | miners' village | Henrico | 37.624, -77.611 | about 40 duplex miners' houses of 6-8 rooms (Garlock from period accounts) | Kingsley subdivision; no structures survive per Garlock. | guessed (+/- 400 m) |
| inside | brymer1896-commissary | building (1896 map) | Henrico | 37.623886, -77.638683 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | aml-cm 33 | subsidence area | Henrico | 37.6230357, -77.6360823 |  | 3-2-12, large spoil pile, mine dump area? | measured |
| inside | brymer1896-locomotive-house | building (1896 map) | Henrico | 37.622585, -77.638419 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | aml-cm 34 | subsidence area | Henrico | 37.6220755, -77.6364569 |  | 3-2-12, mine dump | measured |
| inside | brymer1896-old-shaft-no-buildings | shaft (1896 map) | Henrico | 37.621349, -77.638767 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | aml-cm 35 | subsidence area | Henrico | 37.6209752, -77.6365772 |  | 3-2-12, mine dump, photo | measured |
| inside | aml-cm32 | gob or spoil pile | Henrico | 37.6207367, -77.6363301 |  | spoil pile, no obvious opening (state inventory, 2012-03-02) | measured |
| inside | brymer1896-old-stone-no-buildings | building (1896 map) | Henrico | 37.620529, -77.639954 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | aml-cm31 | gob or spoil pile | Henrico | 37.6185983, -77.6375035 |  | spoil pile, no obvious opening (state inventory, 2012-03-02) | measured |
| inside | edge-hill-shaft | shaft | Henrico | 37.618457, -77.636113 | B coal at 264 ft; Coke seam at 180 ft | Developed land; see the AML points along Gayton Road (Ch 1, Ch 2, Cm 29-32). | guessed |
| inside | barbershop-shaft | shaft | Henrico | 37.6184, -77.6385 | depth not recorded | Developed land; see the AML points along Gayton Road (Ch 1, Ch 2, Cm 29-32). | guessed |
| inside | brymer1896-hotel | building (1896 map) | Henrico | 37.617583, -77.63747 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | usgs-1943-mine-symbol | map record of a mine | Henrico | 37.61636, -77.63835 |  | Within 40 m of AML Cm 29, the shaft reclaimed under the NOVA swim center. | measured (map position, +/- 25 m) |
| inside | aml-cm29 | vertical opening (shaft or air shaft) | Henrico | 37.6162737, -77.6379119 |  | reclaimed during construction of NOVA swimming center, was located under building, water in pool kept draining out (stat | measured |
| inside | aml-cm30 | vertical opening (shaft or air shaft) | Henrico | 37.6145533, -77.6397568 |  | reclaimed Deep Shaft (state inventory, 2011-06-29) | measured |
| inside | brymer1896-air-shaft | shaft (1896 map) | Henrico | 37.6145, -77.638158 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | brymer1896-deep-shaft | shaft (1896 map) | Henrico | 37.614357, -77.638431 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | brymer1896-coke-ovens | coke ovens (1896 map) | Henrico | 37.609566, -77.639511 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | aml-cm36 | vertical opening (shaft or air shaft) | Henrico | 37.6090267, -77.6373451 |  | reclaimed Tuckahoe Creek Emergency, location approximate, no markers (state inventory, 2012-03-13) | measured |
| inside | brymer1896-coalbrook-slope-head | slope mine head (1896 map) | Henrico | 37.608915, -77.639392 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | aml-cm37 | equipment or facility (relict structure) | Henrico | 37.608905, -77.6374168 |  | relict structure, bricks and concrete, lots of clinker around (state inventory, 2012-03-13) | measured |
| inside | coalbrook-slope | slope mine with shafts (main slope, Mule Shaft, Engine Shaft, No. 3 Slope) | Henrico | 37.60876, -77.63851 | main slope length 1658, later 2400 ft (505, later 732 m); main level 1360 downslope ft (414.5 m); south main level 1400 ft (426.72 m); mule shaft meets slope at | Reclaimed by the state as an emergency project (AML Cm 40, comment dated 2012-03-13: "location approximate, no markers") | inferred |
| inside | aml-cm40 | vertical opening (shaft or air shaft) | Henrico | 37.6087583, -77.6385118 |  | reclaimed Coalbrook emergency, location approximate, no markers (state inventory, 2012-03-13) | measured |
| inside | lidar-l142 | mound (spoil heap) | Henrico | 37.6086147, -77.637489 | diameter 16.2 m; relief 1.04 m | visible in bare-earth lidar; ground not visited | measured |
| inside | aml-cm39 | mine opening | Henrico | 37.60856, -77.6379168 |  | possible slope entrance, small area of subsidence with open hole likely used as animal den, hole approx 2' across (state | measured |
| inside | aml-cm38 | mine opening | Henrico | 37.6084917, -77.6375885 | plan 15 x 10 ft (4.6 x 3.0 m); depth open 6 ft (1.83 m) | 15'x10', 6' deep, large amt of spoil (state inventory, 2012-03-13) | measured |
| inside | lidar-l144 | depression (pit or collapsed shaft) | Henrico | 37.6082757, -77.6375801 | diameter 13.3 m; relief -1.01 m | visible in bare-earth lidar; ground not visited | measured |
| inside | brymer1896-shaft-by-fan-house-coalbrook | shaft (1896 map) | Henrico | 37.608088, -77.63777 |  | See the AML points nearby. | inferred (+/- 120 m) |
| inside | aml-cm1 | other | Henrico | 37.6059883, -77.637207 |  | Rail line with ground level, waterfilled brick walls | measured |
| inside | tjrr-watering-trough | railroad structure: brick-lined trough on the grade | Henrico | 37.605988, -77.637207 |  | Brick walls at ground level, filled with water (AML Cm 1). | measured |
| inside | aml-0532s001 | subsidence area | Henrico | 37.6058588, -77.6381315 |  | subsidence features, 15' circular with water and 20' area, no spoil, dry | measured |
| inside | aml-cm5 | mine opening | Henrico | 37.6054916, -77.6386868 | diameter 15 ft (4.57 m); depth to water 4 ft (1.22 m) | 15' diameter, 4' to water, small amount of spoil, 50' from center of Cm 4 | measured |
| inside | aml-cm57 | other | Henrico | 37.6054768, -77.6357702 |  | old railroad grade, standing water, extends E-W a ways (state inventory, 2012-04-17) | measured |
| inside | aml-cm4 | mine opening | Henrico | 37.6053883, -77.638554 | diameter 20 ft (6.1 m); depth to water 3 ft (0.91 m) | 20' diameter, 3' to water, small amount of spoil | measured |
| inside | aml-cm15 | pit | Henrico | 37.6053797, -77.6367905 | diameter 15 ft (4.57 m) | 15' diameter, very small amount of spoil, likely test pit | measured |
| inside | lidar-l159 | mound (spoil heap) | Henrico | 37.6053001, -77.6343252 | diameter 6.2 m; relief 1.08 m | visible in bare-earth lidar; ground not visited | measured |
| inside | aml-cm7 | spoil pile | Henrico | 37.6052907, -77.6380351 | plan 10 x 15 ft (3.0 x 4.6 m); depth to water 4 ft (1.22 m) | 10'x15', 4' to water, small amount of spoil, hummocky ground to south | measured |
| inside | aml-cm6 | mine opening | Henrico | 37.6052885, -77.6383246 | diameter 20 ft (6.1 m); depth to water 3 ft (0.91 m) | 20' diameter, 3' to water, moderate spoil | measured |
| inside | lidar-l163 | mound (spoil heap) | Henrico | 37.6050534, -77.6344283 | diameter 8.4 m; relief 1.06 m | visible in bare-earth lidar; ground not visited | measured |
| inside | aml-0532s002 | subsidence area | Henrico | 37.6048801, -77.6384255 |  | 10' diameter, 3' deep, dry, small amount of spoil, two other subsidence features to N, no spoil | measured |
| inside | aml-cm9 | mine opening | Henrico | 37.6048557, -77.6386298 | diameter 30 ft (9.14 m); depth to water 6 ft (1.83 m) | 30' diameter, 6' to water, moderate amount of spoil | measured |
| inside | lidar-l165 | mound (spoil heap) | Henrico | 37.6047844, -77.6386751 | diameter 8.7 m; relief 1.03 m | visible in bare-earth lidar; ground not visited | measured |
| inside | lidar-l166 | depression (pit or collapsed shaft) | Henrico | 37.6045571, -77.6384233 | diameter 5.2 m; relief -1.51 m | visible in bare-earth lidar; ground not visited | measured |
| inside | lidar-l167 | depression (pit or collapsed shaft) | Henrico | 37.6045205, -77.6385355 | diameter 4.4 m; relief -1.21 m | visible in bare-earth lidar; ground not visited | measured |
| inside | aml-cm56 | pit | Henrico | 37.6044967, -77.6381035 | diameter 15 ft (4.57 m); depth open 4 ft (1.22 m) | 15' circular diameter, 4' deep, small amt of spoil, dry (state inventory, 2012-04-17) | measured |
| inside | lidar-l168 | depression (pit or collapsed shaft) | Henrico | 37.6044916, -77.6384226 | diameter 4.8 m; relief -1.41 m | visible in bare-earth lidar; ground not visited | measured |
| inside | aml-0532s003 | subsidence area | Henrico | 37.6044836, -77.6384948 |  | 3 circular openings, each 20' diameter and 2' to water, small amt. of spoil | measured |
| inside | aml-0530s004 | subsidence area | Henrico | 37.6041678, -77.638405 |  | 3 circular openings lined up N to S, no spoil except at southern most opening | measured |
| inside | lidar-l169 | mound (spoil heap) | Henrico | 37.6041322, -77.6388184 | diameter 7.7 m; relief 1.04 m | visible in bare-earth lidar; ground not visited | measured |
| inside | lidar-l170 | depression (pit or collapsed shaft) | Henrico | 37.6041013, -77.6384098 | diameter 5.2 m; relief -1.28 m | visible in bare-earth lidar; ground not visited | measured |
| inside | lidar-l172 | mound (spoil heap) | Henrico | 37.6040673, -77.6386507 | diameter 14.8 m; relief 1.01 m | visible in bare-earth lidar; ground not visited | measured |
| inside | aml-cm13 | spoil pile | Henrico | 37.604036, -77.6390894 | diameter 15 ft (4.57 m); depth to water 4 ft (1.22 m) | 15' diameter, 4' to water, small amount of spoil | measured |
| inside | aml-cm12 | mine opening | Henrico | 37.6040336, -77.6387571 | diameter 30 ft (9.14 m); depth to water 8 ft (2.44 m) | 30' diameter, 8' to water, large amount of spoil, subsidence features to SE, S | measured |
| inside | aml-cm14 | spoil pile | Henrico | 37.6038813, -77.6389304 | plan 10 x 20 ft (3.0 x 6.1 m); depth to water 1 ft (0.3 m) | 10'x20' oblong, 1' to water, small amount of spoil | measured |
| inside | aml-cm42 | mine opening | Henrico | 37.6037133, -77.6375568 | diameter 10 ft (3.05 m); depth to water 2 ft (0.61 m) | 10' circular diameter, depth unknown due to water, water 2' below ground level, large amt of spoil (state inventory, 201 | measured |
| inside | aml-cm45 | mine opening | Henrico | 37.6036983, -77.6379835 | plan 15 x 10 ft (4.6 x 3.0 m); depth to water 1 ft (0.3 m) | 15'x10', depth unknown due to water, water 1' below ground level, very small amt of spoil (state inventory, 2012-03-13) | measured |
| inside | lidar-l173 | mound (spoil heap) | Henrico | 37.6036535, -77.63771 | diameter 10.9 m; relief 1.76 m | visible in bare-earth lidar; ground not visited | measured |
| inside | aml-cm46 | pit | Henrico | 37.6036033, -77.6383218 | diameter 6 ft (1.83 m); depth open 4 ft (1.22 m) | 6' circular diameter, 4' deep, very small amt of spoil (state inventory, 2012-03-13) | measured |
| inside | aml-cm43 | mine opening | Henrico | 37.603595, -77.6378885 | plan 30 x 20 ft (9.1 x 6.1 m); depth to water 2 ft (0.61 m) | 30'x20', depth unknown due to water, water 2' below ground level, large amt of spoil (state inventory, 2012-03-13) | measured |
| inside | aml-cm55 | mine opening | Henrico | 37.603565, -77.6382885 | diameter 7 ft (2.13 m); depth open 4 ft (1.22 m) | 7' circular diameter, 4' deep, small amt of spoil, a little water (state inventory, 2012-04-17) | measured |
| inside | lidar-l176 | mound (spoil heap) | Henrico | 37.6034961, -77.6377257 | diameter 9.7 m; relief 1.66 m | visible in bare-earth lidar; ground not visited | measured |
| inside | aml-cm44 | mine opening | Henrico | 37.60348, -77.6382201 | diameter 10 ft (3.05 m); depth to water 5 ft (1.52 m) | 10' circular diameter, depth unknown due to water, water 5' below ground level, large amt of spoil (state inventory, 201 | measured |
| inside | aml-cm41 | mine opening | Henrico | 37.6032417, -77.6367385 | diameter 15 ft (4.57 m); depth to water 1 ft (0.3 m) | 15' circular diameter, depth unknown due to water, water 1'-3' below ground level, moderate amt of spoil (state inventor | measured |
| inside | aml-cm49 | mine opening | Henrico | 37.60303, -77.6380168 | diameter 10 ft (3.05 m); depth to water 2 ft (0.61 m) | 10' circular diameter, depth unknown due to water, water 2' below ground level, small amt of spoil (state inventory, 201 | measured |
| inside | aml-cm47 | gob or spoil pile | Henrico | 37.6028317, -77.6387368 |  | spoil for Cm 48, large pile (state inventory, 2012-03-13) | measured |
| inside | aml-cm51 | mine opening | Henrico | 37.6028067, -77.6370551 | diameter 15 ft (4.57 m); depth to water 3 ft (0.91 m) | 15' circular diameter, depth unknown due to water, water 3' below ground level, moderate amt of spoil (state inventory,  | measured |
| inside | aml-cm50 | mine opening | Henrico | 37.602795, -77.6378901 | diameter 10 ft (3.05 m); depth open 6 ft (1.83 m) | 10' circular diameter, 6' deep , small amt of spoil, tree stand above shaft (state inventory, 2012-03-13) | measured |
| inside | aml-cm48 | mine opening | Henrico | 37.6027933, -77.6384868 | diameter 10 ft (3.05 m); depth open 6 ft (1.83 m) | 10' circular diamete, 6' deep, small amt of water, large amt of spoil (state inventory, 2012-03-13) | measured |
| inside | aml-cm52 | mine opening | Henrico | 37.6027517, -77.6368151 | diameter 15 ft (4.57 m); depth to water 3 ft (0.91 m) | 15' circular diameter, depth unknown due to water, water 3' below ground level, moderate amt of spoil, tree stand above  | measured |
| inside | aml-cm53 | mine opening | Henrico | 37.6027167, -77.6367335 | diameter 10 ft (3.05 m); depth to water 2 ft (0.61 m) | 10' circular diameter, depth unknown due to water, water 2' below ground level, small amt of spoil (state inventory, 201 | measured |
| inside | aml-cm54 | pit | Henrico | 37.60257, -77.6367485 | diameter 5 ft (1.52 m); depth open 4 ft (1.22 m) | 5' circular diameter, 4' deep, small amt of water, very small amt of spoil (state inventory, 2012-03-13) | measured |
| inside | aml-cm26 | mine opening | Goochland | 37.6010719, -77.6389645 | diameter 25 ft (7.62 m); depth to water 3 ft (0.91 m) | 25' diameter, 3' to water, moderate amount of spoil, recent collapse on side | measured |
| inside | aml-cm25 | other | Goochland | 37.6009396, -77.6391762 |  | Old road bed into swamp | measured |
| inside | aml-hd-37.60041--77.63995 | vertical opening (shaft or air shaft) | Goochland | 37.6004089, -77.6399462 |  | no comment in the inventory | inferred |
| inside | aml-hd-37.60038--77.64079 | vertical opening (shaft or air shaft) | Goochland | 37.6003778, -77.640789 |  | no comment in the inventory | inferred |
| inside | aml-cm24 | gob or spoil pile | Goochland | 37.6002523, -77.6382031 |  | moderate spoil pile next to swamp | measured |
| inside | lidar-l194 | mound (spoil heap) | Goochland | 37.6001083, -77.6392918 | diameter 16.7 m; relief 1.89 m | visible in bare-earth lidar; ground not visited | measured |
| inside | aml-hd-37.60007--77.64067 | vertical opening (shaft or air shaft) | Goochland | 37.6000724, -77.6406711 |  | no comment in the inventory | inferred |
| inside | aml-cm23 | gob or spoil pile | Goochland | 37.6000266, -77.6378273 |  | large spoil pile next to swamp, lots of coal | measured |
| inside | aml-cm22 | gob or spoil pile | Goochland | 37.5998207, -77.6386425 |  | large spoil pile, no obvious openings, also under West Creek Pkwy? | measured |
| inside | aml-hd-37.59943--77.64073 | vertical opening (shaft or air shaft) | Goochland | 37.5994278, -77.6407297 |  | no comment in the inventory | inferred |
| inside | aml-hd-37.59922--77.63970 | vertical opening (shaft or air shaft) | Goochland | 37.5992155, -77.6397025 |  | no comment in the inventory | inferred |
| inside | aml-hd-37.59916--77.63701 | vertical opening (shaft or air shaft) | Goochland | 37.5991587, -77.6370121 |  | no comment in the inventory | inferred |
| inside | lidar-l207 | depression (pit or collapsed shaft) | Goochland | 37.5989699, -77.6365583 | diameter 12.5 m; relief -1.53 m | visible in bare-earth lidar; ground not visited | measured |
| inside | aml-cm20 | vertical opening (shaft or air shaft) | Goochland | 37.5989107, -77.6372743 | diameter 30 ft (9.14 m); depth open 20 ft (6.1 m) | 30' diameter, 20' deep, dry, active slumping of sides to expose bedrock, large amount of spoil | measured |
| inside | aml-cm19 | pit | Goochland | 37.5989103, -77.6368812 | depth open 5 ft (1.52 m) | trench, 50' long 20' wide 5' deep, dry, some spoil, 4' circular collapse near head of trench | measured |
| inside | aml-hd-37.59885--77.63582 | vertical opening (shaft or air shaft) | Goochland | 37.5988522, -77.6358222 |  | no comment in the inventory | inferred |
| inside | lidar-l210 | mound (spoil heap) | Goochland | 37.5987848, -77.6379429 | diameter 13.8 m; relief 1.47 m | visible in bare-earth lidar; ground not visited | measured |
| inside | aml-cm16 | pit | Goochland | 37.5987783, -77.636477 | diameter 10 ft (3.05 m) | 10' diameter, dry, no spoil, likely test pit | measured |
| inside | aml-cm18 | spoil pile | Goochland | 37.5987411, -77.6364899 | diameter 10 ft (3.05 m) | 10' diameter, dry, no spoil | measured |
| inside | aml-cm21 | gob or spoil pile | Goochland | 37.5987311, -77.6375042 |  | large spoil pile but no sign of mine opening - suspect it is under West Creek Pkwy | measured |
| inside | aml-cm17 | pit | Goochland | 37.5986583, -77.6367062 |  | trench (slope), small amount of spoil, dry | measured |
| inside | coalbrook-landing | canal landing | Henrico | line or none |  | Preserved in 1988 (Wilkes). | guessed |
| inside | tjrr-grade-lidar | railroad grade (low embankment) | Henrico | line or none | height above floodplain about 0.1-0.3 averaged over 940 m (mean cross-profile at 10 m stations), up to 1.8 at single stations near the northwest end; a shallow  | Low embankment with standing water beside it, in woods and wet ground between Lakewood Manor and the West Creek ramps; f | measured (as an earthwork); inferred (as the T&JR) |
| inside | tjrr-1890-line | railroad line (map trace) | Henrico | line or none |  | Line runs from Gayton south along Gayton Road, enters the box near Copperas Creek and runs southeast beside the present  | inferred (+/- 150 m) |
| inside | tuckahoe-navigation | creek navigation (dredged or sluiced channel) with landings | Henrico and Goochland | line or none | whole system length 10461 m; canal width 22 ft (6.71 m); canal depth 3 ft (0.91 m) | The creek bottom in the box is swamp and park land, with the Tuckahoe Creek Trail along the county line. | inferred |
| inside | county-line | land boundary | Henrico and Goochland | line or none |  | Unchanged; the Tuckahoe Creek Trail follows it. | measured |
| inside | deep-run-turnpike | coal road (turnpike) | Henrico | line or none | width 40 ft (12.19 m) | US 250, the north edge of the box. | inferred |
| inside | quioccasin-road-woodwards-bridge | coal road and creek crossing | Henrico | line or none |  | Unknown; a straight linear feature crosses the floodplain in the lidar near 37.638 N (tile t10), not yet matched. | guessed |
| inside | henrico-rr-grade-deep-run-park | railroad grade (cut) | Henrico | line or none |  | Inside Deep Run Park, beside marker HC-4 "Old Coal Pit Railroad Bed". | measured (earthwork); inferred (identity, from the county marker) |
| inside | henrico-rr-grade-raintree | railroad grade (bank) | Henrico | line or none |  | A straight bank in the woods and yards between Ridgefield Parkway and Patterson Avenue. | measured (earthwork); inferred (identity) |
| inside | gilmer-1862-shafts | map record (Gilmer 1862) | Henrico | line or none |  | Compare the Brymer 1896 shafts. | guessed |
| edge | aml-dg57 | SA | Henrico | 37.6471883, -77.5706668 |  | spoil piles, no obvious opening, possibly reclaimed during suburban construction (state inventory, 2011-12-15) | measured |
| edge | aml-dg17 | vertical opening (shaft or air shaft) | Henrico | 37.6455257, -77.5733548 |  | emergency collapse in roadway, reclaimed by VDOT (state inventory, 2011-06-29) | measured |
| edge | broad-branch-head | canal origin (creek mouth) | Goochland | 37.62294, -77.66573 |  | Creek mouth in the West Creek area, Goochland. | inferred |
| edge | lidar-l215 | mound (spoil heap) | Goochland | 37.598427, -77.6416456 | diameter 24.8 m; relief 1.76 m | visible in bare-earth lidar; ground not visited | measured |
| edge | lidar-l220 | depression (pit or collapsed shaft) | Goochland | 37.5981127, -77.6397185 | diameter 21.4 m; relief -1.18 m | visible in bare-earth lidar; ground not visited | measured |
| context | aml-dg22 | mine opening | Henrico | 37.6496533, -77.5710051 | diameter 20 ft (6.1 m); plan 10 x 20 ft (3.0 x 6.1 m); depth open 3 ft (0.91 m) | 10'x20' diameter, 3' deep, small amt of spoil (state inventory, 2011-11-30) | measured |
| context | aml-dg19 | mine opening | Henrico | 37.6495867, -77.5709568 | diameter 10 ft (3.05 m); depth open 5 ft (1.52 m) | 10' circular diameter, 5' deep, small amt of spoil (state inventory, 2011-11-30) | measured |
| context | aml-dg21 | mine opening | Henrico | 37.6495833, -77.5710735 | diameter 15 ft (4.57 m) | approx 15' circular diameter, depth unknown because full of trash and leaves, small amt of spoil (state inventory, 2011- | measured |
| context | aml-dg20 | mine opening | Henrico | 37.6495817, -77.5709735 | depth open 6 ft (1.83 m) | slope entry, 20' long x 8' wide, 6' deep, very small amt of spoil (state inventory, 2011-11-30) | measured |
| context | aml-dg18 | mine opening | Henrico | 37.6495333, -77.5708818 | plan 10 x 6 ft (3.0 x 1.8 m); depth open 4 ft (1.22 m) | 10'x6', 4' deep, small amt of water,  small amt of spoil (state inventory, 2011-11-30) | measured |
| context | aml-dg53 | pit | Henrico | 37.6495267, -77.5676885 | plan 5 x 6 ft (1.5 x 1.8 m); depth open 2 ft (0.61 m) | 5'x6', 2' deep, very small amt of spoil (state inventory, 2011-12-01) | measured |
| context | aml-dg26 | HWB | Henrico | 37.6494017, -77.5710885 |  | water body appprox. 70' long, 30' wide, depth unknown, signs of visitation, very close to houses (state inventory, 2011- | measured |
| context | aml-dg23 | mine opening | Henrico | 37.64938, -77.5711385 | diameter 8 ft (2.44 m); depth open 3 ft (0.91 m) | 8' circular diamete, 3' deep, small amt of spoil (state inventory, 2011-11-30) | measured |
| context | aml-dg52 | mine opening | Henrico | 37.6493283, -77.5681351 | depth open 5 ft (1.52 m) | 10' circular , 5' deep (state inventory, 2011-12-01) | measured |
| context | aml-dg24 | HWB | Henrico | 37.6492733, -77.5711285 | plan 40 x 20 ft (12.2 x 6.1 m) | snowman shaped water body, depth unknown, approx 40'x20' and 10'x10', small amt of spoil (state inventory, 2011-11-30) | measured |
| context | aml-dg51 | mine opening | Henrico | 37.64924, -77.5682985 | depth open 8 ft (2.44 m) | 12' circular , 8' deep (state inventory, 2011-12-01) | measured |
| context | aml-dg49 | mine opening | Henrico | 37.6487867, -77.5682101 | depth open 4 ft (1.22 m) | 8' circular , 4' deep (state inventory, 2011-12-01) | measured |
| context | aml-dg27 | vertical opening (shaft or air shaft) | Henrico | 37.6487717, -77.5708551 |  | reclaimed Deep Run Shaft (state inventory, 2011-11-30) | measured |
| context | aml-dg48 | mine opening | Henrico | 37.64875, -77.5682301 | depth open 6 ft (1.83 m) | 12' circular , 6' deep (state inventory, 2011-12-01) | measured |
| context | aml-dg46 | mine opening | Henrico | 37.6487, -77.5682335 | depth open 4 ft (1.22 m) | 20' circular , 4' deep (state inventory, 2011-12-01) | measured |
| context | aml-dg45 | mine opening | Henrico | 37.6486733, -77.5683285 | depth open 5 ft (1.52 m) | 8' circular , 5' deep (state inventory, 2011-12-01) | measured |
| context | aml-dg47 | mine opening | Henrico | 37.6486567, -77.5681985 | depth open 5 ft (1.52 m) | 10' circular , 5' deep (state inventory, 2011-12-01) | measured |
| context | aml-dg44 | mine opening | Henrico | 37.64857, -77.5684751 | depth open 10 ft (3.05 m) | 10' circular , 10' deep (state inventory, 2011-12-01) | measured |
| context | aml-dg42 | spoil pile | Henrico | 37.648405, -77.5682268 | diameter 15 ft (4.57 m); depth open 2 ft (0.61 m) | 15' circular diameter, 2' deep, no spoil (state inventory, 2011-12-01) | measured |
| context | aml-dg36 | spoil pile | Henrico | 37.6483883, -77.5686101 | diameter 5 ft (1.52 m); depth open 3 ft (0.91 m) | 2 small slumps, 5' circular diameter & 3' circular diameter, 3' deep (state inventory, 2011-12-01) | measured |
| context | aml-dg35 | spoil pile | Henrico | 37.6483583, -77.5685568 | plan 5 x 7 ft (1.5 x 2.1 m); depth open 3 ft (0.91 m) | 5'x7', 3' deep, no spoil (state inventory, 2011-12-01) | measured |
| context | aml-dg40 | mine opening | Henrico | 37.6483567, -77.5689568 | diameter 10 ft (3.05 m); depth open 8 ft (2.44 m) | 10' circular diameter, 8' deep, moderate amt of spoil (state inventory, 2011-12-01) | measured |
| context | aml-dg41 | mine opening | Henrico | 37.6483367, -77.5684685 | diameter 6 ft (1.83 m); depth open 6 ft (1.83 m) | 2 small mine openings, 5-6' deep, 6' circular diameter and 10' circular diameter, moderate amt of spoil (state inventory | measured |
| context | aml-dg39 | mine opening | Henrico | 37.6483217, -77.5689401 | diameter 8 ft (2.44 m); depth open 6 ft (1.83 m) | 8' circular diameter, 6' deep, moderate amt of spoil (state inventory, 2011-12-01) | measured |
| context | aml-dg37 | mine opening | Henrico | 37.64832, -77.5687685 | diameter 7 ft (2.13 m); depth open 5 ft (1.52 m) | 7' circular diameter, 5' deep, small amt of spoil (state inventory, 2011-12-01) | measured |
| context | aml-dg34 | mine opening | Henrico | 37.6482917, -77.5686101 | diameter 8 ft (2.44 m); depth open 6 ft (1.83 m) | 8' circular diameter, 6' deep, moderate amt of spoil (state inventory, 2011-12-01) | measured |
| context | aml-dg38 | mine opening | Henrico | 37.6482667, -77.5689451 | plan 10 x 8 ft (3.0 x 2.4 m); depth open 7 ft (2.13 m) | 10'x8', 7' deep, moderate amt of spoil (state inventory, 2011-12-01) | measured |
| context | aml-dg14 | mine opening | Henrico | 37.6482383, -77.5718185 | depth open 3 ft (0.91 m) | oblong shape, 20' long, 10' wide, 3' deep, small amt of spoil (state inventory, 2011-06-29) | measured |
| context | aml-dg31 | mine opening | Henrico | 37.6481683, -77.5687218 |  | slope entry, large amt of spoil (state inventory, 2011-12-01) | measured |
| context | aml-dg12 | mine opening | Henrico | 37.6481267, -77.5719235 | diameter 7 ft (2.13 m); plan 5 x 7 ft (1.5 x 2.1 m); depth open 3 ft (0.91 m) | 5'x7' diameter, 3' deep, small amt of spoil (state inventory, 2011-06-29) | measured |
| context | aml-dg32 | spoil pile | Henrico | 37.648085, -77.5686785 | diameter 3 ft (0.91 m) | probable slump, 2 small deep depressions, 3' circular diameter (state inventory, 2011-12-01) | measured |
| context | aml-dg13 | mine opening | Henrico | 37.64806, -77.5719085 | diameter 8 ft (2.44 m); depth open 5 ft (1.52 m) | 8' circular diameter, 3'-5' deep, small amt of spoil (state inventory, 2011-06-29) | measured |
| context | aml-dg33 | spoil pile | Henrico | 37.6480533, -77.5685168 | diameter 4 ft (1.22 m); depth open 3 ft (0.91 m) | 3 small slumps, approx 4' circular diameter, 3' deep, no spoil (state inventory, 2011-12-01) | measured |
| context | aml-dg29 | mine opening | Henrico | 37.6480017, -77.5687701 | diameter 40 ft (12.19 m); depth open 15 ft (4.57 m) | 40' circular diameter, 15' deep, large amt of spoil (state inventory, 2011-12-01) | measured |
| context | aml-dg11 | mine opening | Henrico | 37.6478833, -77.5721168 |  | probable opening, covered with concrete slab, void underneath (state inventory, 2011-06-29) | measured |
| context | aml-dg30 | spoil pile | Henrico | 37.6478667, -77.5686485 | diameter 30 ft (9.14 m); depth open 3 ft (0.91 m) | 30' circular diameter, 3' deep, no spoil (state inventory, 2011-12-01) | measured |
| context | aml-dg55 | mine opening | Henrico | 37.64773, -77.5689218 | diameter 25 ft (7.62 m); depth open 15 ft (4.57 m) | 25' circular diameter, 15' deep, large amt of spoil (state inventory, 2011-12-01) | measured |
| context | aml-dg28 | mine opening | Henrico | 37.6477233, -77.5686935 | diameter 25 ft (7.62 m); depth open 1 ft (0.3 m) | 25' circular diameter, depth to water approx 6' on s side, 0' on n side where water enters, water depth 1' deep (state i | measured |
| context | aml-dg54 | pit | Henrico | 37.64752, -77.5688868 |  | 20' across, 10' high in N side, ground level in S, borrow pit (state inventory, 2011-12-01) | measured |
| context | aml-dg59 | SA | Henrico | 37.6470933, -77.5678985 |  | spoil pile, no obvious opening, next to apartment complex (state inventory, 2011-12-20) | measured |
