# The lidar pass

**Data.** USGS 3DEP dynamic elevation service, 1 m bare earth, exported 2026-12-06 in six
2,550 x 2,750 m tiles (UTM 18N, EPSG:26918) covering the box plus about 300 m. The 3DEP lidar
index gives two collections here: VA_SouthamptonHenricoWMBG_2019 (Dec. 2019 to Jan. 2020) and
Virginia_SANDY_QL2 (March-April 2014). Public domain. Code: `../tools/fetch_dem.sh`,
`../tools/hillshade.py`, `../tools/viz.py`, `../tools/detect.py`, `../tools/classify_cands.py`.

**In git:** `hillshade-box-4m.jpg` (multidirectional hillshade at 4 m, 1275 x 2063),
`marked-mine-ground-1m.png` (the mine ground south of Copperas Creek, local relief over
hillshade at 1 m, AML points, lidar candidates and both railroad lines), `candidates.json`.

**On the Mac** (`ISO-TEST/isoscape-work/henrico-coal/lidar/`): `dem-3dep-1m-utm18n.tif`
(63 MB, SHA-256 387f8f96…c12, checked after transfer), `hillshade-md-1m.png`,
`lrm-over-hillshade-1m.png` (the review image), and the 14 review tiles in
`casestudy/2026-12-06-02-lidar-pass/`.

## Method

1. Local relief model: the DEM minus a Gaussian-smoothed copy (sigma 8 m for detection, 10 m for
   the review image). Pits read negative, spoil heaps positive.
2. Candidates: connected blobs with relief beyond ±0.6 m, 6 to 1,500 m², elongation under 3.5
   and fill over 0.35 (to drop ditches and curbs), inside the box plus 250 m, away from
   hydro-flattened water. 3,102 blobs.
3. Tiers: "strong" means relief beyond ±1 m and at least 12 m² (pits) or 25 m² (mounds): 470.
   Of those, 231 lie more than 20 m from an OSM building and 14 m from a mapped road
   ("undeveloped"); 167 of these are inside the box.
4. Every 1.5 km tile of the box was looked at in the review image (14 tiles, 1 px = 1.8 m) with the
   candidates and AML points drawn on it; the mine ground was then looked at at 1 px = 1 m.
5. Each AML point was matched to the nearest candidate within 15 m (26 matched). Strong
   candidates in the mine ground with no AML point within 15 m went into the gazetteer, marked
   "probably the same feature as AML x" when one lies within 40 m (GPS offsets of 10-40 m are
   common in the inventory) and "seen in lidar, not yet in any record" otherwise.

## What the tiles show

| Tile | Ground | Coal earthworks |
|---|---|---|
| t00-t02, t11, t12 | Short Pump, Gayton Road and Wellesley subdivisions, West Broad Village, Little Tuckahoe Creek | None recognized. Candidates are yard, pond and construction relief. |
| t10, t20 (Goochland, 288 to the creek) | wooded ravines, the 288 interchanges, West Creek | None recognized. Straight linear features cross the slopes and the floodplain near 37.638 N and on the t20 slopes: pipelines, old roads or Quioccasin Road's crossing; unmatched. |
| t21, t31 | Wilde Lake, the Colonies, Tuckahoe Village West, the creek bottom | The Carbon Hill shafts lie just east of the box edge (AML Ch 1, Ch 2, Cm 29-32). Nothing inside the edge. |
| t30, t40 | West Creek business park, the 288/Route 6 interchange | Modern earthworks only. |
| t41, t42 | Lakewood Manor, the creek bottom, the West Creek entrance | The whole coal record of the box: the Coalbrook bank (Cm 36-40), the pit field south of Copperas Creek (pits ringed by spoil, Cm 4-15, 41-56), the Lucy White pits along Patterson Avenue (Cm 16-26), and the railroad grade. |

## The railroad grade

A straight bank with a ditch beside it runs 940 m from 37.60665, −77.63854 to 37.60255,
−77.62922, bearing about 120°. Averaged over cross-profiles every 10 m it stands only 0.1-0.3 m
above the ground beside it, more near its northwest end; the local relief model shows it
plainly. AML Cm 57 calls it an "old railroad grade, standing water"; Cm 1, the brick-walled trough,
sits on it. The 1890 USGS sheet draws the Tuckahoe and James River Railroad on the same bearing
about 300 m to the northeast, within that sheet's error.

## Not done

No tracing of the creek bottom for dredged reaches or landings at 1 m; no automated line
detection; no check of candidates in developed ground (161 inside the box), where filled shafts
can still settle.

## East extension (December 6, after 11:01)

Six more 3DEP tiles (2,125 x 2,750 m each) carry the DEM east to x = 273,550 (Gaskins Road);
the wide DEM is on the Mac as `dem-3dep-1m-utm18n-wide.tif` (114 MB, SHA-256 e282b648…ddd,
checked after transfer). `overview-wide-4m.png` shows the whole widened area with every
gazetteer entry.

No automated candidate pass was run east of the first box. Eight 2 km tiles were viewed
(`casestudy/2026-12-06-05-widened/`), then three close crops: Deep Run Park around marker HC-4,
Raintree and its pond, and Kingsley. Two railroad earthworks were traced as vertices read off the
local relief model (cut at HC-4, bank at Raintree); Kingsley and Cedarfield show only subdivision
grading. The Cedarfield shafts sit in developed ground, as the inventory says ("reclaimed by
others").
