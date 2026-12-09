#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// PLACEHOLDER cover (stage 2, 2026-12-08): the plate design with no picture, on a plain dark
// ground, so the build can make the wrap and the ebook front. The book's own image and its colour
// come at stage 4 (the cover-design skill; EDITION-RULES 6).
// Stage 4 proposal (2026-12-08): card #251 offers A the gates of Jerusalem darkening (Part III,
// Thesis 94), B a candle lit in a casement window at dusk (Part III, on Luke 23:54; recommended),
// C a plough laid by (Parts II and IV); mock-ups and prompts in work/theses-sabbaticae/cover/.
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself.
#let ink = rgb("#ECEAE4")
#let gold = rgb("#C9A86A")
#let ground = rgb("#2A2F36")

#let cover(edition: none) = plate-cover(
  edition: edition,
  ground: ground,
  trim-width: 5.5in,
  trim-height: 8.5in,
  seal: press-seal,
  title: [Theses],
  tail: [Sabbaticae],
  author: [Thomas Shepard],
  spine-title: [Theses Sabbaticae],
  spine-author: [Shepard],
  pages: 300,
  ink: ink,
  accent: gold,
  label: gold,
  paper: rgb("#1F2328"),
)

#cover()
