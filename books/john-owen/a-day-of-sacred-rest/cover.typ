#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// PLACEHOLDER cover (stage 2, 2026-12-09): the plate design with no picture, on a plain dark
// ground, so the build can make the wrap and the ebook front. The book's own image and its colour
// come at stage 4 (the cover-design skill; EDITION-RULES 6).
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
  title: [A Day of],
  tail: [Sacred Rest],
  author: [John Owen],
  spine-title: [A Day of Sacred Rest],
  spine-author: [Owen],
  pages: 300,
  ink: ink,
  accent: gold,
  label: gold,
  paper: rgb("#1F2328"),
)

#cover()
