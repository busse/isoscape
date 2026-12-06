---
title: Production board
order: 97
summary: Where each map, print and story stands: its stage, what is on sale, and what is planned.
unlisted: true
---

# Production board

Every piece of work on isoscape, from a first look at a subject to a print for sale, moves through the same stages: rough draft, working draft, final draft and final production. A version number in a print's title block is given only at final production, and names an edition someone could own. Before that, work is counted in draft rounds (d1, d2) and release candidates (rc1, rc2). The rules are in [Changes](changes.md#how-versions-work-from-here) and [How it's made](how-its-made.md#stages-and-inspection).

This page is generated from the project's board (`catalog/pipeline.json`) by `tools/release/board.py page`. It was last updated on December 6, 2026. The page and the board were set up with Claude.

| Stage | Entries |
|---|---|
| research | 3 |
| working draft | 1 |
| final draft | 1 |
| final production | 47 |
| outline | 2 |
| published | 2 |
| in work | 8 |
| owner test | 1 |
| live | 5 |
| on hold | 55 |
| blocked | 1 |
| backlog | 3 |

## Waiting on a decision

- **Richmond's floods over time: how much went under, before and after the floodwall**: The series' drawings are published inside the story page (2026-11-26). The ten print sheets stay at final draft 1.0.0-rc3, passed by the independent recheck, not for sale: whether any are sold is the owner's decision, not yet made. Full-resolution sheets and the case study's images are on the Mac under ISO-TEST/isoscape-work/richmond-floods/.
- **Downtown Richmond through time: its own page in the explorer (year view, timeline, compare two years)**: Merged and published 2026-11-23 (main cb7b545) on the owner's word to ship and review on production. Owner is reviewing the live page; not yet checked on a real phone (touch drag, pinch, iOS Safari).
- **Big Swamp: Tuckahoe Creek between Broad Street and Patterson Avenue (story)**: First draft written (pages/big-swamp.md, unlisted). Next: owner reads it; fact check
- **Coal in the west end: Carbon Hill, Deep Run and the railroads, Tuckahoe Creek to Gaskins Road (story)**: First draft written (pages/henrico-coal.md, unlisted). Next: fact check against the sources; owner to read the draft
- **Shop: default to the unframed print, curated collections and sort order, story and set links, menu**: Reviewed 2026-11-22 (ISO-TEST/handoff/shop-review/REVIEW.md). Handed to the Opus 5.5 explorer session, which shows a change sheet first; nothing applied to the live store until the owner says yes.
- **Explorer on a phone: no sideways scroll; compare sliders by thumb**: approved for production by the owner on 2026-11-21; merged and published. Tested in Chrome's phone emulation only: the owner's check on an iPhone is still worth doing (no sideways scroll; slider drag, tap and swipe; lightbox buttons).
- **Richmond Underground: what lies under the city (research brief)**: Choose a form (or none) from drafts/richmond-underground/research/report.md and answer research/for-chris.md, including the sensitive items (burial grounds, the well, Lumpkin’s Jail, the tunnel).
- **Figure index at the top of articles**: Try the figure strip under the deck on a few pages in the local preview (floods, Jackson Ward, a cutaway page) on desktop and phone. It appears on every page with three figures or more; say whether that default is right, then merge.

## Research

| Plate | Title | Kind | Version | On sale |
|---|---|---|---|---|
| — | Our own transcription of Richmond's 48 HOLC area-description forms, from the public-domain scans | research | — | no |
| — | Trace the 1952 streets of Navy Hill and Gilpin Court for the Jackson Ward views | research | — | no |
| — | Richmond Underground: what lies under the city (research brief) | research | — | no |

## Working draft

| Plate | Title | Kind | Version | On sale |
|---|---|---|---|---|
| — | Coal in the West End, 1896 (set: the 1896 map and today's, with numbered places) | set map | 1.0.0-d1 | no |

## Final draft

| Plate | Title | Kind | Version | On sale |
|---|---|---|---|---|
| — | Richmond's floods over time: how much went under, before and after the floodwall | batch | 1.0.0-rc3 | no |

## Final production

| Plate | Title | Kind | Version | On sale |
|---|---|---|---|---|
| BPPH·01 | The Byrd Park Pump House: Cutaway | cutaway | 1.0.0 | yes, version 1 |
| BSS·00 | Broad Street Station, 1943: The Railroads and Fourteen Places | set menu | 3.1.0 | yes, version 3 |
| BSS·01 | AY Tower, Broad Street Station 1943 | set box | 3.0.0 | yes, version 3 |
| BSS·02 | The State Fair grounds, Broad Street Station 1943 | set box | 3.0.0 | yes, version 3 |
| BSS·03 | Hermitage Road, Broad Street Station 1943 | set box | 2.0.0 | no |
| BSS·04 | Seaboard Junction, Broad Street Station 1943 | set box | 3.0.0 | yes, version 3 |
| BSS·05 | The loop and the sheds, Broad Street Station 1943 | set box | 3.0.0 | yes, version 3 |
| BSS·06 | C.F. Sauer Company, Broad Street Station 1943 | set box | 3.0.0 | yes, version 3 |
| BSS·07 | Main Street Station, Broad Street Station 1943 | set box | 3.1.0 | yes, version 3 |
| BSS·08 | The Triple Crossing, Broad Street Station 1943 | set box | 3.1.0 | yes, version 3 |
| BSS·09 | The C&O viaduct, Broad Street Station 1943 | set box | 3.0.0 | yes, version 3 |
| BSS·10 | Hull Street Station, Broad Street Station 1943 | set box | 3.0.0 | yes, version 3 |
| BSS·11 | The Belt Line bridge, Broad Street Station 1943 | set box | 3.0.0 | yes, version 3 |
| BSS·12 | Hotel William Byrd, Broad Street Station 1943 | set box | 3.0.0 | yes, version 3 |
| BSS·13 | Broad Street Station, Broad Street Station 1943 | set box | 3.0.0 | yes, version 3 |
| BSS·14 | Pope's front, Broad Street Station 1943 | set box | 3.0.0 | yes, version 3 |
| BSS·15 | Broad Street Station, 1943: The Cutaway | cutaway | 1.0.0 | yes, version 1 |
| BSS·16 | Scott's Addition, Broad Street Station 1943 | set box | 1.0.0 | yes, version 1 |
| BSS·M | Broad Street Station, 1943: The Railroad Map | set map | 3.1.0 | yes, version 3 |
| BYRD·01 | The Byrd Theatre: Cutaway | cutaway | 1.0.0 | yes, version 1 |
| GWY·01 | Gwynn's Island | print | 4.0.0 | yes, version 4 |
| MSS·01 | Main Street Station, about 1952: Cutaway | cutaway | 1.0.0 | yes, version 1 |
| RVA·01 | Richmond, 1925 | print | 5.0.0 | yes, version 5 |
| RVA·03 | Richmond, 1886 | print | 3.0.0 | yes, version 3 |
| RVA·04 | Richmond, 1950 | print | 5.0.0 | yes, version 5 |
| RVA·05 | Richmond, 2026 | print | 4.0.0 | yes, version 4 |
| RVA·06 | Richmond, 1737–2026 | print | 3.0.0 | yes, version 3 |
| RVA·07 | Richmond, Then & Now | print | 3.0.0 | yes, version 3 |
| RVA·08 | Richmond and the James | print | 4.0.0 | yes, version 4 |
| RVA·09 | The James, I-195 to Rocketts Landing | print | 4.0.0 | yes, version 4 |
| STC·00 | Richmond's Streetcars, 1925: The Lines and Fourteen Stops | set menu | 4.0.0 | yes, version 4 |
| STC·01 | Westhampton Park, Richmond Streetcars 1925 | set box | 3.0.0 | yes, version 3 |
| STC·02 | State Fair Grounds, Richmond Streetcars 1925 | set box | 4.0.0 | yes, version 4 |
| STC·03 | Ginter Park, Richmond Streetcars 1925 | set box | 3.0.0 | yes, version 3 |
| STC·04 | Barton Heights, Richmond Streetcars 1925 | set box | 3.0.0 | yes, version 3 |
| STC·05 | Highland Park, Richmond Streetcars 1925 | set box | 3.0.0 | yes, version 3 |
| STC·06 | Nine Mile Road, Richmond Streetcars 1925 | set box | 3.0.0 | yes, version 3 |
| STC·07 | Church Hill and Jefferson Park, Richmond Streetcars 1925 | set box | 3.0.0 | yes, version 3 |
| STC·08 | Seventh and Broad, Richmond Streetcars 1925 | set box | 3.0.0 | yes, version 3 |
| STC·09 | Manchester, Richmond Streetcars 1925 | set box | 3.0.0 | yes, version 3 |
| STC·10 | Woodland Heights, Richmond Streetcars 1925 | set box | 3.0.0 | yes, version 3 |
| STC·11 | Forest Hill Park, Richmond Streetcars 1925 | set box | 3.0.0 | yes, version 3 |
| STC·12 | Byrd Park, Richmond Streetcars 1925 | set box | 3.0.0 | yes, version 3 |
| STC·13 | The Fan, Richmond Streetcars 1925 | set box | 3.0.0 | yes, version 3 |
| STC·14 | Broad and Laurel, Richmond Streetcars 1925 | set box | 3.0.0 | yes, version 3 |
| STC·M | Richmond's Streetcars, 1925: The System Map | set map | 4.0.0 | yes, version 4 |
| — | Why does it always seem like there's a Dollar General on the edge of town? (editorial poster, 24x36) | print | 1.0.0 | no |

## Outline

| Plate | Title | Kind | Version | On sale |
|---|---|---|---|---|
| — | Big Swamp: Tuckahoe Creek between Broad Street and Patterson Avenue (story) | story | — | no |
| — | Coal in the west end: Carbon Hill, Deep Run and the railroads, Tuckahoe Creek to Gaskins Road (story) | story | — | no |

## Published

| Plate | Title | Kind | Version | On sale |
|---|---|---|---|---|
| — | Richmond's floods, drawn on the ground they covered: the editorial for the floods series | story | — | no |
| — | Data visualization: why is there a Dollar General on the edge of town? (Virginia) | story | — | no |

## In work

| Plate | Title | Kind | Version | On sale |
|---|---|---|---|---|
| — | Stricter draw order for the whole catalog: interlocking buildings, late-painted bands, wall joints | site | — | no |
| — | Explorer: information architecture pass (grouped page menu, builds out of the left column) | site | — | no |
| — | Rebuild the whole Downtown Richmond through time series once, so every pair of years compares like with like | site | — | no |
| — | Shop: default to the unframed print, curated collections and sort order, story and set links, menu | site | — | no |
| — | Shop: product template, hero layouts for the four cutaways and four collections, Richmond descriptions, place-first titles | site | — | no |
| — | Shop: from holiday shop to a continuing shop with a holiday promotion; Coming soon, The 2026 Annual; room for photography | site | — | no |
| — | Sweep the site, README and stories for wording that treats Claude as a person | site | — | no |
| — | Separate isoscape the open-source tool from Chris Busse's work made with it, and move heavy media to Cloudflare R2 | site | — | no |

## Owner test

| Plate | Title | Kind | Version | On sale |
|---|---|---|---|---|
| — | Downtown Richmond through time: its own page in the explorer (year view, timeline, compare two years) | site | — | no |

## Live

| Plate | Title | Kind | Version | On sale |
|---|---|---|---|---|
| — | Explorer on a phone: no sideways scroll; compare sliders by thumb | site | — | no |
| — | Figure index at the top of articles | site | — | no |
| — | Story PDFs: phone and large-screen editions of each story page | site | — | no |
| — | Tutorial: exploring a place with a chat, with Rapa Nui (Easter Island) as the example | site | — | no |
| — | Tutorial: draw a neighborhood's history from old maps and open data with an AI chat, using Jackson Ward in Richmond | site | — | no |

## On hold

| Plate | Title | Kind | Version | On sale |
|---|---|---|---|---|
| LMA·…, LMW·… | 55 landmark prints | print | various | no |

## Blocked

| Plate | Title | Kind | Version | On sale |
|---|---|---|---|---|
| RVA·02 | Richmond, 1865 | print | 2.0.0 | no |

## Backlog

| Plate | Title | Kind | Version | On sale |
|---|---|---|---|---|
| — | Title-block labels at the smallest sizes | batch | — | no |
| — | Richmond before 1886: a traced building layer | research | — | no |
| — | Rano Raraku quarry from the 2025 drone model (Phase 2 of the Rapa Nui tutorial) | research | — | no |

## Planned editions

Changes to published work are made in planned editions, each for a stated reason: a factual correction, a fault visible on the wall, or an improvement.

- **Title-block labels at the smallest sizes**, improvement: set the title block's labels at no less than 6 pt at the smallest size sold, on every print.

## Known faults, accepted

Small faults seen only up close are listed here, so they are known and not reported again at each inspection. Any that matter are fixed in a planned edition.

- **The Byrd Park Pump House: Cutaway** (BPPH·01): main view: callout 8's dot falls just west of the visible suction, on the west wheel; main view: callout 3's dot sits on a girder member just in front of the penstock; main view: callout 11's dot lies on the floor edge under the main, which shows only as a thin strip; main view: the west tailrace mouth shows its tunnel dry, with a stray inner line, where the others show water; map panel: the label The New Pump-House crosses the canal line; map panel: the label canal below the locks crosses the canal line and the cemetery's edge; pump section: badge 11 stands on the main's band, its dot on an arrowhead; pump section: badge 8 covers where the blue line leaves the forebay; main view: the west wing's end-wall lancets show as slivers (handoff known fault); main view: the penstocks are square in section (handoff known fault); pump section: the pumped line crosses the forebay wall schematically; callout 8 gives the real intake (handoff known fault).
- **C.F. Sauer Company, Broad Street Station 1943** (BSS·06): a present-day street is drawn meeting a 1940 building beside the freight track.
- **The Byrd Theatre: Cutaway** (BYRD·01): the West Cary Street label covers the foot of the front east corner and sits close to the drawing bottom edge; the key splits "5 ft 9 in" across two lines; numbers 4 and 8 almost touch on the route line in the long section; the COAL ROOM label nearly touches number 17 in the cross section; number 13 (Walls) sits on the dome rim in the main drawing; at 24 x 18 the collection, set and piece line wraps to two lines set tight under its label; callout 18 wording "remembers the building shudder slightly" is awkward.
- **Main Street Station, about 1952: Cutaway** (MSS·01): track floor drawn 0.7 m high (6.5 m above the ground floor; the 1900 section and HABS VA-848-10 give 19 ft, 5.8 m): about 0.4 mm on the 32 in print, not visible at arm's length; correct in a later edition if the model is reworked; callout 10 dot on a shed diagonal in front of the C&O engine; callout 11 dot on a truss member over the Seaboard diesel; badge 7 stands over the red route at the arcade; main view: the route is hidden on the stair and doubles back in the waiting room, two red lines leaving the traveler; flat section: callout 6 dot on the lunch counter, barely seen behind the glass screen.
- **Richmond's Streetcars, 1925: The Lines and Fourteen Stops** (STC·00): a stray rock mark in the river; card 5 says "over the Fifth Street viaduct", a viaduct outside box 5's frame.
- **Westhampton Park, Richmond Streetcars 1925** (STC·01): the line runs beside Three Chopt Road on its own strip (approximate, by design).
- **Highland Park, Richmond Streetcars 1925** (STC·05): the note says "over the Fifth Street viaduct", a viaduct outside the frame.
- **Church Hill and Jefferson Park, Richmond Streetcars 1925** (STC·07): a spur runs through a low building.
- **Manchester, Richmond Streetcars 1925** (STC·09): the Forest Hill line takes a tight hairpin; the line bends sharply at the Mayo Bridge landing.
- **Richmond's Streetcars, 1925: The System Map** (STC·M): the Fulton line touches the corner of the Armitage building; a stray rock mark in the river.
- **Richmond's floods over time: how much went under, before and after the floodwall**: 12 painted-over slivers on the Shockoe plates, under about 1.5 mm at print size (the same 12 as rc1); floodwall joints lap 1.5 to 2.5 m at sharp bends; traced footprints under less than half of today's buildings are drawn (sanborn-1924-2219 the largest); buildings the water tops are left out of the plate but drawn on its dry twin; a short shore hook where the not-known ground meets a creek mouth; short ink hooks at two small islands in the falls; the Gaston band's dashed edge up to one grid cell beyond the wall's foot.
- **Why does it always seem like there's a Dollar General on the edge of town? (editorial poster, 24x36)**: Mineral: the town arrow is drawn over a nearby dollar store's square and a grocery diamond; Lake of the Woods: a grocery diamond is hidden under the store square; Honaker: the town arrow touches a nearby dollar store's square.
