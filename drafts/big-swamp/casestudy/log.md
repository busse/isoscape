# Big Swamp: case-study log

The page about the first area of the Henrico coal research: the land inside West Broad Street
(US 250), Lauderdale Drive, Patterson Avenue (Route 6) and Route 288. Research shared with
`drafts/henrico-coal/` (its gazetteer, sources and tools); this log covers what was made for
this page.

## 2026-12-06, step 01: first draft (15:08-16:00)

- 15:08 Chris: "Alongside this work, I want to have a page that is specifically about the
  road-bounded area I gave you at the outset. Call it 'Big Swamp'." Questions put to him, with
  his answers: scope "The whole place's story" (the swamp and creek, county line, patents,
  roads, farms, the coal in its south third, Route 288, West Creek and the subdivisions);
  pictures "A new isoscape view of the box", "The old maps cut to the box", "Lidar of the box".
- Research added (web, public pages only): Big Swamp still named on Henrico's 2024 Tuckahoe
  Creek Park study maps; Tuckahoe Creek Park (1996, 2020, the 2023 O'Bannon boardwalk, the 2025
  plan); Route 288's openings (1997, December 22, 2003, 2004); Lauderdale Drive "extended" in
  the 1986 and 1988 rezonings; Nuckols Farm (Locust Grove), 1849-1972, county 2005, house c. 1750
  per the assessor and the Historical Society (the county's own page gives no house date);
  Lakewood Manor (begun 1975, first buildings 1977-78, 128 acres); West Creek (about 3,500 acres,
  first developed in the 1980s for a Motorola plant that never came).
- Henrico parcels inside the four roads, queried on the Mac (the county layer answers only
  there): 8,392 records, about 3,670 parcels once duplicates are dropped, 3,538 with a year;
  counts by decade and by subdivision. The layer returns parcels more than once, and the
  earlier frame-wide YEAR_BUILT fetch (no ordering) had repeated and skipped pages: refetched
  with `orderByFields=OBJECTID`, 34,194 unique parcels, now `data/henrico-coal/yearbuilt.json`
  and `data/big-swamp/yearbuilt.json`. The coal set's d1 renders used the first file; d2 will
  use the new one.
- `regions/big-swamp.json`: 4.7 x 7.7 km frame around the box, data copied from
  `data/henrico-coal/`, history `history/henrico-coal.json`. 1896 round 1 drew no building: the
  Nuckols house shares its parcel with six outbuildings, so the parcel year dated none of them.
  The house (w710602976) is now a curated date in the history, 1750, with its sources and the
  note that the year is unconfirmed. Builds archived: 1896 and 2026 with `--with lost`.
- `research/tools/big_swamp_marks.py` outlines the box and names roads, creeks and places on the
  renders with `isoscape locate`. Round 1 put Lauderdale Drive and Copperas Creek outside the
  line (the box's Lauderdale edge bends west past Lakewood Manor, so the Carbon Hill shafts are
  outside it); labels moved in round 2.
- `research/tools/big_swamp_maps.py` (from `strip.py`) cuts USGS 1890, Brymer 1896, USGS
  1936/43, USGS 1963/64 and the lidar to the box. Round 1's lidar panel was the flat hillshade,
  unreadable at 8 m per pixel (`04a-`); round 2 uses the local relief.
- Page: `tools/stories/big-swamp/story.md` and `page.py` (helpers shared with the coal page) ->
  `pages/big-swamp.md`, unlisted, about 2,200 words, 78 places, 30 sources. Board:
  `story-big-swamp` at outline.
