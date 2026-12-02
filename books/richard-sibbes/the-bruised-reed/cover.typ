#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (see scripts/plate_cover.typ),
// one picture across back, spine and front, as Keach's vineyard. The picture is the book's own
// title (Matt 12:20, Isa 42:3) in Sibbes's words: "not trees, but reeds; and not whole, but
// bruised reeds", and "the smoking flax, or wick ... a little light, and that weak ... mixed with
// smoke" (the first chapter). A bruised reed, cracked and bowed but not broken off, among
// standing reeds at a river's edge; beside it on a stone a plain clay saucer lamp, its wick
// barely alight and smoking. No figure, nothing in the sky. A ChatGPT engraving in the manner of
// the 1630s emblem books (the lamp redrawn from a pot to a saucer lamp), coloured and extended to
// the left, above and below by ChatGPT for the wrap (fgbooks-generated-art "Bruised Reed
// (coloured, wrap, extended)", 1448x1086), upscaled 2x into art/wrap.jpg (opaque: no
// transparency for Lulu). The title is stacked at the top right, the reeds rising toward it, "and
// Smoking Flax" over the lamp's smoke; the back quotes the book's text (the editor, 2026-12-01).
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself.
#let ink = rgb("#2E3B33")

#let cover(edition: none) = plate-cover(
  edition: edition,
  wrap-plate: read("art/wrap.jpg", encoding: none),
  ground: rgb("#DCE7F0"),
  title-y: 0.75in,
  title-align: right,
  title-size: 34pt,
  seal: press-seal,
  title: [The \ Bruised \ Reed],
  subtitle: [and Smoking Flax],
  author: [Richard Sibbes],
  spine-title: [The Bruised Reed],
  spine-author: [Sibbes],
  pages: 120,
  ink: ink,
  accent: rgb("#8A6A3A"),
  label: rgb("#C9A24E"),
  paper: ink,
  // the book's text as it heads the edition (chapters/typ): set to the edition's wording
  epigraph: [
    A bruised reed shall he not break, and smoking flax shall he not quench,
    till he send forth judgment into victory.
  ],
  epigraph-source: [Matthew 12:20],
)

#cover()
