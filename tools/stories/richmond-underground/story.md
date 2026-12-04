---
title: "Richmond Underground: what lies under the city (research review)"
deck: Everything the research found, from public records, that was buried, covered, culverted, tunneled or built below grade in and around Richmond, with every number tied to its source. A review page for Chris; not for publication.
order: 100
unlisted: true
shop: false
images: link
---

<!-- Research review page, December 4, 2026. Drafted with Claude (Opus 5.5) for Chris Busse.
page.py fills {{inventory}}, {{features}} and {{sources}} from
drafts/richmond-underground/research/features.json and tools/sources.json. The answer-first
paragraph repeats four numbers from the inventory (Fed 40-50 ft, fill 15-20 ft, well 25 ft, Lumpkin's ~15 ft). Total coverage at Chris's direction (December 3, 15:47): sensitive items are shown and
flagged; redaction comes before any publication. -->

# Richmond Underground: what lies under the city (research review)

> **About this page.** This is a research review, not a published piece, and it is unlisted. It
> gathers everything found in public records about what lies under Richmond: buried creeks and
> sewers, storage tunnels, a collapsed railroad tunnel, filled canal basins, deep basements,
> burial grounds, and the coal mines west of the city. Chris Busse asked for total coverage so he
> can decide what to draw and what to leave out. The research and these research figures were done
> with Claude, in code, from the sources listed at the end. They are plan maps, not isoscape
> drawings. Items marked **sensitive** need Chris's judgment before anything is published.

## The answer first

No public record opened gives a surveyed depth for any of Richmond's tunnels or sewers. Depths come
from excavations instead: the Federal Reserve Bank's hole, 40 to 50 feet deep; 15 to 20 feet of fill
over the old floor of Shockoe Bottom; the East Marshall Street Well, found 25 feet down; Lumpkin's
Jail, nearly 15 feet down. Lines come from the City, OpenStreetMap and the 1886 Sanborn sheets.
Three places carry both a line and some depth: the Shockoe Valley, the Church Hill Tunnel, and the
Tidewater Connection Locks.

::: figure wide
![A plan of downtown Richmond from the Capitol to Church Hill, north at the top, with numbered research features: the Shockoe Hill burying ground district outlined in purple at the top, the buried course of Shockoe Creek as a dotted blue line down the valley, the Church Hill Tunnel as a dashed orange line at the right, the Great Turning Basin and the expressway deck at the left, and outfalls as blue circles along the river](richmond-underground-downtown.webp)

Downtown, Shockoe Valley and Church Hill. Numbers are the inventory numbers below. Solid lines are measured,
dashed lines inferred, dotted lines guessed. The small dotted black lines are every way OpenStreetMap
tags as underground (mostly passages and covered walks); the red lines near the river are the City's
own tunnel layer.
:::

::: figure wide
![A wider plan along the James from Byrd Park to Rocketts, showing the Hampton/McCloy storage tunnel west of downtown, the covered Byrd Park Reservoir, and the downtown features](richmond-underground-river.webp)

The river from Byrd Park to Rocketts.
:::

## Inventory

{{inventory}}

## The features

{{features}}

## West of the city: the coal basin

::: figure wide
![A plan of the Richmond coal basin west of the city, with hundreds of colored dots in clusters along the creeks north and south of the James: red for vertical openings, orange for mine openings, brown for subsidence pits, green for pits](richmond-underground-coal-basin.webp)

The state's abandoned-mine inventory in the basin, raw. **Sensitive**: many points are open shafts on private land.
:::

## Seeing below the surface (round 2: rendering options)

The plan maps above show where things are, not how deep. Below are three first tries at
showing depth, each a different way of drawing. They share one visual system, the
**certainty grammar**, so that a reader can tell at a glance how well each thing is known. The
ink of an outline says how sure its place is; its fill says how sure its depth is. A thing with no
published depth is never drawn as a line at an invented depth. It hangs from the ground as a
fading curtain instead. Colour stays with the kind of thing (water, rail, burial and so on),
never with certainty.

::: figure wide
![A key of twelve small boxes in a grid: across the top, depth measured (solid grey fill), depth inferred (hatched), depth guessed (empty with a question mark) and depth unknown (a grey wash fading downward); down the side, place measured (solid outline), place inferred (dashed outline) and place guessed (dotted outline)](richmond-underground-certainty-key.webp)

The certainty grammar. The words are those of *How it's made*: measured, inferred, guessed, plus
unknown for depth. If these views move into isoscape's cutaway engine, its part confidences map
across: measured to "drawn", inferred to "written", guessed and unknown to "approximate", with the
curtain as a new treatment.
:::

### Option A: a long section

::: figure wide
![A long section of the ground from Capitol Square at the left down into Shockoe Valley and up to Church Hill at the right, the earth in tan. Numbered markers: a hatched block under Capitol Square for the Capitol extension, a short hatched bar for the East Marshall Street Well, a blue fading curtain in the valley for the Shockoe sewers, stacked bands of fill on the valley floor with a hatched purple band for the old ground, a bar for Lumpkin's Jail, and a hatched box in the slope of Church Hill for the tunnel](richmond-underground-section-a.webp)

Section A-A', roughly along Broad Street, at eight times vertical scale. The plainest way to show
depth, and the most honest: every thing sits at the depth its source gives, and the grammar says
how sure each one is. It shows one line through the city at a time.
:::

### Option B: an isometric block with the ground made thin

::: figure wide
![An isometric block of Shockoe Valley seen from the south-southwest, its ground drawn as a light see-through mesh over tan cut faces. Under the mesh: the Church Hill Tunnel as a hatched orange ribbon hanging below Church Hill, the Shockoe sewers as a blue curtain down the valley, the Great Turning Basin as a dashed green outline, the expressway under Kanawha Plaza as an orange curtain, the Federal Reserve as a grey box with a band at its foot, and short bars for the well and Lumpkin's Jail](richmond-underground-iso-block.webp)

The same ground in isoscape's own kind of view, drawn by a new, simple renderer: earth faces
first, then the buried things as ribbons hanging under their lines, then the ground as a thin wash
and mesh, so what lies under shows through. It shows everything at once, but depth reads weakly
from above. The next step would cut the block along A-A' so the section stands on its face
(Option E).
:::

### Option C: a depth ladder

::: figure wide
![A chart listing the underground features by depth below today's ground, from Lumpkin's Jail at about 15 feet to the Church Hill Tunnel's rail at about 82 feet under the crest, with bars for ranges and a note where no depth is known; beside it, a bar chart of coal-shaft depths from 228 to 935 feet](richmond-underground-depth-ladder.webp)

Every depth the record gives, on one scale, with the coal shafts beside it at their own. Not a
map, but the quickest way to see what is known and what is not.
:::

### Other options, not yet drawn

| Option | How it would be drawn | What it needs | What it cannot show |
|---|---|---|---|
| D. isoscape's own cutaway with buried parts | The cutaway engine already cuts through earth (`section.earth`, `squareEarth`) and models parts with a bottom `elevation` and a top `upTo`. Buried things would be parts in a history file, below the ground. | A depth for every part; convex pieces for the tunnel and sewers; a style for the curtain. | Anything without a depth, except as a curtain. |
| E. The block cut along A-A' | Option B with its front face on the section line, so the section's bands stand on the cut. | Nothing new. | Depth away from the cut. |
| F. Exploded depth layers | The plan lifted into slices (the street, 0-10 ft, 10-30 ft, 30-60 ft, deeper), stacked in isometric, each slice holding what lies at that depth. | A depth band for each thing; unknowns go on a slice of their own. | Exact depths within a slice. |
| G. A dated section | Section A-A' drawn for 1800, 1886, 1925, 1960 and today: the creek open, culverted, filled, the interstate built. | The fill estimate and the sewer dates settled. | The burial ground's extent. |
| H. Coal shafts as a diagram | Shafts and slopes drawn to scale in elevation, the city's tallest building beside them for size. | The shaft list (in hand). | Where the shafts are, deliberately (sensitive). |

## Possible forms (none chosen)

1. **A cutaway section across Shockoe Valley, Church Hill to Capitol Square.** One cut plane showing
   the Capitol extension, the valley's fill over the old ground, the arch and box sewers at the bottom
   and the Church Hill Tunnel entering the far hill. Needs the conduits' inverts (not in the FEMA
   study's profiles, which follow the street; FEMA's model input may have them) and the tunnel's grade. Cannot honestly show sewer depths, a burial
   ground's extent, or the inside of the Fed or the Capitol tunnels.
2. **One isometric plate with the ground lifted off, downtown to Rocketts.** Every line that exists,
   under a thin surface. Needs a stated depth for every line; most would float at a guessed level.
3. **A set: a big map with numbered boxes.** A plan with no depth claims, each box one place and
   its one sourced number. Needs decisions on which sensitive places appear.
4. **A dated series of the Shockoe Valley floor** (1800, 1886, 1925, 1960, today), using the history
   tools and the Sanborn tracing already in the repository. Needs the fill estimate and the sewer
   dates settled.

A coal-basin plate west of the city would be its own piece.

## Claims often repeated

{{legends}}

## Sources

Every source opened, with who holds it and its rights. Leads (never the source of a number) are marked.

{{sources}}
