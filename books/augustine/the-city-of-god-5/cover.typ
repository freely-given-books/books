#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: the new Jerusalem with its twelve gates and the Lamb in its midst: part of an
// engraving by Adriaen Collaert after Maarten de Vos, between 1570 and 1618, Rijksmuseum RP-P-1951-681, public domain (source/SOURCES.md, Cover).
// Augustine speaks of it in Book Twenty, chapter 17; the whole work leads to it.
// art/fade.py takes it in one ink and fades it into the paper on every side (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Ibi vacabimus et videbimus, videbimus et amabimus, amabimus et laudabimus. Ecce quod erit in fine sine fine.
  ], epigraph-source: [Liber XXII, caput 30], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([The City of God], [#text(size: 14pt, weight: "regular", font: "EB Garamond", style: "italic")[Volume V · Books Nineteen to Twenty-Two]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[The Ends of the Two Cities]],),
  title-size: 27pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 4.7in,
  plate-height: 2.75in,
  plate-dy: 3in,
  spine-title: [The City of God],
  spine-volume: [V],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
