#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (see
// scripts/plate_cover.typ), the picture across the whole wrap, as The Anatomy of Simon
// Magus has it (the editor, 2026-11-29). The picture is Keach's own figure, the vineyard
// of 1 Cor 9:7 ("Who planteth a vineyard, and eateth not of the fruit thereof?") read
// with Isa 5:1-2: "The plants are the Lord's, but he useth ministers' hands in the
// planting of them" (Part II). The ox of 1 Cor 9:9 was set aside by the editor: a verse
// twisted today to defend simony. ChatGPT engraving (fgbooks-generated-art "Gospel
// Minister (vineyard)"), coloured, then extended to the left for the wrap ("... (vineyard,
// wrap)"); art/wrap.sh warms its paper to cream and settles its foot into an earth band,
// where the seal sits (art/wrap.jpg). art/plate.jpg is the framed front-only version.
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself.
#let cream = rgb("#F3ECDA")
#let earth = rgb("#3A2B1F")
#let gold = rgb("#C9A24E")

// edition: the Modern English edition's label (cover-modern.typ)
#let cover(edition: none) = plate-cover(
  edition: edition,
  wrap-plate: read("art/wrap.jpg", encoding: none),
  // raised 0.3in so the earth band (and the seal in it) clears the hook and basket;
  // the earth shows below it
  wrap-dy: -0.3in,
  ground: earth,
  title-y: 0.7in,
  seal: press-seal,
  title: [The Gospel Minister’s],
  tail: [Maintenance Vindicated],
  subtitle: [
    Wherein a Regular Ministry in the Churches Is First Asserted, \
    and the Objections Against a Gospel Maintenance for Ministers Answered
  ],
  author: [Benjamin Keach],
  spine-title: [The Gospel Minister’s Maintenance Vindicated],
  spine-author: [Keach],
  title-size: 26pt,
  pages: 74,
  ink: earth,
  accent: rgb("#B08A3C"),
  label: gold,
  paper: earth,
  // the back quotes the edition it is on: the Classic as printed, the Modern in its
  // own wording (chapters/modern/chapter-02.typ), the editor 2026-11-29
  epigraph: if edition == none [
    The plants are the Lord’s, but he useth ministers’ hands in the planting of
    them; and none planteth a vineyard but in expectation of some fruit from thence.
  ] else [
    The plants are the Lord’s, but he uses ministers’ hands in planting them; and
    no one plants a vineyard except in expectation of some fruit from it.
  ],
  epigraph-source: [The Gospel Minister’s Maintenance Vindicated, Part II],
)

#cover()
