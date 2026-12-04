# Handoff: publish Richmond Underground and the figure index

From the research session (cloud, read-only clone) to the isoscape session that can push.
Written December 4, 2026, 07:30 ET. Chris's words, 07:29: "publish it". The research brief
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

## Confirm with Chris before pushing anything

Ask these first. None of the answers can be assumed from the research session:

1. **Scope.** Figure index only, the page too, or both? To `cf-preview` first (recommended),
   then `cloudflare`?
2. **Listed or unlisted.** The page's deck says "A review page for Chris; not for publication"
   and its About box says it is a research review. If it goes out as a public piece, those words,
   the "research review" title and the option-by-option "Seeing below the surface" section need
   rewriting. If it stays unlisted (reachable by link only), they can stay.
3. **The redaction pass has not happened.** Chris asked for total coverage on December 3 so he
   could redact before anything was final. Still on the page now, each flagged in
   `drafts/richmond-underground/research/for-chris.md`:
   - the coal-basin figure (`richmond-underground-coal-basin.webp`): the state's raw abandoned-mine
     points, many of them open shafts on private land (for-chris item 9 recommends the density
     grid instead);
   - the Hampton/McCloy tunnel as the City publishes it (item 8);
   - the Burial Ground for Negroes, the Shockoe Hill African Burying Ground, the East Marshall
     Street Well and Lumpkin's Jail (items 2 to 4: wording, outlines, whether they appear);
   - the Church Hill Tunnel, with men's remains presumed inside (item 5).
   An unlisted page is still public to anyone with the link. Do not push the page until Chris has
   decided these, or has said in so many words to publish it as it stands.
4. **Main.** The README's publish steps build from an up-to-date `main`. The brief said not to
   merge the research branch to main. Ask whether to merge `site/figure-index` (and, if the page
   goes, the page and its figures) to main, or to build the site from the branch.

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
   `cloudflare` when Chris says so. Then `previews.py https://isoscape.chrisbusse.com/`.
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
