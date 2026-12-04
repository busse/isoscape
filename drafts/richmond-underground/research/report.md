# Richmond Underground: research report

Research stage, December 3, 2026. Nothing here is drawn. Every number below is in
`features.json` with its source; `sources.md` gives the sources with their rights. Confidence
uses the words of *How it's made* ("Measured, inferred, guessed"). Research by Claude in this
repository at Chris's direction; no one was contacted.

## The answer first

Richmond's underground is real and drawable in two places, and a story everywhere else.

- **Real geometry and depth together exist for almost nothing.** No source opened gives a
  surveyed depth or invert for any tunnel, sewer or vault. What the record gives instead is
  depth *ranges* from excavations (the Fed's 40 to 50 ft hole, the 15 to 20 ft of fill over
  Shockoe Bottom's burial ground, the 25 to 30 ft well on the medical campus, Lumpkin's Jail
  at nearly 15 ft) and lines with no depth.
- **The strongest drawable pieces** are (1) the Shockoe Valley section: the buried creek's
  sewers under up to 20 ft of fill, with the jail site, the burial ground and the retention
  basin downstream, all on one valley; (2) the Church Hill Tunnel, a published line between
  known portals under a hill whose ground the lidar measures; (3) the Tidewater Connection
  Locks, with a 1971 measured plan and section (HAER) and a lift of 13.8 ft a lock.
- **The biggest single surprise:** the City publishes the centerline of its Hampton/McCloy
  storage tunnel (14 ft diameter, 7.2 million gallons) on its open ArcGIS org. Length yes,
  depth no.
- **The Fed:** the Bank's own 1975 and 1976 annual reports say a 26-story tower over a
  below-grade garage and three more levels below grade, in a four-acre hole 40 to 50 ft deep.
  "As much underground as above" is not what the Bank wrote; see `legends.md`.

## What exists

| Feature | Period | Where | Depth known? | Confidence (location / depth / size) | Drawable? |
|---|---|---|---|---|---|
| Hampton/McCloy storage tunnel | 2000s | riverside, Hampton St to Douglasdale Rd | no (14 ft dia.) | measured / unknown / measured | line, yes |
| Shockoe Retention Basin | 1980s | Chapel Island | about 19 ft average, calculated | guessed / inferred / measured | box, once traced |
| Shockoe Arch and Box sewers (buried Shockoe Creek) | 1917 or 1920s | valley floor, Hospital St to Dock St | no | guessed / unknown / guessed | line along the old creek |
| Bacon's Quarter Branch and Cannon's Branch | about 1900, 1917-20s | Bacon's Quarter valley | no | measured (open parts) / unknown | partly |
| Fill over Shockoe Bottom | mid-1800s, 1950s | Broad and 15th, Lumpkin's | 8-10 ft + 7-10 ft; 8-15 ft | guessed / measured at points | as a section |
| Burial Ground for Negroes / First Municipal African Cemetery | about 1750 or 1799 to 1816 | under and beside I-95 at Broad | under 15-20 ft of fill if intact | guessed / inferred | sensitive, point |
| Shockoe Hill African Burying Ground (district) | 1816-1879 | Hospital and 5th Sts | n/a | measured (City polygon) | sensitive, outline |
| City Powder Magazine site | to 1865 | 501 Hospital St | "at depth" | unknown | no |
| East Marshall Street Well | mid-1800s, found 1994 | Kontos Bldg, 1200 E. Marshall | 25-30 ft (+10 ft unexcavated) | guessed / measured | sensitive, point |
| Lumpkin's Jail site | 1830s-1865 | beside I-95 at 15th | nearly 15 ft | guessed / measured | sensitive, point |
| Church Hill Tunnel | 1873-1925 | 18th & Marshall to 31st & Grace (portals) | ground over it only | inferred / inferred / measured length | line and ground profile |
| Tidewater Connection Locks | 1854 | 10th-13th Sts north of Byrd | lift 13.8 ft each | measured (once georeferenced) | yes |
| Great Turning Basin | 1800-1920s | James Center, 8th-11th Sts | no | inferred | outline (already traced) |
| Great Ship Lock and Dock | 1854 | Great Shiplock Park | no | measured (OSM) | open, context |
| Federal Reserve Bank | 1975-78 | 701 E. Byrd St | hole 40-50 ft | guessed point / measured range | massing only |
| Capitol extension and GAB tunnel | 2004-07, 2021-23 | Capitol Square | soil columns 21 ft; tunnel about 600 ft | guessed / inferred | point and story |
| Kanawha Plaza deck | 1970s | over the Downtown Expressway | no | measured (OSM) | yes, as covered road |
| James River Steam Brewery Cellars | 1866 | Rocketts, Henrico | no (in a hillside) | measured point / measured size | vault sizes, no plan |
| Richmond coal basin | 1700s-1920s | Midlothian, Carbon Hill, Gayton, Deep Run | Grove Shaft about 621-625 ft; others 150-935 ft | grid of state points / reported | as a density map or a shaft diagram |
| Gillies Creek culverts | various | Fulton | no | measured (OSM) | yes, small |
| Haxall and Kanawha canal culverts | 1800s, 1999 | downtown | no | measured (OSM) | yes, small |
| CSO outfalls | 2013 data | river and creeks | n/a | measured (City) | points |
| Streetcar track under pavement | 1888-1949 | 1930 routes | n/a | unknown | no record of surviving rails |
| Connection Railroad tunnel, 1867 | 1867 | 3rd-4th Sts | n/a | guessed (lead only) | no |

## What the evidence can support as a drawing

**Real line and some depth (inferred):** the Church Hill Tunnel (OSM line; ground from 3DEP
rises about 25 m above the portal levels at the middle; rail grade unknown, so the tunnel's
own depth is an estimate) and the Tidewater Locks (HAER plan and section; lift per lock).
The Fed and the Capitol extension have depth ranges but no plan.

**A line with no depth:** Hampton/McCloy tunnel; Shockoe Arch and Box (and only as the old
creek's course: guessed); Kanawha Plaza deck; canal and creek culverts; Cannon's Branch; CSO
outfalls as the places the buried system surfaces.

**A point and a story:** the retention basin (until its outline is traced), the burial grounds,
the well, Lumpkin's Jail, the powder magazine, the brewery cellars, the coal shafts, the
Connection Railroad tunnel, streetcar rails.

**A buried surface:** the Shockoe Bottom fill is the one place where the record measures how
far the old ground lies below the new (8 to 20 ft). isoscape already knows how to put ground
back (`ground` in history files); the reverse, lowering ground to an 1800 surface over the
Bottom, would need a borings-based estimate (see `for-chris.md`, question 6).

## Possible forms (none chosen)

1. **A cutaway section across Shockoe Valley, Church Hill to Capitol Square.** One cut plane
   (the cutaway tools already exist) showing the Capitol extension under the south lawn, the
   valley's fill over the old surface, the arch and box at the bottom, and the Church Hill
   Tunnel entering the far hill. *Needs:* a decision on the cut line; the conduit's section and
   invert (not in FEMA FIS profiles 37P-40P, checked Dec. 4: they follow the street; FEMA's SWMM input may have it); the tunnel grade (C&O records).
   *Cannot honestly show:* sewer depths (none published), a burial ground's extent, any
   interior of the Fed or the Capitol tunnels.
2. **One isometric plate with the ground lifted off, downtown to Rocketts.** The surface drawn
   thin and translucent, with the lines that exist below it: tunnel, sewers, canals, culverts,
   expressway decks, the basin. *Needs:* depth assumptions stated for every line; the basin
   outline. *Cannot show:* true depths; most lines would float at a guessed level, which the
   page would have to say plainly.
3. **A set: a big map with numbered boxes** (the existing set tooling). The map is plan-only
   (no depth claims), and each box tells one place with its one sourced number: the Fed's hole,
   the well, the jail under 15 ft of fill, the tunnel's engine 75 ft in, the locks' 13.8 ft
   lifts, the cellars' 146 ft vault, the Grove Shaft's 621 ft. *Needs:* a decision on which
   sensitive places appear. *Cannot show:* geometry between the boxes.
4. **A dated series of the Shockoe Valley floor** (1800, 1886, 1925, 1960, today): creek open,
   creek culverted, valley filled, interstate built. Uses the history tools and the Sanborn
   tracing already in the repo. *Needs:* the fill estimate and the sewer dates resolved
   (1917 vs 1923-28). *Cannot show:* the burial ground's boundary, which was never recorded.

A separate possibility is a **coal-basin plate** west of the city (shaft depths drawn to scale
as a diagram, or a density map of the state's 842 inventory points). It is a different place
from the downtown pieces and probably its own piece.

## Gaps that matter most

- No invert or depth for any sewer or tunnel. The FEMA FIS 2025 profiles were checked on
  Dec. 4 and follow the street, not the conduits; FEMA's SWMM input or City DPU record drawings remain.
- The Shockoe Retention Basin's outline: trace it from a public-domain image or the Riverfront
  Plan figure (the City's 1999-2021 air photos are off limits in this project).
- Sewer construction date: three sources give three answers.
- No cloud browser this session, so map viewers (VCU Baist atlases, the Library of Virginia,
  The Valentine, VCRIS) were not opened.
