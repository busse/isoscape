---
title: isoscape vs. photoreal 3D, GIS and painted maps
order: 96
summary: How isoscape compares with GIS, web 3D, Google's photoreal 3D tiles, AI-painted tiles, Gaussian splats and Blender.
deck: Google Earth, QGIS, Gaussian splats, Isometric NYC and isoscape all show a city in 3D. They were built for different jobs.
unlisted: true
---

# isoscape vs. photoreal 3D, GIS and painted maps

*Drafted with Claude and approved by Chris Busse; more in the [artist statement](artist-statement.md).
The links about other tools were checked on December 6, 2026. Prices and terms change.*

isoscape turns open map data into a drawing, saved as a single SVG file that opens in any
browser and prints at any size. I built it so someone without GIS software could map their own
neighborhood, and so every line on the map could be traced back to where it came from. Plenty of
other tools make 3D views of cities, and some do things isoscape can't. This page goes through
six of them.

::: figure
![A square chart. Across, from left to right, what a reader needs to open the result, from a GPU, an app or a live service to any browser and a plain file. Up, from drawn to photoreal. Photoreal 3D tiles and Gaussian splats sit top left; desktop GIS and web 3D from open data lower left; Blender renders and AI-painted tiles on the right; isoscape bottom right, drawn and opened as a plain file.](isoscape-vs-map.svg)

Across, what you need to open the result. Up, how real it looks. I placed them by eye from the
tables below.
:::

## The comparison

Opening a map and making one:

| | To open it | To make one | Where the facts come from |
|---|---|---|---|
| **isoscape** | Any browser; one SVG file, no GPU | Node 22.18 and a small JSON file, or a chat that can run code | OpenStreetMap, public elevation and traced fire-insurance maps, all named on the map; most building heights are guesses, and the map counts them |
| **Desktop GIS** | The desktop app, or an image or video from it | QGIS (free) or ArcGIS Pro (an annual license), and GIS skills | Whatever data you load; it can measure and query it |
| **Web 3D from open data** | A browser with WebGL | Code, plus a tile source, a key or an account | OpenStreetMap buildings and terrain tiles |
| **Photoreal 3D tiles** | A browser with WebGL, or Google Earth | An API key and a billing account | Google's aerial capture, as of the day it was flown |
| **AI-painted isometric tiles** | A browser with a zoomable tile viewer | A tuned image model, GPU time and a look at every tile | Painted from renders of a 3D source; the model can add things that aren't there |
| **Gaussian splats** | A browser with WebGL2 or WebGPU; phones handle 1 to 3 million splats | A capture and training, or a prompt to a world model | The camera, for a capture; a generated world makes up whatever the prompt leaves out |
| **Blender renders** | Images or video | Blender and modeling skill | Whatever you import or model |

Printing, cost and AI:

| | Printing | Cost | How long it lasts | With an AI chat |
|---|---|---|---|---|
| **isoscape** | The same file, at any size | Free tool, open data, static hosting | Static files and open data | Built from the start to be run from a chat; works the same without one |
| **Desktop GIS** | Print layouts at any size | QGIS free; ArcGIS by the year | Project files need the software | An assistant in ArcGIS (beta) and a plugin for QGIS; both work without AI |
| **Web 3D from open data** | A screenshot | Free libraries; tile hosting may bill | As long as its tile sources stay up | Coding agents write this kind of code well |
| **Photoreal 3D tiles** | Caching and offline use barred; some print uses allowed | Billed per session after a free allowance | As long as the API and its terms | The terms bar machine analysis of the tiles and AI training on them |
| **AI-painted isometric tiles** | A raster at the painted size | GPU and image-model fees | Static tiles | An image model paints every tile |
| **Gaussian splats** | Rendered frames | Viewers free; Marble from $20 a month | Files plus a viewer library | Marble works from a prompt; a captured splat needs no AI |
| **Blender renders** | Renders at any resolution | Free software; your time | Image files | An official connector lets a chat run Blender; it works without one |

## What isoscape is built for

### One file, any browser

A map is one SVG file. A browser draws it without a GPU, a plugin, an account or a tile
service, and the explorer adds pan and zoom. These files can get big. Downtown Richmond in 2026
is 16 MB, the James from I-195 to Rocketts Landing is 46 MB and Gwynn's Island is 60 MB, and a
25 MB map has taken a browser 10 to 20 seconds to open. The camera can't move, either. You pan
and zoom one fixed view.

### No GIS software

A place is a small JSON file with its center, its size and a few settings, plus two commands,
`fetch` and `build`. isoscape needs Node 22.18 or later. There's no GIS program to install, no
API key and no paid data. If you've never used a command line, the [first tutorial](explore-with-chat.md)
has a prompt you can paste into a chat that can run code, with your own place in the brackets.
It's still a command-line tool underneath, and some places need their data checked by eye.

### Sources on the map

Buildings and streets come from [OpenStreetMap](https://www.openstreetmap.org/copyright). The
ground comes from USGS 3DEP lidar in the US and from national or world elevation models
elsewhere. Each map carries their credits and licenses, and the "How this view was made" text
under it counts where the building heights came from. For [downtown Richmond in 2026](https://isoscape.chrisbusse.com/#richmond-downtown-time:2026),
102 of 3,782 heights come from a height tag and 472 from a floor count. The other 3,208 are
guesses from the kind of building. [How it's made](how-its-made.md) explains the rules.

### Past years

A dated series draws a place as it stood in a given year. It keeps the buildings standing today
that had been built by then and adds the ones since lost, traced from Sanborn fire-insurance maps
and other cited sources. [Downtown Richmond](downtown-through-time.md) goes back to the 1737
town plan. The older years are sketches, close to the shape of the city, and each one takes a lot
of work.

### Printing, and keeping it up

The file you see on screen is the file that gets printed. The site is static files, so a visitor
costs nothing to serve, and it doesn't depend on anyone's API terms. Anything drawn from
OpenStreetMap carries its license (ODbL), and the traced historic buildings are public domain
(CC0). The [Data page](data.md) has the details.

### Why it looks drawn

The style comes from [dotscene](https://github.com/busse/dotscene), another project of mine:
inked edges, a dot on every corner, flat fills. It leaves room for labels, counts, cutaways and
floods, and nobody mistakes it for a photograph.

## Desktop GIS

GIS is for answering questions about a place. How far is it from here to the river, how much of
this block floods, which parcels changed hands? isoscape can't do any of that.

[QGIS](https://qgis.org/) is free and open source. Its
[3D map view](https://docs.qgis.org/testing/en/docs/user_manual/map_views/3d_map_view.html) lays
your layers over terrain from an elevation raster, with lights, shadows and a vertical scale, and
it can save the view as an image or export the scene as an `.obj` file for Blender.
[ArcGIS Pro](https://www.esri.com/en-us/arcgis/products/arcgis-pro/buy) does all that and more
on an annual license; the cheaper personal-use license is for noncommercial work only. Unless
your readers own the software, they get an image or a video. You need GIS skills and the data.
Both programs have full print layouts, and they print well.

Esri's [ArcGIS Pro assistant](https://doc.esri.com/en/arcgis-pro-assistant/latest/index.html),
still in beta, runs common actions and writes ArcPy scripts. QGIS has a third-party
[MCP plugin](https://plugins.qgis.org/plugins/qgis_mcp_plugin/) that lets a chat load layers,
run processing tools and render maps. Neither program needs them.

## Web 3D from open data

Here the reader moves the camera, and that's the big advantage. Web 3D can also update live from
its data and stream a whole country.

[MapLibre GL JS](https://maplibre.org/projects/gl-js/) draws 3D terrain and extruded buildings
in the browser with WebGL. Its
[3D buildings example](https://maplibre.org/maplibre-gl-js/docs/examples/display-buildings-in-3d/)
takes heights from OpenStreetMap vector tiles. [CesiumJS](https://cesium.com/platform) is open
source under Apache 2.0. Its worldwide OpenStreetMap buildings layer streams from Cesium ion,
which [needs an account and an access token](https://cesium.com/learn/cesiumjs-learn/cesiumjs-quickstart/)
and is free for noncommercial use. With [Three.js](https://threejs.org/) you can build almost
anything, and coding agents are good at it. PhiloLabs reported building an explorable
[Union Square in San Francisco](https://thenewstack.io/ai-agents-3d-playwright/) from
OpenStreetMap and reference photos in about two hours, for about $33 of agent time.

Readers need WebGL, and the map works only as long as its tile sources do. To print, you take a
screenshot. The data is the same open data isoscape uses, with the same missing building heights.

On December 6 I tried drawing isoscape's own downtown Richmond 2026 scene in Three.js, with the
same data and palette: 3,782 buildings, 1,831 bridge pieces and a 603 by 403 height grid. The
page came to 4.7 MB (1.1 MB compressed) plus 0.67 MB of Three.js, against 16 MB for the SVG, and
it drew 559,392 triangles with a camera you can move and a sun that casts shadows. It needs
WebGL, and it leaves out isoscape's draw order, hillshade bands, contours, rapids, labels and
roof shapes.

Nothing in the viewer uses AI. Agents can write all of it.

## Hosted photoreal 3D tiles

These look like the real place, everywhere Google has flown, and nobody has to trace or guess
anything. For recent decades Google has more history, too.
[Google Earth's historical imagery](https://blog.google/products/earth/3-imagery-updates-to-google-earth-and-maps/)
goes back as far as about 80 years, in flat aerial photos.

[Google Photorealistic 3D Tiles](https://developers.google.com/maps/documentation/tile/3d-tiles)
stream Google's 3D capture of cities into a 3D Tiles renderer such as CesiumJS. A maker reviews
the terms, sets up a billing account and gets an API key, and Google
[bills per session](https://developers.google.com/maps/documentation/tile/usage-and-billing)
after a free allowance. Readers need WebGL. The city appears as it was on the day of the capture,
and Google Earth switches 3D buildings off while
[historical imagery](https://developers.google.com/maps/documentation/earth/historical-imagery)
is on.

Read the terms before you build anything with these. The
[Map Tiles API Policies](https://developers.google.com/maps/documentation/tile/policies) forbid
pre-fetching, storing or caching the tiles except as the terms allow, and they list offline use
among the uses that aren't allowed. Google's logo and the data credits have to stay on screen.
You can lay your own 3D objects over the tiles only if they weren't extracted, traced or otherwise
derived from them. Section 3.2.3 of the [Google Maps Platform Terms](https://cloud.google.com/maps-platform/terms)
forbids creating content from Google Maps content (tracing building outlines and building 3D or
terrain models are two of its examples) and using it to train AI models. On printing, the tile
policy says only that Street View imagery may not be printed. Google's
[general rules for maps in print](https://about.google/brand-resource-center/products-and-services/geo-guidelines/)
allow some uses with credit, such as books of up to 5,000 copies, and forbid others, such as
cover art. I found nothing about selling prints made from these tiles. Ask Google first.

An agent can write the viewer. The policies forbid using the tiles for image analysis or machine
interpretation, and the terms forbid training on them.

## AI-painted isometric tiles

Painted tiles have a texture and a sense of fun that a line drawing doesn't, and they can cover
a whole city.

[Isometric NYC](https://cannoneyed.com/projects/isometric-nyc), from January 2026, is a giant
pixel-art map of New York painted tile by tile with image models. Andy Coenen built it with
coding agents, Claude Code, Gemini CLI and Cursor among them, and painted from renders of
Google's 3D tiles. Before he tuned a model to his style, he rated its consistency "at best
50/50". He fine-tuned an image-edit model on about 40 examples, a run of about four hours that
cost about $12. Then he reviewed the tiles, fixed the ones the model got wrong and rented a GPU
at under $3 an hour to paint about 40,000 of them. It opens in a browser in a zoomable tile
viewer.

The tiles show whatever the model was given, and the model can paint things that aren't there.
A print is a raster at the size the tiles were painted.

AI does the painting here, and the maker checks it.

## Gaussian splats

A captured splat is the most lifelike record of a real space you can open in a browser, and you
can make one from a phone video. A generated world doesn't need any data.

A splat scene is millions of soft, colored blobs. [Spark](https://github.com/sparkjsdev/spark),
from World Labs, draws them in Three.js with WebGL2, and since
[version 2.0](https://worldlabs.ai/blog/spark-2.0) it streams large worlds in levels of detail.
Its [performance guide](https://sparkjs.dev/docs/performance/) suggests 1 to 2 million splats on
an Android phone and 1 to 3 million on an iPhone. PlayCanvas's free, open-source
[SuperSplat](https://blog.playcanvas.com/new-in-supersplat-webgpu-and-streaming-bring-huge-performance-wins)
added a WebGPU renderer and streaming in June 2026.
[Marble](https://worldlabs.ai/blog/marble-world-model), World Labs' world model, makes splat
worlds from text, an image or a video, and its makers say it has to invent whatever a prompt
leaves out. Its [plans](https://docs.worldlabs.ai/marble/support/account-billing) start free;
the first paid one is $20 a month.

A captured splat shows what the camera saw on one day. A print is a rendered frame.

Marble runs on a generative model. [splat-transform](https://developer.playcanvas.com/user-manual/splat-transform/)
is a command-line tool that a script or an agent can run. A splat you capture and train from
your own photos doesn't involve a chat.

## Blender renders

Blender gives you full control of light, materials and the camera. The result can look
photoreal or drawn, whichever you want.

[Blender](https://www.blender.org/) is free. You import a city (QGIS can export one) or model it,
then render stills or video at any resolution, and those print well. The facts are whatever you
brought in. Readers get pictures; they can't move around the scene.

Anthropic's [Blender connector](https://www.anthropic.com/news/claude-for-creative-work), built
by the Blender developers and launched on April 28, 2026, lets a chat run Blender's Python API
to inspect a scene or change many objects at once. Blender works fine without it.

## Picking one

If you want to stand on a street and see it as it looks today, use Google Earth or a photoreal
3D viewer. For measuring and analysis, use GIS. MapLibre or CesiumJS will let readers fly around
your data on the web. A splat is the way to keep a room or a garden as it looked. Blender gives
you every pixel. And if you want a print of your neighborhood as it stood in 1925, with the
sources on it, that's what isoscape is for.

## How this page was made

I asked for this page on December 6, 2026, and it was drafted with Claude. I had each claim about
another tool checked against that tool's own pages the same day, and cut the ones that couldn't
be confirmed. The chart is drawn in code (`tools/diagrams/faq.ts`) in the maps' palette. The
record of the work is in `drafts/isoscape-vs/casestudy/`.
