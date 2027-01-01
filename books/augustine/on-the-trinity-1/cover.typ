#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: a landscape with the sun low in the sky:
// engraving by Schelte à Bolswert after Peter Paul Rubens, about 1638, Rijksmuseum RP-P-1907-2260, public domain (source/SOURCES.md, Cover). In Book Four,
// section 27, Augustine takes light and the radiance that comes from it as a likeness of the Father and the Son (Wisdom of Solomon 7:26).
// art/fade.py takes it in one ink and fades it into the paper on every side (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Hoc est plenum gaudium nostrum, quo amplius non est, frui Trinitate Deo ad cujus imaginem facti sumus.
  ], epigraph-source: [Liber I, 18], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([On the Trinity], [#text(size: 14pt, weight: "regular", font: "EB Garamond", style: "italic")[Volume I · Books One to Eight]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[The Teaching of Scripture and of the Church]],),
  title-size: 27pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 4.6in,
  plate-height: 3.15in,
  plate-dy: 2.8in,
  spine-title: [On the Trinity],
  spine-volume: [I],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
