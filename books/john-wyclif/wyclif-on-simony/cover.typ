#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.14.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (scripts/plate_cover.typ).
// The plate is Wyclif's own figure for the selling side of simony: Gehazi running after
// Naaman's chariot (2 Kgs 5:20-21), "from Gehazi ... the sin of selling is called gehazism"
// (chapter 1). An engraving made for this edition (card #276), printed in one ink, a deep
// red-brown, on parchment (art/plate.png, the paper cut away so the ground shows through).
// The Latin original and the English translation share the cover; each back quotes the
// passage in its own language, and the English carries "Translated from the Latin"
// (cover-modern.typ).
#let ground = ((rgb("#E9E1CF"), 0%), (rgb("#EFE7D6"), 50%), (rgb("#E6DCC6"), 100%))

#let cover(
  edition: none,
  epigraph: [
    Et ab ipso Symone mago dicta pestis emendi dicitur symonia, sicut a Gesi, de quo
    4 Regum cap. 5, pestis vendendi dicitur Gesia.
  ],
  epigraph-source: [De simonia, cap. 1],
) = plate-cover(
  edition: edition,
  plate: read("art/plate.png", encoding: none),
  plate-at: (dx: -0.165in, dy: -0.125in, width: 5.83in, height: 8.75in),
  ground: ground,
  front-ground: rgb("#EFE7D6"),
  seal: press-seal,
  title: [On Simony],
  subtitle: [Tractatus de Simonia],
  author: [John Wyclif],
  spine-title: [On Simony],
  spine-author: [Wyclif],
  title-size: 40pt,
  title-y: 1.2in,
  pages: 130,
  ink: rgb("#2A2320"),
  accent: rgb("#7A2E22"),
  epigraph: epigraph,
  epigraph-source: epigraph-source,
)

#cover()
