---
title: isoscape vs. photoreal 3D, GIS and painted maps
order: 96
summary: Six other ways to make a 3D view of a real place, what each needs and gives, where each does better than isoscape, and what isoscape puts first.
deck: Six other ways to make a 3D view of a real place, what each one needs and gives, and where each one does better than isoscape.
unlisted: true
---

# isoscape vs. photoreal 3D, GIS and painted maps

*Drafted with Claude and approved by Chris Busse; see the [artist statement](artist-statement.md).
Every claim about another tool links its source, checked on December 6, 2026. Prices and terms
change, so follow the links before you rely on them.*

isoscape draws a real place from open data as one file. Any browser opens it, and any printer
prints it. You can make one without GIS software, the map names every source it was drawn from,
and it can show the place in a past year. It looks drawn because I draw it, with code. This page
sets it beside six other ways people make 3D views of cities and land today, so you can see what
each one is good at and why isoscape is built the way it is.

::: figure
![A square chart. Across, from left to right, what a reader needs to open the result, from a GPU, an app or a live service to any browser and a plain file. Up, from drawn to photoreal. Photoreal 3D tiles and Gaussian splats sit top left; desktop GIS and web 3D from open data lower left; Blender renders and AI-painted tiles on the right; isoscape bottom right, drawn and opened as a plain file.](isoscape-vs-map.svg)

Where each way sits. Across, what a reader needs to open the result. Up, how real it looks. The
places come from the table below, by eye.
:::

## The short version

What a reader needs, what a maker needs, and where the facts come from:

| | To open it | To make one | Where its facts come from |
|---|---|---|---|
| **isoscape** | Any browser; one SVG file, no GPU | Node 22.18 and a small JSON file, or a chat that can run code | OpenStreetMap, public elevation, traced fire-insurance maps, named and counted on each map; most building heights guessed |
| **Desktop GIS** | The desktop app, or an image or video from it | QGIS (free) or ArcGIS Pro (an annual license), and GIS skills | Whatever data you load; it can measure and query it |
| **Web 3D from open data** | A browser with WebGL | Code, plus a tile source, a key or an account | OpenStreetMap buildings and terrain tiles |
| **Photoreal 3D tiles** | A browser with WebGL, or Google Earth | An API key and a billing account | Google's aerial capture, as of the day it was flown |
| **AI-painted isometric tiles** | A browser with a zoomable tile viewer | A tuned image model, GPU time and a look at every tile | Painted from renders of a 3D source; the model can invent detail |
| **Gaussian splats** | A browser with WebGL2 or WebGPU; phones handle 1 to 3 million splats | A capture and training, or a prompt to a world model | What the camera saw; a generated world invents what the prompt leaves out |
| **Blender renders** | Images or video | Blender and modeling skill | Whatever you import or model |

What it costs, how it prints, how long it lasts, and how it works with an AI chat:

| | Printing | Cost | How long it lasts | With an AI chat |
|---|---|---|---|---|
| **isoscape** | The same file, at any size | Free tool, open data, static hosting | Static files; open, credited data | Made from the start to be run from a chat; runs the same with no AI |
| **Desktop GIS** | Print layouts at any size | QGIS free; ArcGIS by the year | Project files need the software | An assistant in ArcGIS (beta) and a plugin for QGIS; both run without AI |
| **Web 3D from open data** | A screenshot | Free libraries; tile hosting may bill | As long as its tile sources stay up | Plain code that coding agents write well |
| **Photoreal 3D tiles** | Caching and offline use barred; some print uses allowed | Billed per session after a free allowance | As long as the API and its terms | The terms bar machine analysis of the tiles and AI training on them |
| **AI-painted isometric tiles** | A raster at the painted size | GPU and image-model fees | Static tiles | AI paints every tile |
| **Gaussian splats** | Rendered frames | Viewers free; Marble from $20 a month | Files plus a viewer library | Marble works from a prompt; captured splats need no AI |
| **Blender renders** | Renders at any resolution | Free software; your time | Image files | An official connector lets a chat run Blender; runs without it |

## What isoscape puts first

### It opens anywhere

A map is one SVG file. A browser draws it with no GPU, no plugin, no account and no tile
service, and the explorer adds pan and zoom. The cost is size. Downtown Richmond in 2026 is a
16 MB file, the James from I-195 to Rocketts Landing 46 MB and Gwynn's Island 60 MB, and a
25 MB map has taken a browser 10 to 20 seconds to open. The camera is fixed too. You pan and
zoom one view; you cannot walk down a street or turn the city around.

### Anyone can make one

A place is a small JSON file (its center, its size, a few choices) and two commands, `fetch`
and `build`. isoscape needs Node 22.18 or later and nothing else: no GIS desktop software, no
API key and no paid data. If a command line is new to you, paste the prompt in the
[first tutorial](explore-with-chat.md) into a chat that can run code, with your place in the
brackets. It is still a command-line tool, and some places need a second look at their data.

### Every feature has a source, and the map counts what it guessed

Buildings and streets come from [OpenStreetMap](https://www.openstreetmap.org/copyright), the
ground from USGS 3DEP lidar in the US and from national or world elevation models elsewhere,
each with its credit and license on the map. "How this view was made", under every map, counts
which building heights were measured, which came from a floor count and which were guessed.
The counts are not flattering. In [downtown Richmond in 2026](https://isoscape.chrisbusse.com/#richmond-downtown-time:2026),
102 of 3,782 heights come from a height tag, 472 from a floor count and 3,208 are guesses from
the kind of building. [How it's made](how-its-made.md) has the rules.

### It can show a year

A dated series draws a place as it stood in a past year: the buildings standing today that had
been built by then, plus buildings since lost, traced from Sanborn fire-insurance maps and other
cited sources. [Downtown Richmond](downtown-through-time.md) goes back to the 1737 town plan.
The older years are sketches, true to the shape of the city, and each one takes real work.

### It prints and lasts

The file on screen is the file that prints, at any size. The site is static files, so it costs
nothing per visitor, and no vendor's terms can take it away. The data stays open: anything drawn
from OpenStreetMap carries its license (ODbL), and the traced historic buildings are public
domain (CC0). The [Data page](data.md) has both.

### It is a drawing on purpose

Inked edges, a dot on every corner and flat fills leave room for labels, counts, cutaways and
floods, and they tell the reader plainly that this is a drawing made from data. The look comes
from [dotscene](https://github.com/busse/dotscene), my other project.

## Desktop GIS

**Where it beats isoscape:** GIS answers questions. It measures, overlays, queries and edits
data, and isoscape only draws.

[QGIS](https://qgis.org/) is free and open source, and its
[3D map view](https://docs.qgis.org/testing/en/docs/user_manual/map_views/3d_map_view.html) drapes
layers over terrain from an elevation raster, with lights, shadows and a vertical scale. It
saves the view as an image or exports the scene as an `.obj` file for Blender.
[ArcGIS Pro](https://www.esri.com/en-us/arcgis/products/arcgis-pro/buy) does the same and much
more, under an annual license; the personal-use license is for noncommercial work. Either way,
the reader sees an image or a video unless they own the software, and the maker needs GIS skills
and the data at hand. Printing is a strength: both have full print layouts.

**With an AI chat:** Esri's
[ArcGIS Pro assistant](https://doc.esri.com/en/arcgis-pro-assistant/latest/index.html), in beta,
runs common actions and writes ArcPy scripts. For QGIS, a third-party
[MCP plugin](https://plugins.qgis.org/plugins/qgis_mcp_plugin/) lets a chat load layers, run
processing tools and render maps. Both programs work in full without either.

## Web 3D from open data

**Where it beats isoscape:** the reader moves the camera. Web 3D can also update live from its
data and stream a whole country.

[MapLibre GL JS](https://maplibre.org/projects/gl-js/) draws 3D terrain and extruded buildings
in the browser on WebGL; its own example of
[3D buildings](https://maplibre.org/maplibre-gl-js/docs/examples/display-buildings-in-3d/) reads
heights from OpenStreetMap vector tiles. [CesiumJS](https://cesium.com/platform) is open source
under Apache 2.0; its global OpenStreetMap buildings layer streams from Cesium ion, which
[needs an account and an access token](https://cesium.com/learn/cesiumjs-learn/cesiumjs-quickstart/)
and is free for noncommercial use. [Three.js](https://threejs.org/) builds anything, and coding
agents write it well: PhiloLabs reported building an explorable
[Union Square in San Francisco](https://thenewstack.io/ai-agents-3d-playwright/) from
OpenStreetMap and reference photos in about two hours, for about $33 of agent time.

A reader needs WebGL, and the page stays up only as long as its tile sources do. Printing means
a screenshot at screen size. Facts come from the same open data isoscape uses, with the same
gaps in building heights.

A test on December 6 drew isoscape's own downtown Richmond 2026 scene with Three.js, from the
same data and palette: 3,782 buildings and 1,831 bridge pieces on a 603 by 403 height grid. The
page came to 4.7 MB (1.1 MB compressed) plus 0.67 MB of Three.js, against 16 MB for the SVG of
that scene, and it drew 559,392 triangles with a movable camera and a sun that casts shadows.
It needs WebGL, and it has none of isoscape's draw order, hillshade bands, contours, rapids,
labels or roof shapes.

**With an AI chat:** this is plain code, and agents write it; the viewer itself has no AI in it.

## Hosted photoreal 3D tiles

**Where it beats isoscape:** it looks like the place, everywhere Google has flown, with nothing
to trace or guess. [Google Earth's historical imagery](https://blog.google/products/earth/3-imagery-updates-to-google-earth-and-maps/)
also reaches back as far as about 80 years in flat aerial photos.

[Google Photorealistic 3D Tiles](https://developers.google.com/maps/documentation/tile/3d-tiles)
stream Google's 3D capture of cities into any 3D Tiles renderer, such as CesiumJS. To use them,
a maker reviews the terms, sets up a billing account and gets an API key; use is
[billed per session](https://developers.google.com/maps/documentation/tile/usage-and-billing)
after a free allowance. A reader needs WebGL. The city shows as it was on the day it was
captured, and Google Earth turns 3D buildings off while
[historical imagery](https://developers.google.com/maps/documentation/earth/historical-imagery)
is on.

The terms shape what you can make. The
[Map Tiles API Policies](https://developers.google.com/maps/documentation/tile/policies) forbid
pre-fetching, storing or caching the tiles except as the terms allow, list offline use among
the uses not allowed, and require Google's logo and the data credits on screen. You may lay your
own 3D objects over the tiles only if they are not extracted, traced or otherwise derived from
them. The [Google Maps Platform Terms](https://cloud.google.com/maps-platform/terms), section
3.2.3, rule out creating content from Google Maps content (tracing building outlines and building
3D or terrain models are two of its examples) and using it to train AI models. The tile policy's
only print rule is that Street View imagery may not be printed. Google's
[general rules for maps in print](https://about.google/brand-resource-center/products-and-services/geo-guidelines/)
allow some uses with credit, such as books up to 5,000 copies, and rule out others, such as
cover art. I found nothing that covers prints made from these tiles for sale; ask Google first.

**With an AI chat:** an agent can write the viewer. The policies rule out using the tiles for
image analysis or machine interpretation, and the terms rule out training on them.

## AI-painted isometric tiles

**Where it beats isoscape:** a rich, playful look at city scale, with a texture a line drawing
does not have.

[Isometric NYC](https://cannoneyed.com/projects/isometric-nyc), from January 2026, is a giant
pixel-art map of New York painted tile by tile with image models. Its maker, Andy Coenen, built
it with coding agents including Claude Code, Gemini CLI and Cursor. He painted from renders of
Google's 3D tiles, and before he tuned a model to his style he put its consistency at "at best
50/50". He then fine-tuned an image-edit model on about 40 examples, a run of about four hours
for about $12, reviewed the tiles and fixed the ones the model got wrong, and rented a GPU at under
$3 an hour to paint about 40,000 tiles. It opens in a browser through a zoomable tile viewer.

The facts come from whatever the model was shown, and the model can paint things that are not
there. A print is a raster at the size it was painted.

**With an AI chat:** AI paints every tile, and the maker reviews them.

## Gaussian splats

**Where they beat isoscape:** a captured splat is the most lifelike record of a real space you
can open in a browser, and you can make one from a phone video. A generated world needs no data
at all.

A splat scene is millions of soft, colored blobs. [Spark](https://github.com/sparkjsdev/spark),
from World Labs, draws them in Three.js on WebGL2 and, since
[version 2.0](https://worldlabs.ai/blog/spark-2.0), streams large worlds in levels of detail.
Its own [guide](https://sparkjs.dev/docs/performance/) budgets 1 to 2 million splats on an
Android phone and 1 to 3 million on an iPhone. PlayCanvas's free, open-source
[SuperSplat](https://blog.playcanvas.com/new-in-supersplat-webgpu-and-streaming-bring-huge-performance-wins)
added a WebGPU renderer and streaming in June 2026.
[Marble](https://worldlabs.ai/blog/marble-world-model), World Labs' world model, makes splat
worlds from text, an image or a video. Its makers say that from a prompt alone it must invent
every detail the prompt leaves out. Its
[plans](https://docs.worldlabs.ai/marble/support/account-billing) start free and run from $20
a month.

A captured splat shows what the camera saw on one day. A print is a rendered frame.

**With an AI chat:** Marble is a generative model through and through.
[splat-transform](https://developer.playcanvas.com/user-manual/splat-transform/) is a
command-line tool that scripts and agents can run. A splat captured and trained from your own
photos needs no AI chat at all.

## Blender renders

**Where it beats isoscape:** full control of light, material and camera, and any look at all,
photoreal or drawn.

[Blender](https://www.blender.org/) is free. You import a city (QGIS can export one) or model
it, then render stills or video at any resolution, which print well. The facts are whatever you
bring in, and the reader gets pictures, without the scene.

**With an AI chat:** Anthropic's
[Blender connector](https://www.anthropic.com/news/claude-for-creative-work), built by the
Blender developers and launched on April 28, 2026, lets a chat run Blender's Python API to
inspect scenes and batch changes. Blender works in full without it.

## Which to use when

- To walk down a street as it looks today, open Google Earth or a photoreal 3D viewer.
- To measure, query or analyze a place, use GIS.
- To let readers fly around your data on the web, use MapLibre or CesiumJS.
- To keep a room, a building or a garden as it looked, capture a splat.
- To control every pixel of a picture, render it in Blender.
- To print your neighborhood as it stood in 1925, with every source named, use isoscape.

## How this page was made

Chris Busse asked for this page on December 6, 2026. It was drafted with Claude and checked
against each tool's own pages that day; the claims that could not be confirmed were left out.
The chart is drawn in code (`tools/diagrams/faq.ts`) in the maps' palette. The record of the
work is in `drafts/isoscape-vs/casestudy/`.
