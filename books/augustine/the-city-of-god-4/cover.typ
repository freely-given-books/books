#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: Noah’s ark upon the waters, and the dove with the olive branch: etching by
// Jacques Callot, 1625 to 1629, Rijksmuseum RP-P-OB-4945, public domain (source/SOURCES.md, Cover). In Book Fifteen, chapter 26, Augustine
// takes the ark as a figure of the city of God on pilgrimage in this world.
// art/fade.py takes it in one ink and fades it into the paper on every side (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    In hoc saeculo, in his diebus malis … inter persecutiones mundi et consolationes Dei peregrinando procurrit ecclesia.
  ], epigraph-source: [Liber XVIII, caput 51], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([The City of God], [#text(size: 14pt, weight: "regular", font: "EB Garamond", style: "italic")[Volume IV · Books Fifteen to Eighteen]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[The Two Cities through History]],),
  title-size: 27pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 4.5in,
  plate-height: 3.42in,
  plate-dy: 2.8in,
  spine-title: [The City of God],
  spine-volume: [IV],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
