#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (see
// scripts/plate_cover.typ): a framed picture on Keach's midnight navy, as God
// Glorified's and The Surest Way's. The picture is Keach's own figure, the vineyard
// of 1 Cor 9:7 ("Who planteth a vineyard, and eateth not of the fruit thereof?")
// read with Isa 5:1-2: "The plants are the Lord's, but he useth ministers' hands in
// the planting of them" (Part II). The ox of 1 Cor 9:9 was set aside by the editor
// (2026-11-29): a verse twisted today to defend simony. ChatGPT engraving
// (fgbooks-generated-art "Gospel Minister (vineyard)"), coloured by ChatGPT and that
// colour laid under the approved lines by art/transfer.py into art/plate.jpg.
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself.
#let ink = rgb("#F3EBD3")
#let gold = rgb("#C9A24E")
#let ground = rgb("#18213A")

// opaque: the ink mixed with the ground it sits on, not transparent (Lulu flattens
// transparency into image tiles: scripts/plate_cover.typ)
// edition: the Modern English edition's label (cover-modern.typ)
#let cover(edition: none) = plate-cover(
  edition: edition,
  ground: ground,
  // the picture in a frame of gold: the near vine, the basket and hook, the tower
  // on the hill; the Modern English label sits under the subtitle, so the picture
  // moves down to clear it
  art: box(width: 5.5in, height: 8.5in, place(dx: 0.75in, dy: if edition != none { 3.45in } else { 3.15in },
    block(width: 4.0in, height: 3.12in, clip: true, stroke: 0.6pt + gold,
      place(top + left, dy: -1.816in,
        image("art/plate.jpg", width: 4.0in, height: 6.0in))))),
  title-y: 0.85in,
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
  ink: ink,
  accent: gold,
  label: gold,
  paper: rgb("#121A2E"),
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
