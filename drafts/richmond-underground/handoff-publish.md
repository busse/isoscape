# Handoff: publish Richmond Underground and the figure index

From the research session (cloud, read-only clone) to the isoscape session that can push.
Written December 4, 2026, 07:30 ET. Chris's words, 07:29: "publish it"; 07:34: no redaction now, unlisted but public. The research brief
(December 3) said "do not publish anything to the site"; this request from Chris replaces that
for this work. Everything else in the brief still holds.

## Where the work is

- Bundle on the Mac: `ISO-TEST/_xfer/richmond-underground.bundle` (from `main`, on
  `origin/main` as of December 4 morning). It holds two branches:
  - `research/richmond-underground`: the research, the story page and its figures. It includes
    a merge of `site/figure-index`.
  - `site/figure-index`: the site feature alone.
- Get them:
  ```
  git fetch origin
  git fetch <path>/ISO-TEST/_xfer/richmond-underground.bundle \
    research/richmond-underground:research/richmond-underground \
    site/figure-index:site/figure-index
  ```
  If `git bundle verify` complains about a missing commit, `git fetch origin` first.
- Preview of the built site (round 4):
  `ISO-TEST/_preview/richmond-underground-r4/p/richmond-underground.html`.
- Board: `research-richmond-underground` (research) and `site-figure-index` (site, stage
  "owner test"), in `catalog/pipeline.json` on the research branch.

## What there is to publish

1. **The figure index (site feature).** `src/pages.ts` puts a strip of numbered thumbnails and an
   "All N figures" button under a story page's deck; `src/lightbox.ts` fills it and opens the
   lightbox at a figure or the grid. On by default for pages with three or more figures;
   `figureIndex: true|false` in front matter overrides. README bullet and a test in
   `test/pages.test.ts`. Log and screenshots: `drafts/site-figure-index/`. It changes every
   existing story page with three or more figures (richmond-floods, jackson-ward, etc.).
2. **The story page** `pages/richmond-underground.md` and its `richmond-underground-*.webp`
   figures (14). Written by `tools/stories/richmond-underground/page.py` from
   `drafts/richmond-underground/research/`. Front matter: `unlisted: true`, `shop: false`,
   `images: link`. Unlisted keeps it out of the nav and sitemap but it opens at its address.

## Chris's decisions (December 4, 07:34)

- **Publish both** the figure index and the page.
- **No redaction at this phase.** The page goes out as it stands, sensitive items included
  (the raw coal-basin points, the Hampton/McCloy layer, the burial grounds, the East Marshall
  Street Well, Lumpkin's Jail, the Church Hill Tunnel). The flags in
  `drafts/richmond-underground/research/for-chris.md` stay for a later phase.
- **Unlisted but public.** Keep `unlisted: true`: no nav, no sitemap, `noindex`, but anyone with
  the link can open it. Do not remove the line and do not link the page from anywhere.
- Keep the page's wording as it is (its "research review" framing included) unless Chris asks
  otherwise.

## One thing to ask before merging

The README builds the site from an up-to-date `main`; the research brief said not to merge the
research branch to main. Ask Chris which he wants: merge `site/figure-index` and the research
branch (or only the page, its figures and the board entry) to main, or build the site from the
research branch without merging. Push `cf-preview` first either way.

## Publishing (README, "Publishing the site")

From an up-to-date checkout with `cloudflare` beside it (`../isoscape-site`):

1. `npm test` (311 tests passed on the research branch). The figure index touches page and
   lightbox code, not drawing code; run `npm run check:visual` anyway if in doubt.
2. No new build folders are needed: the page's figures are images in `pages/`, and the explorer
   copies them to `p/`.
3. `node bin/isoscape.js explorer --out ../isoscape-site`
4. `python3 tools/site/cloudflare.py ../isoscape-site`
5. `python3 tools/check/previews.py ../isoscape-site/` and the browser check; look at
   `p/richmond-underground.html` and `p/richmond-floods.html` (the figure index on a page that
   already had figures), desktop and phone width.
6. In `../isoscape-site`, `git status` should show only the intended changes. Push `cf-preview`
   first; look at `https://cf-preview.isoscape.pages.dev/p/richmond-underground.html`; then
   `cloudflare` once it looks right there. Then `previews.py https://isoscape.chrisbusse.com/`.
7. Rerun `tools/site/forward.py` if a new page was added (the old-address forwards).
8. Update the board (`tools/release/board.py`) and add a step to
   `drafts/richmond-underground/casestudy/log.md` (a new step, never over the last one) and to
   `drafts/site-figure-index/log.md`.

## Rules that still hold

- Do not touch the store.
- Nothing from the University of Richmond lab (CC BY-NC) and no City/VGIN 1999-2021 air photos
  in anything published. None are in the page or the repo.
- No photographs of people. None are on the page.
- Nothing that helps anyone get into a tunnel, vault, utility or secured building.
- Contact no one; no records requests.
- The page's numbers come from `features.json`; if text changes, rerun `page.py` rather than
  editing `pages/richmond-underground.md` by hand.
