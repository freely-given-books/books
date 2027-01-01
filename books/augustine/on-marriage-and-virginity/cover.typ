#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: a field of grain under oaks, etching by Jacob van Ruisdael, 1648,
// Rijksmuseum RP-P-1958-69, public domain (source/SOURCES.md, Cover). In Holy Virginity, section 46, Augustine takes the seed that bears thirtyfold, sixtyfold and a
// hundredfold as a picture of the gifts of marriage, widowhood and virginity.
// art/fade.py takes it in one ink and fades it into the paper on every side (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Non ergo duo mala sunt conubium et fornicatio, quorum alterum peius, sed duo bona sunt conubium et continentia, quorum alterum est melius.
  ], epigraph-source: [De Bono Coniugali, 8], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([On Marriage], [and Virginity], [#text(size: 11pt, weight: "regular", font: "EB Garamond", style: "italic")[The Good of Marriage · Holy Virginity]], [#text(size: 11pt, weight: "regular", font: "EB Garamond", style: "italic")[The Good of Widowhood · On Continence]],),
  title-size: 20pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 4.75in,
  plate-height: 3.2in,
  plate-dy: 2.75in,
  spine-title: [On Marriage and Virginity],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
