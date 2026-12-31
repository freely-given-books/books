#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: Adam and Eve after they were driven out of paradise, with their first child:
// engraving by Lucas van Leyden, 1510, Rijksmuseum RP-P-OB-1579, public domain (source/SOURCES.md, Cover). Books Thirteen and Fourteen
// tell how sin and death came upon them and upon us.
// art/fade.py takes it in one ink and fades it into the paper on every side (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Fecerunt civitates duas amores duo, terrenam scilicet amor sui usque ad contemptum Dei, caelestem vero amor Dei usque ad contemptum sui.
  ], epigraph-source: [Liber XIV, caput 28], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([The City of God], [#text(size: 14pt, weight: "regular", font: "EB Garamond", style: "italic")[Volume III · Books Eleven to Fourteen]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[The Beginning of the Two Cities]],),
  title-size: 27pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 3.2in,
  plate-height: 4.4in,
  plate-dy: 2.45in,
  spine-title: [The City of God],
  spine-volume: [III],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
