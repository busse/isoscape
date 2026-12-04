# isoscape

Isometric dot-and-line views of real places, built from open map data.

See the maps at [isoscape.chrisbusse.com](https://isoscape.chrisbusse.com/) · The shop,
which supports the work: [chrisbusse.com](https://chrisbusse.com/).

A sibling of [dotscene](https://github.com/busse/dotscene): the same visual language (inked
edges, a dot on every corner, flat fills), but driven by geography instead of hand-placed
points. Where dotscene is for authoring a scene, isoscape is for *surveying* one. You give it a
frame on the world, and it fetches OpenStreetMap, extrudes every building, raises the bridges,
sorts it all back to front and writes an SVG and a pan-and-zoom page.

The first region is downtown Richmond, VA, from Tredegar to the Mayo Bridge, in two
versions: a flat plate, and one shaped by real elevation. Richmond sits on the Fall Line,
where the James drops off the Piedmont onto the coastal plain. Through this slice the river
falls about 10 m through boulder fields and rapids to the head of tide at the Mayo Bridge,
under bluffs that rise 50 m to downtown, Oregon Hill and Church Hill.

![Downtown Richmond and the James River on the Fall Line, isometric with terrain](docs/richmond-downtown-topo.png)

The widest view, `richmond-i195-rocketts`, follows the James for 7.85 km, from I-195 to
Rocketts Landing. Every mapped building is drawn (about 6,750), as are all bridges, rapids
and the bluffs on both banks. It is a 36 MB SVG, and `--png` renders it at 18,840 px wide.

![The James through Richmond from I-195 to Rocketts Landing](docs/richmond-i195-rocketts.png)

`gwynns-island` is tidewater: Gwynn's Island and Mathews County, from the Route 3 bridge over
the Piankatank to Milford Haven, with Deltaville and Stingray Point across the river. Here the
water comes from OSM's coastline. OSM maps few buildings and little land cover here, so
footprints come from Microsoft's model and woods and fields from NLCD (see
[Extra sources](#extra-sources)).

![Gwynn's Island, Mathews County, VA](docs/gwynns-island.png)

```sh
node bin/isoscape.js fetch richmond-downtown        # OSM + elevation → data/richmond-downtown/
node bin/isoscape.js build richmond-downtown-topo   # → out/richmond-downtown-topo.{svg,html}
node bin/isoscape.js build richmond-downtown        # the flat version
node bin/isoscape.js build richmond-downtown-topo --palette night --png
```

Then open `out/index.html`, the explorer.

## Make your own

isoscape is free and open source. Open a chat with Claude (we used Claude Opus 5.5) and say:

> Use the GitHub repo busse/isoscape to make an isometric map of *your place*.

Claude clones the repo, writes a region file for your place (`regions/<name>.json`: a center,
a width and depth in meters, see [Region config](#region-config)), fetches OpenStreetMap and
elevation, and builds the SVG and the pan-and-zoom page. It takes a few minutes. Terrain works
anywhere: USGS 3DEP in the US, IGN in France, swisstopo in Switzerland, GSI in Japan, and
Copernicus's 30 m model for the rest of the world (see [Elevation sources](#elevation-sources)). Your map is yours to print and share; credit OpenStreetMap (see
[LICENSE-maps.md](LICENSE-maps.md)).

**How isoscape was made.** isoscape was built, and the shop is run, in chats with
Claude, Anthropic's AI, using Claude Opus 5.5, directed and reviewed by Chris Busse. Claude wrote
the code, traced the historic buildings, laid out the prints, and set up the shop. Chris Busse
draws the maps with isoscape, in code, from open data; nothing is drawn by hand. The historic
years are machine-traced sketches.

Prints of some of the designs on the isoscape site are sold in the shop at
[chrisbusse.com](https://chrisbusse.com), made to order; the site links to a
design's print only while it is on sale (`shop.onSale`, below). The tool stays here for good.

## The explorer

Every `build` is archived under `out/builds/<timestamp>-<name>/`: the SVG, a thumbnail, and
a `meta.json` holding the commit (and whether the source had uncommitted changes), the
region's settings, the timings, and every number the build measured. Each build then
rewrites `out/index.html`, a single local page over all of them:

- **Left column:** builds grouped by region, newest first, each with its thumbnail, palette,
  age, note and commit. Type to filter.
- **Middle:** the selected build. Drag to pan, scroll to zoom, double-click to fit. Stepping
  between builds of the same frame keeps the view, so you can flick back and forth.
- **Bottom:** when and from what it was built, its measures, and its settings.
- **Compare** (`C`, or ⌥-click a second build): B is laid over A in the same scene
  coordinates, with a divider to drag. The info panel shows the change in every measure and
  every setting that differs. The divider's moves and look live in `src/compare.ts`, shared
  with the compare figures a content page can place (`::: compare`, under "Adding a page").
- **How this view was made** (`M`, a tab in the info panel): the selected build explained in
  sentences, written from its `meta.json`: the frame and camera, which data went in, the
  elevation range, where the building heights came from, bridge rules, rapids, the commit.
  Each part links to the matching section of the site's pages. Measures an older build did
  not record are marked as unknown. When comparing, A and B are shown side by side.
- **Pages** (top of the left column): longer reading, such as *How it's made* (the whole
  pipeline, and what is measured, inferred or guessed) and *About, credits and licenses*.

Keys: `↑`/`↓` step through builds, `F` fits, `1` shows actual size, `C` compares, `I`
toggles the info panel, `M` switches to "How this view was made", `/` filters, `Esc` leaves a
page for the viewer. The URL hash holds the selection: `#<id>`, `#<idA>..<idB>` to compare,
`/made` on either for the tab, `#/<page>` or `#/<page>/<section>` for a page. A reload (after
the next build) keeps your place, and Back and Forward move between pages and the viewer.

### Link previews

Chat apps and social sites (Facebook, Threads, LinkedIn, iMessage, Slack, X, Bluesky, Discord)
run no script and never send the `#…` part of a link, so every `index.html#…` address previews
as `index.html` itself: the site's card, never the map or page it names. So the explorer also
writes share pages in `out/s/`, each with its own title, description, canonical link and
1200×630 picture, and a script that sends a visitor on into the explorer, keeping any fragment
the link carries:

- `s/<name>.html` for each map and each year of a dated series, named as its static page
  `m/<name>.html` is and opening its lasting route (`#<region>` or `#<region>:<year>`), so the
  address outlives rebuilds;
- `s/page-<slug>.html` for each content page;
- `s/<id>.html` for each build. One left from a build that is gone is rewritten to its region's
  card, and the explorer opens a gone build id as the newest build of the same name, so links
  already shared keep working and keep a picture that exists.

The **Link** button (`L`, and "Copy link" on a page; on a phone, the share sheet) copies the
share page's address, with the view in the fragment: `s/lm-grand-canyon.html#lm-grand-canyon@…`.
Served over http(s), the explorer also shows that address in the address bar (with
`history.replaceState`; `<base href="./">` keeps every relative URL beside `index.html`), so an
address copied from there previews too, and reloading it comes back to the same view. Its
canonical link follows the `p/` or `m/` page of what is shown, which is what a browser's own
Share sends in Chrome. Analytics still report the explorer's own path with the route
(`/isoscape/#lm-grand-canyon`), as before. An address written by hand as `index.html#…` still
opens the view, and still previews as the site.

The picture for a build is `out/builds/<id>/social.png` (the picture cropped to 1.91:1;
`rsvg-convert` or Chrome renders it, else the thumbnail stands in), and previews use
`social.jpg` beside it (ImageMagick or Python's Pillow makes it, about a fifth the bytes; some
apps drop pictures near 1 MB). A page's own picture is its front matter's `social:` (below).
`isoscape explorer` makes any missing images and pages.

Previews need absolute URLs: before publishing, give the public address of `out/` in
`isoscape.config.json` (`{ "siteUrl": "https://example.org/isoscape/" }`), in
`ISOSCAPE_SITE_URL`, or as `--site-url` on `build`, `series` or `explorer`, and rebuild the
page. `"flagship": "<region>"` there picks the site's own preview image (default: the newest build), which content
pages share unless their front matter names their own (`social:`, below).

To check every page's preview tags, in an output directory or on the live site:

```sh
python3 tools/check/previews.py out/
python3 tools/check/previews.py https://isoscape.chrisbusse.com/
```

It lists each page with a missing tag, a relative URL, an image that is not served (or not in
the directory), not 1.91:1, not the size its tags say, or over 1 MB, and exits 1 if any has
one.

To check the addresses and Link buttons in a real browser before publishing, offline:

```sh
PLAYWRIGHT_CORE=<folder of playwright-core> node tools/check/browser.mjs out/
```

It serves the directory at `/isoscape/` (a path, as GitHub Pages does) and blocks every other
host. In headless Chrome, on a desktop window and a phone-sized one, it follows links to a
page, a map, a year and a set, then goes Back and Forward. It reloads each kind of share address and
opens old `#…` links and an old build's share page. It follows the static pages' links in,
presses Link and fetches what it copied as a crawler would, and checks the shop link's tags. It
prints PASS or FAIL for each, with screenshots in `out/check/browser/`, and says "skipped"
without playwright-core (`npm install playwright-core` anywhere; it is not a dependency) or
Chrome (`$CHROME`). Platforms cache a preview for days or weeks after first fetching a URL; to see a fixed one
at once, ask for it again in Facebook's Sharing Debugger or LinkedIn's Post Inspector, or share
the URL with a `?v=2` on the end.

The same file can give the explorer a front page. `"home"` has a `title`, an `intro`, `heroes`
(featured views, each a `region`, optional `year` in a dated series, `title`, `blurb`, and
optional `shopLabel`; a hero with `page`, a series page's route such as `"#/downtown-through-time"`,
sends its picture, year chips and button there, at the year, instead of into the viewer, its
button reading `pageLabel` or "Step through the years"), `sections` (each a `title`, the region-name `prefixes` it holds, and optionally
`homeTitle`, `blurb`, `order` (region names to show first), `collapsed` and `shopLabel`), and `links` shown at the bottom.
An optional `stories` (`title`, `blurb`, and `pages`, a list of page slugs) shows those pages as cards
under the featured views, each with its link-preview picture, title and summary; an unlisted page is left out.
The page then opens on the front page (`#home`). The build list is grouped by the same
sections, with featured regions first and folded sections closed. See this repo's own
`isoscape.config.json`.

#### The shop, and what is on sale

`"shop"` has a `label`, a `url` (the shop's front page), a `cta`, and `onSale`, the one list of
what is for sale:

```json
"shop": {
  "label": "Prints at chrisbusse.com",
  "url": "https://chrisbusse.com/",
  "cta": "Buy prints of these maps",
  "onSale": { "broad-street-cutaway": "https://chrisbusse.com/products/…" }
}
```

Each key of `onSale` is a region prefix, a set's page slug or a content page's slug, and its
value the product or collection URL. A subject (a region, or a page's slug) is on sale under the
longest key it starts with: `"richmond"` covers every `richmond-…` region, and a longer
`"richmond-streetcars"` overrides it for those. A key with a year, `"<region>:<year>"` (the
explorer's route for that year, e.g. `"richmond-downtown-time:1925"`), names that one year's
view of a dated region and nothing else: not its other years, nor the series' page
(`m/<region>.html`); it must match the year exactly. The site always links to the shop's front page
(the explorer's header, the front page's banner and "Shop prints ↗" atop every static page),
and links to buy only what `onSale` names:

- a map ("Buy a print ↗", or its featured view's `shopLabel`): the explorer's info bar, its
  front page, and `m/<region>.html` (a year's: `m/<region>-<year>.html`);
- a front-page section (its `shopLabel`, else "Buy prints ↗"): when every one of its `prefixes`
  is on sale under one URL, else when the slug of its story `page` is;
- a content page (a button at its head and its foot, in the explorer and in `p/<slug>.html`, and
  a link in its share page `s/page-<slug>.html`): when its own slug is on sale, else when every
  map it links to is on sale under one URL, else when the section whose story it tells is (a
  set's page on sale as a collection says "Prints of this set ↗");
- a piece of a set (a place's or stop's print, the map alone, the framed map): beside the
  link to its view in a content page, from `shop.products` (below).

`shop.products` maps the explorer view each set piece is cut from (the store catalog's
`explore`, e.g. `"broad-street-lines:1943@-494,-1066,6"`, or the whole map's
`"broad-street-lines:1943"`) to its prints: `[{ "url", "label", "design" }]`. Where a page links to
that view, the link to buy goes beside it: after "See it on the map" in a box's line of links
("Buy a print of this place ↗"), or at the end of the paragraph ("Open the map … Buy a print of
the map alone ↗ · Buy a print of the map with every place ↗"). It is written, never by hand, by
`python3 tools/release/products.py <store-dir>` from the store's catalog and product handles and
the board's `on_sale`: only set boxes, maps and framed maps that the board has on sale and the
store has active. Rerun it whenever a piece goes on or off sale (`--check` says whether it is
current, and it warns of a piece no page links to).

Where more than one print is made from the same view, its `onSale` value is a list: the first
entry is the view's own buy link (a URL, or `{ "url", "label" }` to name it), and each further
`{ "url", "label" }` is shown beside it, in the explorer's info bar and on the view's map page:

```json
"richmond-downtown-time:2026": [
  { "url": "https://chrisbusse.com/products/richmond-2026", "label": "Buy Richmond, 2026 ↗" },
  { "url": "https://chrisbusse.com/products/richmond-then-and-now", "label": "Buy Richmond, Then & Now ↗" }
]
```

Everywhere else (sections, content pages) the key counts as on sale under its first URL.

`cta` replaces "Shop prints" in the header only while something is on sale. With `onSale`
empty, nothing anywhere links to a product or collection, and no text says so. Per-view or
per-section `shop` URLs, and the old `shop.links`, are ignored. To put a design on sale, add its
key and URL and rerun `isoscape explorer`; to take it off, remove the key.

### Static pages and search

The explorer is one page that routes with the URL fragment, so a search engine sees a single
address, and the share pages forward into it at once. So `isoscape explorer` (and every build)
also writes a plain HTML page for everything worth finding, beside `index.html`:

- `p/<slug>.html`: every content page, its whole text in the document, with GitHub-style
  anchors, links between pages as files, its images copied into `p/`, and "Open this in the
  explorer". Where the page is on sale (see `onSale` above), a shop button goes to it. A series
  page (`series:`) lists the series' years before its first section, each a link to its `m/` page.
- `m/<region>.html`: every region's newest build, with its picture, "How this view was made"
  (the same text as the explorer's tab, from `src/story.ts`), "Explore this map" (the lasting
  route `#<region>` or `#<region>:<year>`) and, while it is on sale, "Buy a print". A dated
  series of more than one year gets a series page there instead, with every year, and
  `m/<region>-<year>.html` for each year, linked to each other.
- `sitemap.xml`: `index.html` and every one of those pages, with the date of the build or of
  the page's last commit. Written only when the site URL is known (sitemaps need absolute URLs).

Each page has its own title, description, canonical URL, link-preview tags, JSON-LD
(`Article` for content pages, `VisualArtwork` for maps, by Chris Busse), the explorer's colors
and type, and the site's Google Analytics when `analytics.ga` is set. Shop links carry the
campaign tags the explorer adds when they are clicked, written in at build time:
`utm_source=isoscape-explorer&utm_medium=referral&utm_campaign=<page slug or region>`.

Map pages are named by region, not by build id, so a rebuild keeps their address; build ids
change with every build. The share pages in `s/` keep their addresses and their forwarding
(links already shared still open the explorer at the exact view), name the matching static
page as canonical, and link to it. `index.html` lists every static page in a folded
"Every map and page as a plain web page" at the foot of the front page, and without script shows
only that. Pages of regions or content pages that are gone are removed from `m/` and `p/`.

**Submitting the sitemap.** The site has its host to itself, so `robots.txt` at
https://isoscape.chrisbusse.com/robots.txt names the sitemap, and every page names it in its head
(`<link rel="sitemap" href="sitemap.xml">`). Search engines find it from there, but submitting
`https://isoscape.chrisbusse.com/sitemap.xml` once in
[Google Search Console](https://search.google.com/search-console) gets it read sooner (add the
domain or URL-prefix property `https://isoscape.chrisbusse.com/`, verify it, then Sitemaps → Add),
and in Bing Webmaster Tools if wanted. After that, each publish updates it.

### Publishing the site

The live site, https://isoscape.chrisbusse.com/, is a Cloudflare Pages project, `isoscape`, in
Chris's Cloudflare account. Pages builds nothing: it serves the root of this repo's `cloudflare`
branch, and deploys each push to it in a minute or two. A push to `cf-preview` deploys a preview at
`https://cf-preview.isoscape.pages.dev/` first. The DNS record is a CNAME, `isoscape` →
`isoscape.pages.dev`, at Network Solutions, where chrisbusse.com's DNS lives.

`cloudflare` is the built site: `index.html`, `p/`, `m/`, `s/`, `sitemap.xml`, `robots.txt`, and
`builds/`, the build folders the pages show (SVG, thumbnail, preview images, `meta.json`). Older
builds of a view stay, so share links to them keep working. The builds are not in `main`: `out/`
is ignored, and each machine's `out/builds/` holds only what was built there. The site's own
`builds/` is the record of what is live.

**Files over 25 MiB.** Pages serves nothing bigger, and the largest drawings are (Gwynn's Island
is 58 MB). Each such file lives in the R2 bucket `misfit-isoscape-maps` under the same path
(`builds/<id>/image.svg`), and is left out of the branch. The Pages Function in
`cloudflare/functions/` serves it from R2 (the project binds the bucket as `MAPS`), and
`_routes.json` sends only those paths to the function, so every other file stays a plain static
file. `tools/site/cloudflare.py <site>` writes `_routes.json`, `_headers`, `robots.txt` and the
function into a built site, and prints the paths that must be in R2. Upload a new one in the
Cloudflare dashboard (R2 → misfit-isoscape-maps → drag the `builds` folder holding it).

To publish, from an up-to-date `main` (`git pull`), with an up-to-date checkout of `cloudflare`
beside it (here `../isoscape-site`):

1. Copy any new build folders the change needs from `out/builds/` into
   `../isoscape-site/builds/`. A change to pages or `isoscape.config.json` needs none.
2. `node bin/isoscape.js explorer --out ../isoscape-site`. It lists the builds in the site's
   own `builds/`, and rewrites `index.html`, `p/`, `m/`, `s/` and `sitemap.xml` from this
   checkout's pages and config.
3. `python3 tools/site/cloudflare.py ../isoscape-site`. Put any file it lists that is not yet in
   R2 there, and keep it out of the commit (`git rm --cached` it).
4. Check it: `python3 tools/check/previews.py ../isoscape-site/` and
   `PLAYWRIGHT_CORE=<dir> node tools/check/browser.mjs ../isoscape-site/`, and look at what
   changed in a browser, desktop and phone-sized. For a bigger change, push to `cf-preview`
   first and look there.
5. In `../isoscape-site`, `git status` should show only what the change meant to touch.
   Commit ("Explorer: <what changed>") and push `cloudflare`. Then run
   `python3 tools/check/previews.py https://isoscape.chrisbusse.com/` once it is live.

**The old address.** Until November 25, 2026 the site was GitHub Pages at
https://busse.github.io/isoscape/ (the `gh-pages` branch). That branch now holds forwarding
pages, written by `tools/site/forward.py`: each sends its visitor to the same path on the new
domain, keeping the `#route`, and keeps its link-preview tags so links shared before the move
still show their card. Its pictures and build files stay where they were, for the same reason.
Rerun `forward.py` after a publish that adds pages, so a new page's old address forwards too.

`tools/site.py <dest>` assembles a site from scratch: it copies the newest build of every view
from `out/builds/` and moves every other build in `<dest>/builds/` out to
`<dest>/../_site_trash_<id>`. Run it only on a machine whose `out/builds/` holds every build
now live. Otherwise it drops views and old share links from the site, or rolls back a redraw.

### Adding a page

Pages are Markdown files in `pages/`, compiled into `out/index.html` whenever it is
written (after every build, or with `isoscape explorer`). To add one, create
`pages/<slug>.md`:

```markdown
---
title: Reading the contours
order: 30
summary: One line, shown as the nav link's tooltip.
---

# Reading the contours

Text, **emphasis**, `code`, lists, tables, fenced code and block quotes.
Link a section of this page as [rapids](#rapids), another page as [About](about.md),
or a section of it as [data](about.md#data). Images beside the page are inlined (unless the
page sets `images: link`, below):
![The pipeline](pipeline.svg)
```

- `social` (optional) names a 1200×630 PNG or JPEG beside the page for its link preview; it
  is copied to `out/s/page-<slug>.jpg` (or `.png`). Without it, a page previews with the
  site's flagship view. `world-landmarks-social.jpg` is one, made from the five maps. Make it
  the drawing, not the whole sheet: at the size a preview shows, a sheet's text cannot be
  read. A set's (`tools/sets/set.py`) is its big map whole, and a cutaway's
  (`tools/cutaway/sheet.py --page`) is the isometric cut alone.
- `title` is the nav label (default: the first `#` heading). `order` sorts the nav, lowest
  first (default 100); the shipped pages use 10 and 90. `slug` overrides the file name.
- `unlisted: true` keeps a page out of the nav, the static pages' footers, the front page's
  plain list and the sitemap, and asks search engines not to index `p/<slug>.html` (`noindex`).
  It still opens at its address (`#/<slug>`, `p/<slug>.html`, `s/page-<slug>.html`). Use it
  for a page someone has to read before it goes out, and delete the line to publish it.
- `shop: false` shows no shop link while the page is open: the explorer hides its "Shop prints"
  link and the phone bar's button, and the page's static and share pages carry no shop link,
  shop button or print link. The story pages (`jackson-ward`, `redlining`) use it.
- `images: link` links the page's images in the explorer as their copies in `p/` (which every
  explorer build writes beside `index.html`), in place of inlining them, so a picture-heavy
  page does not add its images to the `index.html` every visitor loads. The story pages use it.
- `pdf: true` offers the page as two PDFs: a line under the deck and another at the end of the
  page read "Read this as a PDF: phone edition, large-screen edition", in the explorer and in
  `p/<slug>.html` (not the share page). They link `p/<slug>-phone.pdf` and `p/<slug>-large.pdf`,
  which `tools/pdf/story_pdf.py` makes (see "Story PDFs"); `isoscape explorer` warns when a page
  asks for them and they are missing from `<out>/p/`. For a story, set it in
  `tools/stories/<story>/story.md` and rerun `page.py`.
- A page with three figures or more opens with a **figure index** under its deck (and its PDF
  line): a scrolling strip of every figure's thumbnail, numbered, each opening that figure in the
  lightbox, and "All N figures", which opens the lightbox's grid. The script fills it from the
  page's own figures (so inlined pictures are not repeated in the HTML); without script it stays
  hidden. `figureIndex: false` leaves it out; `figureIndex: true` adds it to a page with fewer.
- `series: <region>` makes the page a dated series' own page (`src/through-time.ts`), the front
  door for visitors that the build viewer is not. The explorer widens the page and puts the
  series' view before its first `##` heading: one year at a time, from the builds' light
  `preview.jpg` pictures (never the SVGs, so a year switches at once; the years either side are
  fetched ahead), with the year large and its epoch's title and note from the build; previous
  and next buttons named with their years; a timeline with every year spaced by the time between
  them, to click or drag along; and "Compare two years", with "Earlier year" and "Later year"
  pickers of the series' years only, the earlier always on the left and both sides and the
  divider (`src/compare.ts`) labelled with their years. The + and − buttons, a double-click or
  a pinch zoom it; zoomed in, a drag pans. The route holds the state, so a link can name it:
  `#/<slug>/<year>` or `#/<slug>/<earlier>..<later>` (a heading id there still opens its
  section), and "Copy link to this view" copies the page's share page with that fragment.
  Links in the page written `[…](#/<slug>/1865..1870)` jump the view there. While any year of the
  series is in the shop's `onSale`, a quiet line at the foot links the shop's front page. In
  the viewer, a build of the series links to the page ("Compare years on the series page →",
  in the info bar and after the year chips), and so do its `m/` pages ("Compare the years").
  `p/<slug>.html` lists the series' years there instead, each a link to its `m/` page, and
  sends its jump links into the explorer. `pages/downtown-through-time.md` is Richmond's.
- `schema: FAQPage` gives the static page `FAQPage` JSON-LD in place of `Article`. Each heading
  that ends in a question mark is a question, and the text under it, up to the next heading, is
  its answer (`faqEntries` in `src/static-pages.ts`).
- Section ids follow GitHub's rule (lower case, punctuation dropped, spaces to hyphens), and
  links are written as they would be for GitHub, so the files read the same on GitHub as in
  the explorer.
- Images must be `.svg`, `.png`, `.jpg` or `.webp` files in `pages/` itself, and are
  embedded as data URIs so the explorer stays one file. An SVG can follow light and dark
  mode with a `prefers-color-scheme` media query, as `pipeline.svg` does.
  `pipeline.svg` and the FAQ's diagrams (`faq-*.svg`) are written by
  `node tools/diagrams/faq.ts`, with every color from `src/palette.ts`. Edit the script and run
  it again. `npm test` fails when a file in `pages/` differs from what the script writes.
- `deck` (optional) is one sentence set under the page's title in larger, dimmer type: what the
  reader will see.
- **Numbered figures** are opt-in. A picture in a fenced block becomes a figure, numbered
  "Fig. 1.", "Fig. 2." … in page order, with everything after the picture as its caption in
  small type on a light ground (a table keyed to the picture goes inside, so it stays with it):

  ```markdown
  ::: figure wide
  ![Alt text: what the picture shows](jackson-ward-state-1952.webp)

  Short caption. *How this was made:* the method, with [links](#the-tracing).
  :::
  ```

  `wide` lets the picture run past the text column where the window allows (over the margin
  and the explorer's contents list). Figures get ids `fig-1`, `fig-2` …, so `[Fig. 3](#fig-3)`
  links one. On a page with figures, clicking a picture opens a lightbox (`src/lightbox.ts`):
  the picture fitted to the window with its caption, previous and next (arrow keys), a counter,
  **Full size** (Z, or click the picture) to see it at its own size and pan by dragging,
  **All figures** (G) for a grid of every figure on the page, Esc to close. It works by
  keyboard alone, keeps focus inside while open, and takes the explorer's shortcut keys until
  it closes. Where a larger copy sits beside the picture as `<name>-large.<ext>`, the lightbox
  shows that; it is linked, not inlined, from `p/`, so it costs nothing until opened (the
  Jackson Ward views have 3,200 px copies, written by `views.py`). Pages without the block
  render as before. GitHub shows the `:::` lines as text.
- **Compare figures** are opt-in too: a slider between two pictures of the same frame, numbered
  with the other figures and taking the same classes. Each picture's line ends with its label;
  the first picture is on the left of the divider:

  ```markdown
  ::: compare wide
  ![Alt text for the left picture](jackson-ward-state-1952.webp) 1952
  ![Alt text for the right picture](jackson-ward-state-2026.webp) today

  Short caption.
  :::
  ```

  The two pictures must be the same size and drawn from the same frame (nothing scales one to
  fit the other; `views.py` renders the Jackson Ward years in one shared viewBox for this).
  Press or drag anywhere on the pictures to move the divider. A finger moves it by dragging
  sideways or by a tap; a vertical swipe that starts on the pictures scrolls the page and leaves
  the divider where it was, and the page itself never pans sideways (`touch-action: pan-y`). On a
  touch screen the line takes touches 22 px either side, and the expand button is 44 px. The divider is a focusable slider (`role="slider"`, with `aria-valuenow` and a
  text naming both sides): ← and → move it 2%, with Shift or PageUp/PageDown 10%, Home and End
  to the edges. Its tab shows the two labels, one each side of the line, and slides along the
  line near either edge so it stays whole inside the picture. The expand button (⤢)
  opens the same slider large in the lightbox, with each picture's `-large` copy and the divider
  where it was; there the arrow keys move the divider while it has focus and step figures
  otherwise, and **Full size** is hidden. In the grid it is one figure, shown by its first
  picture. Without script it shows the two halves at 50% and the expand button links to the
  first picture's larger copy. The slider shares the viewer's divider (`src/compare.ts`):
  the same moves and the same look. Only pages with the block get its styles and script on
  `p/`. Anything but two pictures makes a plain figure.
- Raster images carry their width and height, so the page holds its layout while they load.
- On a phone nothing in a page is wider than the screen: long words, bare URLs and inline code
  wrap inside the text column, a table scrolls sideways inside its own wrapper (its cells keep
  whole words), and a code block scrolls inside its own box. Wide figures shrink to the column.
  As a guard, on a phone the explorer's reading view and front page (`#page`, `#home`) and the
  static pages' column (`.wrap`) clip anything wider rather than scroll sideways. On a phone the
  lightbox's buttons are at least 44 px, and previous and next sit above the caption.
- The converter (`src/markdown.ts`) escapes all text and drops raw HTML and unsafe link
  schemes. Files starting with `_` (drafts) and `README.md` are skipped.
- `npm test` checks that every in-page link in `pages/` lands on a real section, and that the
  sections the "How this view was made" tab links to exist in `how-its-made.md`. If you
  rename a heading there, update `makeStory` in `src/story.ts` too.

```sh
node bin/isoscape.js build richmond-downtown-topo --note "lighter foam"   # say what you tried
node bin/isoscape.js build richmond-downtown --no-archive                 # a throwaway build
node bin/isoscape.js backfill 2b8f86d richmond-downtown                   # an older commit's output
node bin/isoscape.js explorer                                             # just rewrite the page
```

`backfill` exports the commit's tree to a temporary directory, gives it this checkout's
cached data, runs its own CLI, and archives the result dated to the commit. That puts
outputs from before the archive existed in the explorer alongside new ones. Thumbnails use
`rsvg-convert` if installed, else ImageMagick, else a color swatch. `out/` is git-ignored:
the archive is local.

## Requirements

Node 22.18 or newer. No runtime dependencies and no build step: Node strips the TypeScript
types itself. `--png` shells out to `rsvg-convert` (`brew install librsvg`).

## Commands

| | |
|---|---|
| `isoscape regions` | list the region configs in `regions/` |
| `isoscape query <region>` | print the Overpass query a fetch would send |
| `isoscape fetch <region>` | download OSM data (`osm.json`) and elevation (`dem.bin.gz`) into `data/<region>/`; `--osm-only`, `--dem-only` |
| `isoscape info <region>` | the chosen bearing, feature counts, and where building heights came from |
| `isoscape locate <region> <lon,lat>...` | where places fall in the built picture, in SVG units (`--year` for a dated scene); the print tools use it to place markers and crops |
| `isoscape build <region>` | write `out/<region>.svg` and `out/<region>.html`, archive the build, refresh the explorer; `--year <yyyy>` for one scene of a dated region; `--flood <name>` for one of its floods (see Floods) |
| `isoscape series <region>` | build every year of a dated region, each as `<region>-<year>` |
| `isoscape explorer` | rewrite `out/index.html` from the archive |
| `isoscape backfill <commit> <region>` | build a region with an earlier commit's code and archive it |

`build` flags: `--palette <paper\|night>`, `--note "<text>"`, `--no-archive`, `--png`,
`--width <px>` (PNG width), `--out <dir>`.

Big regions are fetched in tiles. OSM comes in tiles of at most 1.6 km a side and elevation
in tiles of at most 1,500 px, because both services refuse or time out on large requests.
Every finished tile is cached under `data/<region>/osm-tiles/` or `dem-tiles/`, so an
interrupted `fetch` resumes where it stopped. `--budget <seconds>` stops it starting new
tiles after that long. A tile cache is named by its bounds, so a changed frame never reuses
the wrong tile. Overpass is often at capacity. `fetch` retries across four mirrors with
backoff, and checks that every answer parses (a timed-out transfer can arrive as HTTP 200
with a truncated body). If it still fails, run `isoscape query <region>`, paste the query into
[overpass-turbo](https://overpass-turbo.eu), export the raw JSON, and save it as
`data/<region>/osm.json`.

## How it works

```
regions/<name>.json ─► fetch ─► data/<name>/osm.json
                                     │
                    parseOsm (osm.ts): polygons, multipolygons, lines, in lon/lat
                                     │
         chooseBearing (scene.ts): snap the camera so the street grid sits on the diagonals
                                     │
     buildScene: ground polygons · road/rail ribbons · extruded buildings · bridge spans
                                     │
              paintOrder (order.ts): pairwise occlusion → topological sort
                                     │
                     renderSvg (render.ts) ─► out/<name>.svg, .html, .png
```

**The camera** (`view.ts`) is orthographic, tilted down, and always looks along +N′ ("view
north"). Ground across the frame is drawn at full `scale`. Ground into the frame is
foreshortened by `squash`, the sine of the tilt (0.5 is a 30° tilt). Height is drawn at the
cosine of the tilt. The frame is a rectangle in view meters, so it lands on screen as a plain
rectangle, which suits a panorama.

**Snap.** A camera facing due north sees most street grids at an odd angle. With `snap`, the
dominant orientation of the building edges is measured (length-weighted, folded mod 90°), and
the camera turns by up to 45° so that grid runs along the isometric diagonals. Downtown
Richmond snaps to a bearing of −8.7°.

**Buildings** (`extrude` in `scene.ts`) are prisms: a wall on every footprint edge that faces
the camera, painted far to near, then the roof. Courtyards (inner rings) work. Wall tone
follows the wall's normal, with light from the left. Heights come from OSM `height`, then
`building:levels`, then a guess from the building's type and size; `isoscape info` reports the
mix. OSM Simple 3D Buildings parts (`building:part`) replace their outline when present.

**Bridges.** OSM splits a bridge into many ways, so connected bridge ways (same layer and
kind) are chained first. Only ends that touch no other bridge way ramp down to the ground.
Deck height comes from a per-region rule matched on the name, else `bridgeDeck × layer`.
Each chain is cut into ~22 m spans so it can interleave with buildings in the paint order.
Piers drop every 38 m.

**Paint order** (`order.ts`). A single depth key is wrong as soon as a long warehouse sits
beside a small house. So order is decided pairwise, only between items whose screen boxes
overlap. If the footprints are separable, the one on the camera's side of the separating
line is in front. If they overlap, a part entirely above the other is in front. Otherwise
centroid depth decides. A topological sort turns those facts into one order, and the rare
cycle is broken by depth.

**Terrain** (`dem.ts`, `dem-sources.ts`, `rasters.ts`, `terrain.ts`). In the US, elevation
comes from USGS 3DEP, the National Map's seamless bare-earth model, which is 1 m lidar across
Richmond; elsewhere from the source the region names (see [Elevation sources](#elevation-sources)). `fetch` asks its
`exportImage` service for an uncompressed float GeoTIFF over the region. A minimal reader
parses it, and it is stored as gzipped int16 centimeters (about 4 MB for this slice). The
build resamples it onto a 5 m grid in view meters and blurs it lightly to lose the lidar
grit. Elevation above the frame's lowest point, times `terrain.exaggeration`, becomes scene
height. Buildings and bridge clearances add true meters on top, so the hills are
exaggerated but the towers are not.

**Elevation voids.** 3DEP sometimes fills a void with a large negative value: one patch near
Shockoe Bottom read −88 m. Samples below −5 m, plus a few pixels around them, are treated as
missing and filled from their neighbors.

**The river.** Lidar over mapped water is not the water: rocks, ledges and overlapped banks
stand above it. The surface at each water node is taken as a low percentile of the wet ground
within 30 m, then smoothed along the water. Anything a meter or more above that surface is
drawn as exposed rock, which gives the boulder fields. The water drapes on the surface, so
it lies level across the river and falls along it. **Rapids** are drawn where that surface
falls faster than `terrain.rapids` (m/m, 4 m per km by default) along the river's channel,
measured over a 200 m reach: white strokes across the current, as thick as the fall. OSM
weirs are drawn as white crests. Rocks and rapids are only read on rivers (not lakes, basins
or the sea), at least two cells (10 m) from shore, and never on ground painted over the
water. **The shoreline follows the
lidar, not OSM's outline:** near-shore "water" standing more than a meter above the river is
given back to the land at its own height. The water's edge is then traced through the
corrected water grid (marching squares over a lightly smoothed mask) and drawn at the
river's surface. Where an outline overlaps a steep bank, this gives a bank sloping into the
water rather than water climbing the bank. Flat scenes still use OSM's outline.

**Ground with relief paints in strips.** A height field hides itself: a bank falling away from
the camera covers the water behind it. So the ground is painted in 10 m strips across the
frame, far to near. Each strip drapes everything on it over the terrain: bare ground, parks,
water, islands, roads, rail, hillshade (lit from the left and slightly toward the camera),
contours (2 m, heavier every 10 m) and rapids. Each building or bridge paints straight after
the strip holding its near edge, so a hill in front of it covers it and ground behind it
does not. Buildings sit on the lowest ground under their footprint, so on a slope the
downhill wall shows full height. Bridge decks are a taut line over whatever they cross:
the upper hull of the ground plus clearance, ramping down only at ends that meet the ground.
Piers drop to the real ground or water. The slab's front face is a true cross-section of
the valley, with water where the cut crosses the river. A region without `terrain` gets the
same pipeline on a flat plate.

## Region config

```jsonc
{
  "title": "Richmond, VA — Tredegar to the Mayo Bridge",
  "center": [-77.4400, 37.5338],  // lon, lat
  "width": 1700,                  // meters across the frame
  "depth": 950,                   // meters into the frame
  "bearing": 0,                   // direction the camera faces; 0 = north is up
  "snap": true,                   // turn ≤45° to put the street grid on the diagonals
  "scale": 2.4,                   // px per meter across the frame
  "squash": 0.5,                  // sine of the tilt
  "exaggeration": 1.0,            // vertical exaggeration
  "slab": 16,                     // ground slab thickness, meters
  "palette": "paper",             // paper | night | winter
  "bridgeDeck": 7,                // default deck height per OSM layer
  "bridges": [{ "match": "Manchester", "deck": 24 }],  // + "pierSpacing": meters (default 38; long for suspension bridges)
  "minBuildingArea": 12,          // m²
  "dots": "all",                  // all | roof | none
  "data": "richmond-downtown",    // optional: share another region's cached data
  "terrain": {                    // optional: relief from data/<region>/dem.bin.gz
    "exaggeration": 2.5,          // vertical exaggeration of the ground only
    "cell": 5,                    // grid spacing, meters
    "contour": 2,                 // contour interval, meters (0 for none)
    "majorEvery": 5,              // every 5th contour heavier
    "rapids": 0.004,              // river fall along its channel (m/m over 200 m) that reads as rapids
    "demResolution": 1,           // meters per pixel to fetch (default 1, or the source's own spacing)
    "source": "3dep",             // where the heights come from; see Elevation sources
    "fillFrom": "copernicus"      // optional: a second source for gaps (a national model stops at the border)
  }
}
```

The fetch covers the frame's circumscribed circle, so a snapped camera never looks past the
data.

## Elevation sources

`terrain.source` picks where the heights come from. Every source ends as the same cached grid,
so nothing after `fetch` changes. `isoscape sources` prints them all, with credits and
licenses; the maps, the explorer and the prints credit whichever one a region used.

| `source` | Covers | Data | Detail |
|---|---|---|---|
| `3dep` (default) | United States | USGS 3D Elevation Program, bare earth | 1 m lidar where flown |
| `ign` | France | IGN RGE ALTI®, bare earth | 1 m |
| `swisstopo` | Switzerland, Liechtenstein | swissALTI3D, bare earth (1 km squares, Swiss grid) | 2 m |
| `gsi` | Japan | GSI elevation tiles, bare earth | 5 m lidar, else 10 m |
| `copernicus` | The whole world | Copernicus DEM GLO-30, a *surface* model (trees and roofs included) | 30 m |
| `terrain-tiles` | The whole world | Mapzen/Tilezen Terrain Tiles on AWS, a mosaic of open models | 1–30 m, by country |

All of them allow commercial use with credit. [Landmarks around the
world](pages/world-landmarks.md) has one map for each, and explains how they are read.

## Extra sources

OSM and 3DEP are always used. A region can ask for more where OSM is thin, which is usually
in the countryside:

```jsonc
"sources": { "buildings": ["osm", "microsoft"], "landcover": "nlcd" }
```

- `"microsoft"` adds [Microsoft's Global ML Building
  Footprints](https://github.com/microsoft/GlobalMLBuildingFootprints) (ODbL) where OSM has no
  building, with the model's height where it gave one.
- `"nlcd"` draws woods, wetlands, fields and crops from the [National Land Cover
  Database](https://www.mrlc.gov/) (NLCD 2021, 30 m, public domain), under OSM's own land use.

`fetch` gets them along with everything else; `fetch <region> --extras-only` gets just these.
The sea (drawn from the coastline) and still water get no rocks or rapids. For a tidal river
mapped as a river, set `terrain.rocks: false` and `terrain.rapids: 0`: river logic has nothing
to find there.

## Time

A region with a `time` section is drawn as a series of years:

```jsonc
"time": {
  "history": "history/richmond-downtown.json",
  "yearBuilt": { "url": "https://…/Year_of_Construction/FeatureServer/0", "field": "Year_Built" }
}
```

`fetch <region> --extras-only` pages the assessor's year-built parcels into
`data/<region>/yearbuilt.json`. The history file lists the series' `epochs` (year, title,
note), its curated `features` (a filled basin, a burned district, lost landmarks, a buried
creek, the town plan), the era `rules` that date roads, rail and water, and curated `dates`
for particular buildings. Every item cites its sources. `isoscape series richmond-downtown-time`
builds all ten scenes from 1737 to today. In the explorer, a series reads in year order: the
year chips above the picture and the `[` `]` keys step through it, and Compare defaults to the
year before. For visitors, a series gets its own page (`series:` in a page's front matter, under
"Adding a page"): Richmond's is *Downtown Richmond, VA, through time*, `#/downtown-through-time`. The method and its limits are in the *How it's made* page, under "Time".

**Traced buildings.** `tools/sanborn/` turns Sanborn fire-insurance map sheets into dated
footprints of buildings since lost. It downloads the sheets from the Library of Congress,
fits each sheet to the ground from two or three street corners read off it, traces the
colored fills, and follows each building until a later map, a newer building or a highway
shows it gone. The steps are in *How it's made*, under "Time". The 1886, 1895, 1905, 1924–25 and
1950–52 editions are traced into `history/sanborn/`. The results are sketches: outlines and
heights are approximate, and some buildings are missing, misplaced or merged.

**Ground before later works.** A history file can put back ground a later work cut or filled
(`ground`: an outline, a method, the streets that crossed it, a `before` year, a note and
sources), for scenes of earlier years only. `membrane` rebuilds the ground inside from its rim
and its streets; `lower` takes down narrow banks such as ramp embankments. Jackson Ward
(`regions/jackson-ward.json`) puts back the Turnpike's trench before 1955. The method and its
error are in *How it's made*, under "Time".

**Pick-outs.** A switch in a history file can carry a `highlight` (`Highlight` in
`src/history.ts`), drawn only by builds that name it with `--with`: buildings whose center falls
in a polygon of a GeoJSON file roofed in the palette's `mark` tones (the first polygon darker,
later ones lighter), the rest quiet, the outlines drawn on the ground, and, where asked, the
curated lost streets and some bridges' decks marked. Jackson Ward has two: `count` (the 1952
buildings in the highway's footprint) and `streets` (the stretches of street it took, and
today's bridges). A highlight can also take `ids`, a file of the traced ids a count counted in
each polygon (`tools/sanborn/jw/count.py` writes one), and then roofs exactly those, so the
picture and the count agree. Every other build is unchanged.

**Graded ground.** A switch can carry a `tint` (`Tint` in `src/history.ts`): polygons from a
GeoJSON file painted on the ground by one property's value (`values`, in the order of the
palette's `tint.tones`), strip by strip with the other ground cover, under water, streets and
rail. `legend` sets a key under the year caption; `roads` draws the listed OSM `highway` kinds in
`tint.road`. The redlining story (`history/richmond-1937.json`, written by
`tools/stories/redlining/history.py`) has `grades` and `built`. Its polygons are CC BY-NC and are
kept in `data/holc/`, outside git (see `tools/stories/redlining/sources.md`).

**Islands.** A switch can carry an `island` (`Island` in `src/history.ts`): the scene is cut
to one polygon and drawn alone on blank paper. The ground is painted strip by strip as always,
each strip clipped to the polygon's part of its band (densified and draped); the cut faces that
look toward the camera are drawn as a slab's sides down to a flat bottom `slab` meters below the
lowest ground inside, with the rim inked; standing things are kept when their center falls
inside, or, with `ids`, when a count listed them; the frame closes in on the island, and a
caption line says what its edge is. Jackson Ward has `island-paved` and `island-corridor`: only
what the Turnpike took, inside today's footprint (a stand-in for the 1958 right-of-way).

`regions/richmond-downtown-time.json` reuses the I-195 to Rocketts cache (`"data"`) for OSM
and elevation and keeps only its year-built parcels in its own `data/` folder. A build looks for
`yearbuilt.json` in the region's own folder first, then in the shared one, and stops with an
error if neither has it: without it nearly every building would be undated.

## Floods

A region can list floods and floodwalls, and `build --flood <name>` draws one over today's
city as `<region>-flood-<name>` (also `info --flood <name>` for its counts). It is a bathtub
fill on the 5 m height grid, not hydraulics, made for the series Richmond's floods over time,
published as the story page `pages/richmond-floods.md` (written by `tools/stories/richmond-floods/`). In a dated region, `build --year <yyyy> --flood <name>` draws the
flood on the city of that year, and the year heads the flood's caption.

```jsonc
"floodwalls": [
  { "name": "Richmond floodwall", "osm": "flood_wall", "top": 12.5, "maxGap": 60,   // OSM wall=flood_wall ways, chained
    "from": 1994, "sources": ["…"], "label": "Floodwall (1994)" },                  // absent before its year; labeled on the map
  { "name": "tie-in", "line": [[-77.4361, 37.5342], [-77.4364, 37.5349]], "top": 12.5 }
],
"floods": {
  "agnes": { "title": "…", "caption": "…", "level": 10.8, "walls": false },
  "sloped": { "profile": [[lon, lat, 11.6], [lon, lat, 10.6]] },     // falls along the river
  "rain": { "walls": true, "ponds": [{ "level": 8.9, "ring": [[lon, lat], …] }] },
  "bowl": { "ponds": [{ "level": 5.81, "from": [lon, lat], "ring": [[lon, lat], …] }] },  // only the pool connected to a low point
  "estimate": { "level": 11.6, "uncertainty": 0.9, "band": "beyond" },  // the range drawn as a pale band ("range": water at its low end)
  "gauged": { "level": 10.8, "gauges": [{ "at": [lon, lat], "name": "17th and Main" }] },  // staff gauges with the depth in feet
  "reports": { "soft": true, "gates": "open", "markers": [{ "n": "1", "at": [lon, lat], "key": "1  …" }],
               "notes": ["{floodAcres} acres …"] }   // a soft pool, numbered places, more caption lines
}
```

`gates` says whether a wall's openings (the gaps between OSM's pieces) are shut, so the wall
runs across them (the default, a river flood), or open: drawn as a dashed line and letting
water through. `{measure}` in a caption line becomes the build's own number for it (any of
`info`'s measures). A region's `floodStyles` picks its flood looks (below), and
`time.yearBuiltFrom` names another region whose data folder holds the year-built parcels.

Levels are meters in the elevation model's datum. `within` (a ring) limits the river's
flood; `walls` is true, false or a list of wall names. A region without `floods`, or a build
without `--flood`, is drawn exactly as before. `regions/richmond-floods.json` (and
`richmond-floods-x1.json`, the same with the terrain not exaggerated) hold the test floods,
all at placeholder levels. The method, the drawing, the counts and what a bathtub fill gets
wrong are in *How it's made*, under "Floods". `--flood-style <names>` tries the looks in
`FLOOD_STYLES` (`palette.ts`: `silt`, `ripple`, `murk`, `pale-silt`, `silt-sheen`, `blue-silt`,
`grey-tan`, `ochre-wash`, `umber`, `green-brown`, `blue-grey`, `ochre`, `knockback` for the water;
`aquarium-50`, `aquarium-70`, `aquarium-85` (see-through water), `tide-mark`, and `xray`, `xray-fade`, `xray-heavy` (the wall under the water drawn over it); `wall-bold`, `wall-strong`, `wall-cased`,
`wall-cased-red` for the wall) without changing any palette.

**The series' first draft** (d1) is `regions/richmond-floods-d1.json`, written by
`tools/floods/make_region.py` from the checked levels (`levels.json` of the research), with one
flood per plate; `tools/floods/plates.sh` builds the plates, `tools/floods/counts.py` writes
`drafts/richmond-floods/counts.json` (each plate's level, range, city year and counts, and the
same level without the wall for a plate with it), and `tools/floods/coverage.ts` says where a
dated view's buildings come from, by area.

**The period city from evidence** (d2). The two area regions (`regions/richmond-floods-shockoe.json`,
`-manchester.json`) read `history/richmond-floods.json`, which extends the downtown history and
names an evidence layer, `history/evidence/richmond-floods.json`: presence calls (present, gone,
unclear) for every traced building whose end was assumed and every building of today with no
year built, from the 1974 USGS orthophoto map and the 1999, 2002, 2017 and 2021 orthophotos,
with Sanborn matches and the 1980 National Register survey as checks. `loadHistory` gives the
traced buildings their end from it (`evidenceEnd`, `END_BOUND`), the build dates today's
undated buildings from it (`applyEvidence`, `evidenceStart`, `START_BOUND`, `UNSEEN_BEFORE`),
and a building outside the span its evidence confirms is drawn in the region's unconfirmed look
(`unconfirmed-slate-both`, a flood style; `{periodUnconfirmed}` in a caption counts them). On a
flood plate, unconfirmed traced outbuildings far from the water are left out (`isOutbuilding`;
`{outbuildingsHidden}`), and a flood's dry twin names it with `twinOf` so both draw the same
buildings. A history
without `evidence` is drawn exactly as before. `tools/floods/period/` makes the layer: `fetch.py`
(the images, with URLs and checksums, cropped to `data/floods-period/`, outside git),
`register.py`, `inventory.ts`, `score.py`, `sanborn.py`, `sheets.py` and `panels.py` (the contact
sheets and block panels for the look), `looks.py` (the look's notes into calls), `nr1980.py`,
`evidence.py`; then `plates.sh`, `crops.py`, `coverage.ts --history`, `choices.ts` and `counts.py`
for the plates and their counts, and `unchanged.sh` to prove other views unchanged. Adopting it
series-wide would mean calls for the rest of downtown's assumed ends (839 assumed in `lost.geojson`, 405 of them in the Shockoe frame and called here; the rest
outside these frames) and a new edition of anything sold that shows a year after 1924 (the evidence also turns buildings last mapped in 1924 to unconfirmed).

**Strict occlusion.** A region with `"occlusion": "strict"` (the two flood areas) draws concave
buildings as convex pieces, masks each x-ray band against nearer items painted before it, orders
buildings overlapping by under 0.5 m as apart and leaves heavier overlaps unordered, and mitres the
floodwall's pieces with casings cut square to the screen (see *How it's made*, Floods).
`src/occlusion.ts` holds the geometry; `tools/floods/d3/occlusion.ts` lists every place a plate
paints something over a nearer item, and every building within 15 m of a wall (`STRICT=0` for the
same plate drawn without it).

**The working draft d3** of the two sets is made by `tools/floods/d3/`: `floods.py` writes the
plates' three caption lines and their dry twins into the area regions; `plates.sh` builds every
plate and twin; `boxes.json` lists the boxes (center, size, one-line note); `boxcounts.ts` counts
each box on each plate (depth at its center from the 2 m lidar, acres under water, buildings
shown and in water, confirmed and unconfirmed); `render_boxes.py` cuts the box pairs and the
across-floods strips from the plates' SVGs; `sheet.py` composes the 4:3 sheet of each area (a
composed layout built from `tools/sets/set.py`'s pieces, since the set menu frames boxes in a
ring and keys by names only); `pairs.py` makes the plate-and-twin pairs and the contact sheets.

**The final draft rc1** (`1.0.0-rc1`) adds, in the area regions, `"tracedCovered": 0.5`: a traced
footprint half or more under a building of the year is left out (`coveredShare` in `scene.ts`;
`{tracedCovered}` in a caption counts them). On every flood plate traced buildings now stand in
the water as today's do (walls from the surface, x-ray bands) and are counted with them
(`{floodShown}`, `{floodShownInWater}`, `{floodShownDepthMedianFt}`, `{floodShownDepthMaxFt}`);
piers standing in water get x-ray bands; a dry twin's wall label sits where its flood's does.
`tools/floods/rc1/`: `notes.py` writes `drafts/richmond-floods/notes.json`, every word the sheets
print with its sources (URL, or research file and page) and what an earlier draft said that the
research did not support; `sheet.py` composes one sheet per flood at print size (32 by 24 in at
300 dpi by default; `--no-boxes` for the 1771 estimate) from those notes, with the stage mark and
version, and prints the least type size in points; `covered.ts` lists the traced footprints
still partly under today's buildings; `which.ts` names what paints a point of a plate.
`tools/floods/d3/floods.py` takes the stage mark as an argument (`"FINAL DRAFT rc1"` by default).

**rc2** (`1.0.0-rc2`, after the independent inspection) adds three drawing rules, all inside a
flood build: a flood's `unknown` lines (`"unknown": { "lines": [[[lon, lat], …], …], "note": "…" }`)
make land the with-wall fill reaches only round a missing levee a cross-hatch, out of the flood and
its counts (`{floodUnknownAcres}`); a bridge deck piece below the water is drawn under it, faintly on
the surface; and the river, canal and basins are drawn in the flood look's channel color, with no
waterline across the river's own water. `tools/floods/d3/boxes.json` gains `lists`, a sheet's own
boxes (Gaston's; the with-wall sheets'), and `depthAt`/`depthName`, the named place a box's depth is
read at; `notes.json` gains `sheetNotes`, notes that differ by sheet. `tools/floods/d3/floods.py`
writes every plate's title and first caption line as well as its notes.

**rc3** (`1.0.0-rc3`, the third fix round, approved by the owner) adds a pond's `citySide`
(`"ponds": [{ …, "citySide": true }]`): the pool does not spread across a floodwall or the line of
its openings, so Gaston's rain pool stands only behind the wall. The sheet tool
(`tools/floods/rc1/sheet.py`) keeps a figure on the line of its unit and refuses a sheet where one
is split ("13.4 / ft"), records every laid-out line in the sheet's `.maps.json` (`lines`), moves a
wall label that would sit on the map's bottom edge clear of it, and draws the Gaston sheet's rain
panel (`rain` in `notes.json`: the hourly rain over the Shockoe Creek watershed from the rain
branch's `rain.json`, with the timed events).

`tools/floods/` holds dev tools for the series' analysis, not used by `build`: `export-dem.ts`
writes a window of the cached elevation as isoscape reads it, and `spill.py`, `sections.py`,
`outlet.py` and `charts.py` (numpy, scipy, matplotlib) run the spill-path test for Shockoe
Bottom on it (where a pool rising from the low point first reaches the James, under several
assumptions about the floodwall), with its cross-sections and charts.

## Cutaways

A region with a `cutaway` section opens a modeled building along a vertical plane: the half on
one side is lifted away, its ground floor left as a plan, and every cut is drawn solid in ink.

```jsonc
"cutaway": {
  "through": [-77.4658172, 37.5611118],  // a point on the plane
  "bearing": 40.8,                        // the compass direction it runs
  "remove": "right",                      // the side lifted away; stand the camera there
  "floor": 67.4, "keep": 1.5,             // on that side keep what stands up to 1.5 m over this floor (m above sea level)
  "parts": "bss-",                        // only modeled parts with this id prefix are cut
  "lift": ["^history:bss-canopy-2-south-cut:\\d+$"],  // items lifted away whole though not cut; OSM buildings ("^w236026091$"); modeled parts, still drawn in the flat section
  "outline": { "parts": ["bss-c-floor-"], "offset": 1.5 },  // dash the removed footprint
  "travelers": [{ "at": [-77.466035, 37.56091], "floor": 67.4, "facing": 1 }],  // figures to scale (1.75 m); no floor: on the ground
  "section": { "from": -62, "to": 104, "beyond": 35, "other": 3, "scale": 10, "earth": 5,
               "route": [[-60, 64.7], [50.5, 68.3]],   // the flat section and the traveler's path (waist height)
               "travelers": [{ "s": -40, "floor": 65.66, "facing": 1 }] }   // figures on the path
               // "squareEarth": true digs the earth square at the ends of what lies below the ground
}
```

The parts come from a history file (see "Time"): a part drawn only in whole views carries
`"only": "whole"` (a building's massing), one drawn only in cutaways `"only": "cutaway"` (its
walls, floors and rooms). A part may stand at an `elevation` and reach `upTo` another, revolve
(`"shape": "revolve"` with `levels`, for a dome or a shell), rise as a `stair`, and says how it
is known: `"confidence": "drawn"`, `"written"` or `"approximate"` (the default). Cut parts must
have convex footprints; a part that does not is cut on its convex hull.

`build` writes the cutaway, its flat section (`<name>-section.svg`) and, for each, where every
part is drawn (`*.anchors.json`). `tools/cutaway/sheet.py cutaways/<name>.json` lays them out
on a 32 x 24 in sheet with numbered callouts, the confidence key, sources and credits. How it
works, and what is approximate, is in *How it's made*, under "Cutaways".

```sh
node bin/isoscape.js build broad-street-station-cutaway --year 1943 --png
python3 tools/cutaway/sheet.py cutaways/broad-street-1943.json   # out/cutaways/
python3 tools/cutaway/sheet.py cutaways/broad-street-1943.json --print   # out/cutaways/print/
```

Other part shapes: `"shape": "frame"` with `members` (straight members, or convex plates, in
the vertical plane over the ring's first edge: a truss, a roof slope), `"inset"` with `levels`
(a hipped roof or a square dome, stepped in by distance), and `"track"` (ties and rails on a
deck). A rail line with an `elevation` stands its train on a deck and draws no ground track.
`lift` also lifts modeled parts whole, leaving their outline dashed. In the section,
`"hidden"` draws stairs behind a wall as their dashed outline and `"slice": {"parts": [...],
"depth": 1}` draws a roof only that far behind the plane. A sheet's `crossSection` (`region`,
`caption`) sets a second flat section beside the first, with callouts anchored to it by
`"cross"`; `marksNote` words the key's line about the wayfinding marks.

A callout's anchor in either drawing may say `"badge": [dx, dy]` (sheet units, 9,600 across):
the badge then stands that far off the part, with a leader to a dot on it, so it does not hide
what it names. `travelerKey` adds a line with the traveler's glyph to the key, and a group with
`"traveler": true` carries the glyph beside its heading. In the region, `cutaway.route`
(`points`: [lon, lat, elevation], at waist height, and a `weight`, the section's scale on the
sheet over the cutaway's) draws the traveler's way in the cutaway too, red and dashed as the
section draws it; `cutaway.order: "components"` breaks a cycle in the paint order at an item
that lies in one, rather than at the farthest item left.
A cutaway may trace a second way beside its route, `cutaway.pumped` (and `section.pumped` in
its section), in the palette's `pumped` blue: the water a works lifts, beside the water that
drives it. With `section.ribbon` both are drawn as water rather than dashes: a pale band (60%
opaque) under a thin line with arrowheads every 3 m, the route in the palette's `drive` teal
(never the route's red, which reads as warm water), each end tagged from `routeEnds` and
`pumpedEnds`. An inset with `water` draws its mains in the same blue. A sheet's `sections` (each `region`, `caption` and `as`, the key its callouts anchor
to) sets the flat sections along its foot in place of the region's own and `crossSection`; its
`inset` sets a small flat context map with a heading, a caption and `why`, a few short
paragraphs on the building's purpose (`tools/cutaway/context.py`, from a cached OpenStreetMap
extract).
`isoView` (`[x, y, w, h]` in the plate's own units) frames the plate closer, cutting what runs
past it at its edge; a wayfinding label with `label: [x, y]` (sheet units, its first baseline)
stands there, its leader leaving the nearest point of its box; `columnEnd` warns when the
column runs past that height, into the room the print's title block needs. A spec's `column`
tightens the column's spacing (sheet units: `head`, `callout`, `group`, `keyHead`, `keyRow`,
`traveler`, `notes`, `between`; the defaults, 170, 58, 36, 150, 92, 26, 40 and 68, are the
released sheets'); the Pump House sheet uses it to end its column by 6,520 and free the corner.
`blockMinPt` keeps the title block's taxonomy at that size or more on the 24 × 18 in print (see
"Plates"). `blockFace` (`[x0, y0, x1, y1]`, sheet units) is the area the block is placed in,
scaled to each print: a themed sheet's border rules run the sheet's width, so without it the
stamp finds no corner. The Byrd sheet gives the area inside its border, 174 to 9,426 across and
174 to 7,026 down (130, 130, 7,070, 5,270 pixels at 24 × 18). Without it the whole sheet is
searched, as for the released sheets, whose prints stay byte for byte as they were.

A spec may also set `theme` (`"holiday"`: accents from `SHEET_THEMES` in `src/palette.ts`, a
border with holly at the corners; margins only), `halo` (leaders drawn over a paper halo, for a
dark plate), `mapData: false` (no OpenStreetMap credit in the drawing's metadata, for a plate
drawn without its data), and `layout` (`isoHeight`, `isoAlign: "left"`, `bottom`, `sectionW`,
`key: {x, y, w}` to set the key in a block of its own, or `key: {column}` to set it under a
callout column, and `notes: {x, y, w}` to set the sources and notes beside the section, or under
the key when `y` is left out, with `cols`, `gap` and `px` to run them in columns at their own
size, or `notes: {px, flow}` to flow them through boxes of their own, `[x, y, w, bottom]` each in reading order, a `y` of null starting under the key). For a sheet with many callouts, `layout.iso` and `layout.sections` (`[x, y, w, h]`) set
the plate and the flat sections in boxes of their own, `layout.columns` (`[[x, w], ...]`) sets
the callouts in columns, each group in the one its `column` names (a group's `y` sets its heading's baseline, to line it up with the heading beside it; the column only moves down), and `layout.body` sets the
callout text's size. `drawingLabels` (`in`, `s`, `elevation`, `text`, `px`) names rooms inside a
flat section in small capitals. A callout may name a list of anchors in one drawing. A wayfinding label can stand `inside-left-above` or `inside-left-below` the place it
points to on the plate's left edge, or `below` the plate, and be nudged by `offset`.

`--print` makes the print files of the spec's `design` (its plate is in `catalog/plates.json`):
the sheet rasterized from the vector at 300 dpi, 32 × 24 in and 24 × 18 in, each with its title
block in the bottom-right corner below the callout column (`titleblock.stamp`, place
`corner`), named `<design>_<w>x<h>.jpg` and logged with their SHA-256 in `print/prints.json`.
A cutaway sheet has no canvas files: its title, credit line and column all lie within the
1.5 in a canvas mirrors round its sides. `--page` (after `--print`) writes its explorer page,
`pages/<page.slug>.md`, from the spec's `page` (`slug`, `title`, `order`, `summary`, `intro`,
`how` and `drafted`): the sheet, the plate and its kind, every callout
as text with how sure it is, the key, where the trains and streetcars went with their sources,
the sources and notes, and the note on how the page was drafted. The page names no shop; once
the sheet's prints sell, add `"<page.slug>": "<product URL>"` to `shop.onSale` and the explorer
puts a "Buy a print ↗" button on the page.

## Story PDFs

Any content page, a story page above all, can be had as two PDFs, made from the page's own
Markdown, so a rebuilt page gives a rebuilt PDF:

```sh
python3 tools/pdf/story_pdf.py <slug>                    # both editions, into out/pdf/
python3 tools/pdf/story_pdf.py <slug> --edition phone --out <site>/p --date 2026-11-22
python3 tools/pdf/look.py out/pdf/<slug>-phone.pdf --out out/pdf/look --sample 1,10 --phone-width 390
```

- **Phone edition** (`<slug>-phone.pdf`): pages of 270 × 480 pt (9:16), one to a screen when a
  phone's viewer fits the page's width. Body type 17 px on a 360 px page, which a 390 px wide
  phone shows at 18.4 px; captions and tables 15 px (16.3 px); 1.6 line spacing; about 38
  characters to a line; each contents entry at least 37 px tall (40 px on that phone).
- **Large-screen edition** (`<slug>-large.pdf`): US Letter, 0.75 in margins, for a tablet, a
  laptop or printing. One column of about 70 characters (15.5 px body); pictures wider than
  tall span the full 7 in, at up to 3,200 px from each picture's `-large` copy.

Both carry the whole page: a title page (title, deck, a picture, Chris Busse, the edition and
its date, the live address), a contents list with page numbers, every section, figure,
caption, table and source, and a closing "About this PDF" saying how it was made and where the
current version lives. Pages are numbered with a running title in the footer (and the live
address, in the large edition). The PDF is tagged, with an outline of the headings, the page's
alt text on every picture, real text in Inter (SIL Open Font License; `tools/pdf/fonts/`, made
by `tools/pdf/fonts.py`) and Libre Baskerville in the timelines, and document facts (title,
author, subject, keywords, language en-US).

How it works: `tools/pdf/print.ts` compiles the page with the site's own compiler and lays it out
for print with its own `@page` sizes and stylesheet; headless Chrome prints it (`--print-to-pdf`,
sandbox on, from `file://`, no server, no network); the contents' page numbers come from a first
printing; pikepdf writes the document facts. Pictures are saved as JPEG (4:4:4; quality 78 at up
to 1,440 px for the phone, 82 at up to 3,200 px for the large edition), because Chrome would
store a WebP without compression. It needs Node, Chrome or Chromium (`$CHROME`), Python 3 with
Pillow, pikepdf and pdfplumber, poppler-utils, and `rsvg-convert` for tall SVGs. It refuses a
PDF with a font outside the allowed list (Inter, Libre Baskerville), a Type 3 font, no tags, a
picture squeezed out of its proportions or running outside the text area (other than the
halves and pieces it cuts on purpose), body type at any size but the edition's (the sign of a
document shrunk to fit), or an instruction to a screen that no wording rule covers.

What it does to a page, the same for every story, so a new one needs no layout work:

- **Compare sliders** become their two pictures, one after the other, each under its own label
  ("1937", "Today"), with the caption after the second.
- **Links**: links within the page stay in the PDF (citations go to their entry in Sources);
  links to another page, the explorer or a map go to the live site; the lightbox is dropped and
  figures are simply large.
- **Wide pictures** on the phone: a picture 1.8 or more times as wide as tall is shown whole
  across the page, then as its left and right halves (each 55% of the width, so they overlap by
  10%), each across the page at 1.8 times the size. A picture that comes back later (in a compare
  figure) is shown whole. Nothing is turned sideways.
- **Tall pictures** (a timeline) are cut into pieces no taller than a page allows, at blank rows
  of the picture where there are any, labeled "Fig. N, continued".
- **Tables** of three or more columns on the phone become a stack: each row's first cell (with the
  second, when the first is only a number) in bold, then "Column: value" for the rest. In the
  large edition tables stay tables, their header repeated on each page.
- **Figures** keep the picture with the start of its caption. A figure that would fill most of a
  page may break after its picture, so a long caption runs on.
- **A paragraph that starts "Content note"** is kept on the same page as the start of the
  paragraph after it (the redlining page relies on this).
- Road numbers such as I-95 are never broken at the hyphen.
- **No picture is ever cropped.** Every picture is fitted whole (the title page's too); only the
  halves and pieces above show part of one, and then the whole is shown too. Nothing may be
  wider than the page: Chrome would shrink the whole document to fit it.
- **Wording for the screen.** A few phrases tell a web reader to work something a PDF does not
  have. The print build, and only the print build, rewords them from a short list in
  `tools/pdf/wording.ts`: in a compare figure "(left of the divider)" or "(left)" becomes "(first
  picture)", "(right)" becomes "(second picture)", and "drag the divider, or move it with the
  arrow keys." becomes "the two pictures follow, <first label> first, then <second label>."; a
  sentence that starts "Click any picture to open it large" (the lightbox and the figure grid) is
  dropped. A story can add its own rules, and phrases the check should pass, in
  `tools/stories/<story>/pdf.json` (`{"substitutions": [...], "allow": [...]}`). The tool prints
  every change it made, and fails if the page's text or alt text still has a word such as drag,
  click, tap, hover, press, swipe, scroll, zoom, arrow keys, lightbox, slider, divider or "All
  figures" that no rule covered.

What a page's author must do: nothing beyond writing the page as the site already asks. These
make a page print well: give every picture real alt text (the PDF carries it); put pictures in
`::: figure` or `::: compare` blocks with a caption; mark figures `wide` that should span the
page; give each picture a `-large` copy (3,200 px) where detail matters; keep a table keyed to a
picture inside its figure; and keep each SVG's text as text (the tool sets its fonts to the
embedded ones). Then look at every page (`look.py`) before publishing.

**Where the PDFs live.** They are not in git (each is 7 to 25 MB). They are built into the
site's `p/`, beside `p/<slug>.html`, and published with the rest of `gh-pages`; `isoscape
explorer` leaves them in place (it removes only `.html` files there). To publish a story's PDFs:

1. `python3 tools/pdf/story_pdf.py <slug> --out ../isoscape-site/p` (both editions; it prints
   pages, size and fonts, and exits 1 on a problem).
2. Look at them: `python3 tools/pdf/look.py ../isoscape-site/p/<slug>-phone.pdf --out /tmp/look`.
3. Set `pdf: true` in the page's front matter (for a story, in `tools/stories/<story>/story.md`,
   then rerun its `page.py`), commit, and run `node bin/isoscape.js explorer --out
   ../isoscape-site` as in "Publishing the site".
4. Rebuild the PDFs whenever the page changes, in the same publish.

## Making a set

A **set** is one big map framed by numbered boxes, each a close view of a place (or of the same
place in another year) with a title, a subtitle and a short sourced note, laid out like a menu.
One description makes every product: the framed set (32×24 in), the map alone (36×24), one
print per box (24×18), framed-canvas files for each, and a page in the explorer.
`sets/streetcars-1925.json` is the worked example: Richmond's streetcar lines in 1925 and
fourteen places they ran to.

1. **The map.** A region with a `time` section (see Time), its history file holding what the
   set is about: curated features, era rules, the series' epochs. Build it and look at it.
2. **The boxes.** A JSON list, inline or in a file, up to fourteen, numbered clockwise from the
   top left:
   ```jsonc
   { "n": 5, "id": "highland-park", "title": "Highland Park",
     "subtitle": "Highland Park line, over the Fifth Street viaduct",   // or "line"
     "at": [-77.42, 37.5765],      // lon, lat the box is centered on
     "year": 1925,                 // optional: draw this box from another year of the series
     "map_at": [-77.42, 37.577],   // optional: its place on the big map, if not `at` (the leader ends here)
     "ground": 1800,               // optional: meters across (menu 1,800, single print 2,100)
     "note": "About 50 words, written from the sources…",
     "sources": ["https://…", "https://…"] }
   ```
   Write each note from its sources, in the set's voice: the streetcar set invites you to ride
   ("Over the Fifth Street viaduct and round the loop…") and then says what became of the place.
   American spelling. A box with no source does not go in.
3. **The set file**, `sets/<name>.json`: `slug` (the print files' prefix), `title`, `subtitle`,
   `note` (what is approximate), `credit`, `ground_note` (for a dated set, that the ground is
   today's), `map` (`region`, `year`), `boxes`, an optional
   `key` (up to sixteen names in the title band, from a list in a JSON file, set as a plain list), optional `fine`
   (extra `build` flags for the single prints, e.g. `["--streetcar-scale", "1.5"]`), and `page`
   (`slug`, `title`, `summary`, `intro`, `how`, `noun`, and an optional `table`).
4. **Scenes**, where the region's data is cached: `python3 tools/sets/set.py <name> prepare`
   builds each year's SVG into `out/sets/<name>/scenes/` and writes `points.json`.
5. **Prints**, anywhere with `rsvg-convert`: `set.py <name> menu`, `map`, `boxes`, `canvas`
   (300 dpi into `out/sets/<name>/print/`; `--dpi 40` for a quick proof). Look at every one.
6. **The page**: `set.py <name> page` writes `pages/<page.slug>.md` and its two images from the
   menu print. Link it from a section of `isoscape.config.json` (`page`, `pageLabel`). The page
   names no shop: once the prints sell, add the page's slug and the region to `shop.onSale`
   with the collection's URL, and run `tools/release/products.py <store-dir>` for each print's
   own link; the explorer adds the shop buttons and the links.

## Roadmap

1. **Lidar heights.** About 40% of downtown heights are guesses. 3DEP's bare-earth model is
   in place; the first-return surface model minus it, sampled per footprint, gives real
   heights.
2. **Corridors.** A region shaped by a GeoJSON polygon instead of a rectangle: the river plus
   a ~300 m buffer on its north bank, clipped to the city line. That is the full
   west-to-east Richmond strip. It may also mean "unrolling" the river so distance along the
   centerline becomes screen x.
3. **Tiles.** Build once, then crop viewBoxes into tiles and rasterize a zoom pyramid for a
   web map. There are no seams to hide: one projection, one paint order.
4. **Levels of detail.** Drop dots and minor edges at low zoom.
5. **Authored landmark figures.** Override the Belle Isle footbridge under the Lee Bridge, the
   Potterfield bridge and the Triple Crossing with authored figures.
6. **Trees.** Scatter crowns over wooded areas and cemeteries.

## Data

Map data © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, available
under the Open Database License. The cached `data/*/osm.json` files carry that license, and
every rendered SVG and page carries the attribution. Elevation is from the
[USGS 3D Elevation Program](https://www.usgs.gov/3d-elevation-program), public domain, or,
outside the US, from the source each region names (see [Elevation sources](#elevation-sources));
`data/*/dem.bin.gz` is a resampled copy.

## Inspiration

Inspired by [Isometric SF](https://isometricsf.com), Justin Chavez's isometric pixel-art map
of San Francisco, and his write-up of
[how it was made](https://www.justinchavez.com/blog/isometric-sf-how/).

## Contact

isoscape is by Chris Busse: [fullbacklog.com](https://fullbacklog.com) (Substack),
[LinkedIn](https://linkedin.com/in/chrisbusse), and @busse on
[Threads](https://www.threads.net/@busse) and [Instagram](https://www.instagram.com/busse).

## Visual check

A change to shared drawing code can change every map. The visual check shows what it changed
before anything is published. `tools/check/views.json` lists the views it watches (the
regions behind the sold prints, with the year where a view is dated), the width to render each
at (about 300 dpi on its largest print, capped at 12,000 px) and two to four crops of each,
placed on steep terrain, open ground, dense buildings, bridges, the modeled landmarks and the
title lettering. Each crop says in its `why` what it watches.

- `python3 tools/check/visual.py approve [view...]`: build each view, render its crops and
  store them as the baseline in `tools/check/baseline/<view>/`, with `baseline.json` (the
  commit, the SVG's SHA-256, the build's warnings, the cached data files it read, the width
  and the boxes). The crops are 256-color PNGs, about 5 MB in all, and are committed.
- `npm run check:visual` (or `visual.py check [view...]`): build and render the same way and
  compare each crop with its baseline. It writes `out/check/index.html`, with baseline, new
  and a difference image for every crop, worst first, prints one line per view, and exits 1
  if any crop is out of tolerance. A view whose SVG is byte for byte the baseline's is
  "identical" and is not rendered; `--render` renders and compares it anyway (after updating
  `rsvg-convert` or Pillow). A view whose cached data is missing is skipped, not failed.

A pixel counts as changed when, after a 3×3 blur of both crops, a channel differs by more
than 8 levels, so lone antialiased pixels do not count. A crop passes with at most 0.02% of
its pixels changed and a mean blurred difference of at most 0.5 levels. In the difference
image, red is changed and amber differs by less than the threshold. A full check of the seven
views takes about 30 s when nothing changed and under 2 minutes when every view must be
rendered.

Run it before publishing any change to shared drawing code. Approve again only after a person
has looked at the report and accepted every change in it, and commit the new baseline with the
change. If the check reports that cached data or build warnings differ from the baseline's,
the pictures differ for that reason, not the code. Builds are deterministic, so the same
commit and data give the same SVG. The check needs Python 3 with Pillow and numpy, and
`rsvg-convert`. Its comparison has unit tests: `cd tools/check && python3 -m unittest`.

## Stages and the board

Every piece of work, from a first look at a subject to a print for sale, is at one stage and
moves on only through that stage's gate. The board, `catalog/pipeline.json`, says where each
piece is, what is on sale, and what it waits on. This scheme was agreed with Chris on
November 18, 2026, and applies from then on. Version numbers printed before that date stay as
they are.

### Stages of image work

Image work is prints, set boxes, set maps, set menus and cutaways.

| Stage | What it is | Number | Gate to the next stage |
|---|---|---|---|
| research (optional) | A brief on whether the subject can be drawn honestly, with the sources found and opened. No image. | none | Chris says draw it. |
| rough draft | A proof-size render to test the subject, the framing, and whether the data can carry it. No notes are needed, and there is no stamp. | none | Chris says it is worth pursuing. |
| working draft | The full composition at print size. Notes are written and sourced, and known faults are listed on the board. Iterate freely. | d1, d2, … | Chris approves the look: subject, framing and notes. |
| final draft | A release candidate. Facts are checked against sources that were opened. It gets one inspection against the checklist below, at most one fix round, and a targeted recheck of what changed. | rc1, rc2, … | Chris approves release. |
| final production | Stamped, uploaded and live, with its release record written and checked. | version 1, 2, … | None. Later changes are planned editions. |

A plate version, the number in the printed title block and in the store, is given only at
final production. Drafts never appear in the store, on the Changes pages, or in a title block.
A release candidate is stamped for inspection with the version it will have if released
(`stamp.py --asset 3.0.0-rc1 --out <dir>`). The block prints only `3`, and the file never goes
into the store.

### The acceptance bar at each stage

- **Rough draft:** the subject reads at proof size, the data covers the frame (no holes, no
  missing heights where they matter), and the subject sits clear of the edges.
- **Working draft:** the composition is at print size, every fact in the notes has a source,
  and every known fault is listed on the board. Faults are allowed if they are listed.
- **Final draft:** nothing a person would notice at arm's length; every fact on the print
  sourced; text legible; the plate block correct. Faults seen only up close go on the design's
  accepted-faults list on the board, with their pixel boxes, so later inspections do not report
  them again. If they matter, they are fixed in a planned edition.
- **Final production:** `record.py --release` has written the record, `check.py --rebuild`
  passes, the store's files match the record, and the product is live.
  A piece released but not for sale has an editorial record instead (see "Editorial pieces
  (not for sale)").

### The final-draft inspection

A final draft gets one inspection. Hand the inspector this list as it stands, with the design
key, its asset version (for example `3.0.0-rc1`), the commit, the print file's path, and its
board entry.

1. Open the print file at its largest size sold. First look at the whole sheet scaled to your
   screen, about 1,500 px across. That is arm's length: a framed print seen from about a
   meter (3 ft). Then go over it in tiles of about 1,200 px at 100%.
2. Open the sources. For every fact printed on the sheet (note, captions, labels, names, dates,
   heights, counts), open the source cited for it in the set, cutaway or print spec, and
   confirm it says that. A fact with no source, or a source that does not say it, is a
   finding.
3. At arm's length these count: a building, bridge or line floating, cut through, standing in
   water, or of the wrong era where it draws the eye; a label or badge that covers a subject or
   collides with another; text that is cut off, overlapping, misspelled or wrong; a subject
   named in the title or the note that is missing or unrecognizable; a seam, blank patch or
   stray mark visible on the whole-sheet view; color or line weight clearly off from the rest of
   its set.
4. Text: body text measures at least 6 pt at the smallest size sold. The title block's own
   small labels are a board-wide item (`all-prints-label-size`): do not report them.
5. The plate block: plate, version (the MAJOR of the asset version), collection › set › piece,
   year drawn, location, facing, and kind must match `python3 tools/release/plates.py info
   <design> --version <MAJOR>`.
6. Do not report anything in the design's `accepted_faults` on the board, anything in
   CLAUDE.md "Known limits", anything visible only above 100%, faults already listed in its
   `planned_edition`, or matters of subject and framing (Chris approved the look at working
   draft).
7. Grade each finding:
   - **A**: seen at arm's length. Blocks release.
   - **C**: a fact that is wrong or unsourced. Blocks release.
   - **B**: seen only up close. Goes on the accepted-faults list with its box, unless the one
     fix round fixes it at no risk.
8. Report a table with columns for grade, pixel box on the full print file (x0, y0, x1, y1),
   one line of description, and the crop's file name. Give a verdict: **pass** (no A or C
   findings) or **fix** (with the A and C findings listed).
9. After the fix round (rc2), recheck only the boxes and text that changed, not the whole
   sheet. Record the commit in the board's `last_inspected`.

### Round budget

A round is one pass of changes made in answer to a review or an inspection. The board's
`rounds` is the number of the current draft or candidate (`d4` is 4, `rc1` is 1).

- A third fix round at any stage needs Chris's say-so. For a working draft (or a rough draft's
  proofs), that is round 4. Record it in the entry's `budget_note`; `board.py check` fails
  without one.
- A final draft has one fix round (rc2). A second fix round (rc3) also needs his say-so, and
  usually means the piece goes back to working draft.

### After release: planned editions

Changes to published work are batched into planned editions. Each has a stated reason:
**factual correction**, **wall-visible fault** (seen at arm's length), or **improvement**. The
board's `planned_edition` holds the reason and the list of fixes queued. Its work then runs
through the stages again as the next edition's drafts: `4.0.0-d1`, then `4.0.0-rc1`. A piece
with a known factual error comes off sale until it is fixed (rule of November 16, 2026),
unless Chris decides otherwise for that piece.

### Asset versions

Inside the pipeline and the explorer, files and builds carry an asset version, `MAJOR.MINOR.PATCH`:

- **MAJOR** is the plate version, the edition. It is the only number the title block prints.
- **MINOR** is a revision of the art within an edition. It is possible only while the edition
  has no orders.
- **PATCH** is a re-stamp or re-export with identical art.
- **Drafts** are prereleases of the next edition: `-dN` for working drafts and `-rcN` for
  release candidates.

| Asset version | Meaning | Print file | Record |
|---|---|---|---|
| `1.0.0-d2` | second working draft of a new design | not in the store | none |
| `1.0.0-rc1` | its first release candidate | `--out` only | none |
| `1.0.0` | released as version 1 | `<design>-v1_<size>.jpg` | `v1.json` |
| `1.1.0` | corrected in place before anyone ordered it; the block still says 1 | `-v1.1_` | `v1.1.json`, kind `revision` |
| `1.1.1` | the same art re-stamped or re-exported | `-v1.1.1_` | `v1.1.1.json` |
| `2.0.0-rc1` | candidate for edition 2 (edition 1 has orders, so it is frozen) | `--out` only | none |
| `4.0.0-rc1` | candidate for a fourth edition of a design now at 3 | `--out` only | none |

Two cases on the board today: Main Street Station (BSS·07, `3.0.0`) will be corrected as
`3.1.0` if it has no orders, or as `4.0.0` if it has any. Scott's Addition is `1.0.0-rc1` as
BSS·16, or would be `3.0.0-rc1` as BSS·03.

`stamp.py --asset 3.1.0` writes `-v3.1` files and logs the asset version. The store catalog's
`asset_version` (default `<version>.0.0`) tells `record.py` which files to record.

### Frozen once sold: "no orders"

Once any order includes an edition, that edition is frozen, and the next change is a new
edition. While it has no orders, a live print may be replaced in place by a corrected file
(a MINOR revision), in the store and on the plate, without a new plate version.

"No orders" comes only from the store:

1. On the Mac, in the store's pipeline, `python3 orders.py counts` reads every order. It needs
   the Admin API scope `read_orders`, plus `read_all_orders` for orders older than 60 days. It
   writes `state/orders.json` with counts only: per design key, the number of orders that
   include any of its products. Cancelled and refunded orders count; test orders do not.
2. `python3 tools/release/board.py orders <store-dir>` copies those counts onto the board, with
   the date they were counted (`orders`, `orders_counted`).
3. Until then, `orders` is `"unknown"`, and unknown counts as sold.

`record.py` refuses a revision unless the board says `orders: 0`, counted within the last two
days. A revision of a design on sale also needs a one-line, dated entry on `pages/changes.md`
(and the store's Changes page) that names its plate and the revision, such as "BSS·07 … 3.1",
and says what was corrected. The record keeps the superseded files' hashes (`supersedes`), and
`check.py` confirms those files are still there, so nothing is lost.

### Stories

A story package is editorial first: a web story, and perhaps a book. Prints are not the goal.
Its stages are:

1. **research**: a brief, with every source opened. Gate: Chris says take it to an outline.
2. **outline**: Gate: Chris approves the outline.
3. **fact check**: every claim is checked against a source that was opened, and listed.
4. **outside review**: where the subject calls for it (slavery, redlining, displacement), by
   people with standing in it: historians, and the communities it is about. The owner may
   publish a story without it; the board records that decision, and the page states how it
   was made and never implies a review that did not happen.
5. **published**: Gate: Chris approves publication.

### Site changes

A change to the explorer or to the store's own pages (a layout fix, a new page feature) is a
`site` entry. Its stages are:

1. **in work**: built on a branch, with tests.
2. **owner test**: ready for Chris to try where it runs. A desktop change is tried from the
   local preview (`ISO-TEST/_preview/`) before anything is pushed. A change that can only be
   judged on a phone or the live site is pushed when he says so and tried there. The entry's
   `decision` lists what to check.
3. **live**: Gate: Chris says it works.

### The board

`catalog/pipeline.json` has one entry per design or piece of work. It is keyed by the store's
design key where there is one, and every plate in `catalog/plates.json` has an entry. Each entry
holds:

- `title`, `plate`, and `kind` (`print`, `set box`, `set map`, `set menu`, `cutaway`,
  `story`, `research`, `site` for a change to the explorer or the store's own pages, or `batch`
  for a change across many designs)
- `stage`, and `status` (`active`, `on hold`, `blocked` or `backlog`)
- `asset_version`, `published_version` (the latest release record), `live_version` (on sale
  now, or null), `on_sale`, and `orders`
- `rounds`, `waiting_on` (`owner`, `agent` or `nothing`), and `decision` (the decision needed,
  in one line)
- `accepted_faults` (one-line items, with a `box` of print pixels `[x0, y0, x1, y1]` where
  known), and `planned_edition` (`reason`, `fixes`)
- `last_inspected` (a commit), `branch`, `worktree`, and `links`
- private `notes`, and a `log` of stage changes

Commands:

- `python3 tools/release/board.py check` validates the board. Every plate has an entry, and
  each entry's plate matches `plates.json`. Published and live versions agree with the latest
  release record. A draft's asset version is a prerelease of the next edition (or a revision of
  an unsold one), its `-dN`/`-rcN` agrees with `rounds`, and the round budget holds.
- `python3 tools/release/board.py show [--md]` prints a plain table grouped by stage, with the
  "waiting on the owner" list first.
- `python3 tools/release/board.py set <key> field=value …` edits one entry, and `--new` adds
  one. Values are JSON where they parse; `field+=value` appends to a list (`accepted_faults+="what
  @ x0,y0,x1,y1"`); `planned_edition.reason=…` sets a field inside an object.
- `python3 tools/release/board.py page` writes `pages/board.md`, the explorer's unlisted
  "Production board" page. It never shows orders, notes, links, branches, worktrees, logs or
  commits.
- `python3 tools/release/board.py orders <store-dir>` takes the store's counts (see above).

Tests: `cd tools/release && python3 -m unittest test_board`.

### Moving a piece between stages

Each move is one `board.py set` after the gate is passed, and `check` keeps the fields
consistent. For example, after Chris approves a working draft:

```sh
python3 tools/release/board.py set <key> stage="final draft" asset_version=1.0.0-rc1 rounds=1 waiting_on=agent decision=null
```

At release, after stamping, uploading, `record.py --release` and `check.py --rebuild`:

```sh
python3 tools/release/board.py set <key> stage="final production" asset_version=1.0.0 published_version=1 live_version=1 on_sale=true rounds=0 waiting_on=nothing orders=0
```

Then write the Changes entry, run `board.py page`, and commit `releases/`,
`catalog/pipeline.json` and `pages/` together.

## Release records

Every design for sale (and every piece released without a sale: see "Editorial pieces" below)
has a record in `releases/<design>/v<N>.json`, so it can always be
revisited, remade, or changed with confidence. A record pins the isoscape commit, the recipe
(tool and arguments), every input by SHA-256 (regions, histories, traced Sanborn files, the set
or print spec, and each cached data file, with a frozen copy in `data/_releases/` that `fetch`
never overwrites), every scene SVG the print was cut from (frozen by hash: builds are
deterministic, so the same commit and data give the same bytes), every output with its
Printful file ID, and the Shopify products, mockups and explorer view. `releases/index.json`
lists them.

- `python3 tools/release/record.py <store-dir> [design...] --release`: write the record when a
  design is published or redrawn (a redrawn design is a new edition: see `pages/changes.md`; an
  unsold edition corrected in place is a `revision`, `v3.1.json`: see "Stages and the board").
- `python3 tools/release/check.py <store-dir> [--rebuild]`: verify every pinned file, and
  rebuild every scene from its commit and frozen data, byte for byte.
- `python3 tools/release/remake.py <design> [--compose <store-dir>]`: put a design's frozen
  scenes back where its recipe reads them, and remake the print.

A redraw (new art for a published design) is composed into a folder in the store, then
stamped as the next version, and recorded as kind `redraw`:

```sh
python3 tools/print/compose.py tools/print/spec.json out/builds <store>/print-files/drawn/<design>-v3 --only <design>
python3 tools/print/canvas.py <store>/print-files/drawn/<design>-v3/<design>_36x24.jpg <store>/print-files/drawn/<design>-v3/canvas 18x12 30x20 36x24
python3 tools/release/stamp.py <store> <design> --base print-files/drawn/<design>-v3   # before the catalog's version is raised
```

A set's print is redrawn the same way: `set.py <set> boxes <id>` and `set.py <set> canvas` (with
`--dir` to keep them apart from older prints), the unstamped box and its canvas files copied into
`<store>/print-files/<dir>/drawn/<design>-vN` and its `canvas/`, then `stamp.py --base`; the
record's scenes are then the set's scene SVGs.

A brand-new design (a new key, as Scott's Addition was) has no catalog entry for `stamp.py --base` to
read yet: add its entry first (in a scratch copy of the store if the real one must wait), with
`version` one below the first and `print`/`canvas` naming the unversioned files, then stamp.

`stamp.py --base` writes `<design>-v3_<size>.jpg` (and its canvas files) beside the current
version's, from the unstamped files in that folder; the record pins the new builds as its
scenes, freezes their data, and keeps the unstamped files as the stamp's base, so
`check.py --rebuild` both rebuilds the scenes and stamps the files again. Canvas files are the
print resized to each face with 1.5 in of mirrored wrap (`canvas.py`, as `set.py canvas`). A
record lists every print file of a catalog `prints` map (one file per size) and the design's
products: its merged product (`state/merged.json`) first, then any per-format ones.

A cutaway sheet is recorded as kind `cutaway` (`tools/cutaway/sheet.py --print`): its scenes
are the region's cutaway and flat section (`"output": "-section"`, which `check.py --rebuild`
compares against the build's `-section.svg`) and the composed sheet SVG, frozen but not rebuilt;
the block and every print file's SHA-256 come from `out/cutaways/print/prints.json`.

Designs published before records existed (November 15, 2026) were recorded afterwards: their
prints and scenes are frozen as sold, the landmarks' framing is recovered as an explicit window
(`tools/print/lm_params.json`, by `tools/release/landmark_params.py`, checked by eye), and
`check.py --rebuild` reports which of their scenes the current code still draws identically.
Frozen data and scenes are large and stay out of git; keep them backed up with the print files.

### Editorial pieces (not for sale)

A piece can reach final production without going on sale: a poster made for a story page, say,
with no plate, no title block and no store listing. It still gets a release record, so it can be
revisited and remade like any other, but the record is made from a spec in the repo instead of
the store's catalog: `releases/editorial/<design>.json` names the recipe (each step as a command,
with the outside data, Python modules and programs it needs, and which recorded file each output
should match), the inputs, the outputs, where the outside data lives, and where the piece is
shown. The record, `releases/<design>/v<N>.json`, has kind `editorial`, `for_sale: false` and no
`store` section. It pins the isoscape commit, every input and output by SHA-256 (the art, the same
art in other files, and anything made from it, such as a story page's pictures), the inspection
report, and the asset version. Data too large for git is named with where it is kept, and its
downloads' checksums are in the piece's `sources.md`.

```sh
python3 tools/release/record.py --editorial releases/editorial/<design>.json --release
python3 tools/release/check.py --editorial [<design>] [--rebuild] [--data ds=<folder>]
```

`check.py --editorial` reads no store: every pinned file must match its hash. With `--rebuild`, it
runs each step of the recipe in a scratch folder that holds only the pinned inputs and compares
what comes out with the record: identical bytes; for a PDF, identical but for its creation date,
else the same pixels when both are rasterized; for an image, the same pixels. A step whose data,
modules or programs are not here is not run: the check lists exactly what is missing and ends
INCOMPLETE rather than passing. What it found goes in the record's `reproduced`, with the outside
files' hashes once a step reproduces. A store check (`check.py <store>`) skips editorial records,
and `products.py` never lists them. On the board the piece is at final production with
`published_version` set, `on_sale` false and `live_version` null; `board.py check` refuses an
editorial record behind a piece on sale.

Putting the piece on sale later is the usual path: give it a plate, a store catalog entry and a
title block, and record it from the store in the usual way. The editorial record stays as its
history.

## Plates

Every design has a plate: a permanent catalog number, kept in `catalog/plates.json` with the
taxonomy it sits in (isoscape › collection › set › piece). A plate is the set's code, three or
four capital letters, and the piece's number in the set (`RVA-01`, `STC-02`, `BPPH-01`; `00` is
a set's framed sheet of boxes and `M` its map), printed with a middle dot (RVA·01). Codes were
three letters until November 18, 2026, when Chris asked for a four-letter one (BPPH); the
existing codes stay as they are. Numbers follow the order of first
release and are never reused; a redraw changes a design's version, never its plate.

Every print carries a title block (`tools/print/titleblock.py`): the cube and maker, the
collection › set › piece, the plate, the version, the year drawn, the point the view was drawn
around (decimal degrees) and the direction it faces. It sits in the bottom-right corner,
right-aligned with the art, or in the header of a set sheet whose foot is full.

A plate may also say what kind of piece it is, with an optional `"kind"` (`"Map"`,
`"Landmark"`, `"Building cutaway"`; up to 24 characters). The block then prints it as one line
under the maker, at 28 units (7.1 pt on a 24 in sheet), on the baseline of the lower row's values,
and the maker's two lines move up to make room. A plate with no kind prints nothing there, and
its block is the same, byte for byte, as before kinds existed. The Broad Street cutaway
(`BSS-15`) is the first with one. A cutaway's location and facing come from its own region
(the sheet spec in `cutaways/` names its `design`), not the set's map.

A long set name shrinks the taxonomy to fit its cell (Main Street's prints at about 5 pt on the
24 × 18). `titleblock.stamp(..., min_px=)` sets a floor: a taxonomy that would shrink below it
on one line goes on two, broken after a ›, as large as fits up to the full 24 units and never
under the floor, every field kept, with the top row's labels moved up to make room. Without
`min_px`, or when the line fits at that size, the block is byte for byte what it was, so the
released blocks stay as they are. A cutaway spec's `blockMinPt` turns it on (6 pt is 25 pixels
at 300 dpi); BPPH-01 is the first, its taxonomy 6.0 pt at 24 × 18 in and 7.0 pt at 32 × 24.

- `python3 tools/release/plates.py check <store-dir>`: every plate unique and well formed, and
  every design in the store has one, and every kind is a short line of text.
  `plates.py next <SET>` gives a new design its number. Tests: `cd tools/release && python3 -m
  unittest test_plates`.
- `python3 tools/release/plates.py list [--csv]`: the catalog as a text reference list.
- `python3 tools/release/stamp.py <store-dir> <design>...`: stamp the block onto a design's
  print and canvas files as its next version (logged in the store's `state/stamps.json`;
  `record.py` records it as kind `stamp`, and `check.py --rebuild` stamps it again byte for byte).

