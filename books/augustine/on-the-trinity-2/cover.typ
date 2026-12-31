#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: the moon, and the moon again in the water:
// engraving by Schelte à Bolswert after Peter Paul Rubens, before 1660, Rijksmuseum RP-P-H-O-32, public domain (source/SOURCES.md, Cover). “We see now through a
// mirror, in a riddle” (1 Cor 13:12) is the thought of the whole of Book Fifteen.
// art/fade.py takes it in one ink and fades it into the paper on every side (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Meminerim tui, intelligam te, diligam te. Auge in me ista, donec me reformes ad integrum.
  ], epigraph-source: [Liber XV, 51], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([On the Trinity], [#text(size: 14pt, weight: "regular", font: "EB Garamond", style: "italic")[Volume II · Books Nine to Fifteen]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[The Image of the Trinity in the Human Mind]],),
  title-size: 27pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 4.6in,
  plate-height: 3.15in,
  plate-dy: 2.8in,
  spine-title: [On the Trinity],
  spine-volume: [II],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
