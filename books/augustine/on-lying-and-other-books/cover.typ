#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: a gardener with his spade beside a bed of lilies, etching by Jacques
// Callot, about 1625-1629, Rijksmuseum RP-P-OB-4921, public domain (source/SOURCES.md, Cover). In The Work of Monks Augustine answers monks who would not work with their hands
// because of the lilies of the field, which neither labor nor spin. art/fade.py takes it in one ink, without the plate number, and fades it into the paper on every side (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Multo mallem per singulos dies certis horis … aliquid manibus operari et ceteras horas habere ad legendum et orandum … liberas.
  ], epigraph-source: [De Opere Monachorum, 37], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([On Lying and Other Books], [on the Christian Life], [#text(size: 11pt, weight: "regular", font: "EB Garamond", style: "italic")[On Lying · Against Lying · The Work of Monks]], [#text(size: 11pt, weight: "regular", font: "EB Garamond", style: "italic")[On Patience · The Care of the Dead]],),
  title-size: 18pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 4.6in,
  plate-height: 3.45in,
  plate-dy: 2.6in,
  spine-title: [On Lying and Other Books],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
