# Figure index for articles: log

## 2026-12-04

- **07:08, Chris:** "I would like a new feature for articles: Very much toward the top (above the
  fold if possible), have an image gallery preview lightbox of all figures (a figure index?) in the
  article. There are so many words to get through otherwise before the reader discovers the
  engaging visuals."
- Built on `site/figure-index` with Claude. `src/pages.ts` puts an empty, hidden
  `<nav class="fig-index" data-figure-index>` under the deck (under the PDF line where there is
  one) on any page with three figures or more (`figureIndex: false` / `true` in front matter).
  `src/lightbox.ts` fills it in the browser from the page's own figures: a scrolling strip of
  numbered thumbnails, each opening its figure, and "All N figures", which opens the lightbox's
  existing grid (the `data-lightbox-grid` hook it already had, unused until now). A
  MutationObserver fills pages the explorer adds later. Built in the browser so pages that inline
  their pictures as data do not carry them twice.
- Checked in Chromium on the floods page (16 figures): static page, explorer route and a 390 px
  phone; a thumbnail opens its figure ("4 of 16"); "All 16 figures" opens the grid; no page
  errors. `npm test` passes, with a new test in test/pages.test.ts. Screenshots here.
- Effect on published pages once merged: every page with three figures or more gains the strip
  (floods, Jackson Ward, redlining, dollar stores, the tutorials, cutaway pages). That is the
  owner-test decision.

## December 4, 2026: live

- Chris asked for the figure index to be published. Merged to main and published with the Richmond Underground page (site commit 61e9a3e). Checked on the floods page at phone width (`published-floods-phone.jpg`): the strip and "All 16 figures" show under the deck. Board: `site-figure-index` is live.
