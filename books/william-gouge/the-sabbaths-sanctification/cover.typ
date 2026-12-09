#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// PLACEHOLDER cover (stage 2, 2026-12-08): the plate design with no picture, on a plain dark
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
  title-y: 0.85in,
  seal: press-seal,
  title: [The Sabbath’s],
  tail: [Sanctification],
  author: [William Gouge],
  spine-title: [The Sabbath’s Sanctification],
  spine-author: [Gouge],
  pages: 60,
  ink: ink,
  accent: gold,
  label: gold,
  paper: rgb("#1F2328"),
  epigraph: [
    The very life of piety is preserved by a due sanctification of the Lord’s day.
  ],
  epigraph-source: [The Sabbath’s Sanctification, To the Reader],
)

#cover()
