#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.14.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (scripts/plate_cover.typ).
// The plate is the figure Hus takes from Gregory in chapter 2, "the dove is sold when the gift
// of the Holy Spirit is given for money": a merchant's balance, coins in one pan outweighing a
// dove in the other. An engraving made for this edition (card #276; two temple-court scenes
// tried first and rejected for their composition), hand-coloured by ChatGPT and that colour laid
// under the drawing's own lines (art/transfer.py), art/plate.jpg, widened by art/extend.py
// (art/plate-wide.jpg) so the scales sit between the title and the seal with room at each side.
// The Czech original and the English translation share the cover; each back quotes the line in
// its own language, and the English carries "Translated from the Czech" (cover-modern.typ).
#let ground = ((rgb("#FCF4E1"), 0%), (rgb("#F9EFDA"), 50%), (rgb("#F5E8D0"), 100%))

#let cover(
  edition: none,
  epigraph: [Protož holubice se prodává, když dar ducha sv. za peníze se dává.],
  epigraph-source: [O svatokupectví, kap. 2],
) = plate-cover(
  edition: edition,
  plate: read("art/plate-wide.jpg", encoding: none),
  plate-at: (dx: 0in, dy: -0.125in, width: 5.625in, height: 8.75in),
  ground: ground,
  front-ground: rgb("#FCF4E1"),
  seal: press-seal,
  title: [On Simony],
  subtitle: [O svatokupectví],
  author: [Jan Hus],
  spine-title: [On Simony],
  spine-author: [Hus],
  title-size: 40pt,
  title-y: 1.2in,
  pages: 130,
  ink: rgb("#2A2320"),
  accent: rgb("#3E5A3A"),
  epigraph: epigraph,
  epigraph-source: epigraph-source,
)

#cover()
