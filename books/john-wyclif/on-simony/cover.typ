#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.14.0": press-seal

// DRAFT cover: type only, until the editor chooses the book's own image (EDITION-RULES.md section 6,
// one round of options on a card). The Latin original and the English translation share it; the
// English carries the label "Translated from the Latin" (cover-modern.typ).
#let ground = ((rgb("#E9E1CF"), 0%), (rgb("#EFE7D6"), 50%), (rgb("#E6DCC6"), 100%))

#let cover(edition: none) = plate-cover(
  edition: edition,
  plate: none,
  ground: ground,
  front-ground: rgb("#EFE7D6"),
  seal: press-seal,
  title: [On Simony],
  subtitle: [Tractatus de Simonia],
  author: [John Wyclif],
  spine-title: [On Simony],
  spine-author: [Wyclif],
  title-size: 40pt,
  title-y: 2.4in,
  pages: 130,
  ink: rgb("#2A2320"),
  accent: rgb("#7A2E22"),
)

#cover()
