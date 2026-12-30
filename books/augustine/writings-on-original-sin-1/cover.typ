#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: Moses beside the bronze serpent: part of an etching and engraving by C. Huibertz after Gerard Hoet,
// made for the Figures de la Bible, Amsterdam, 1720, Rijksmuseum RP-P-1934-186, public domain (source/SOURCES.md, Cover). Augustine explains it in
// On the Merits and Forgiveness of Sins, Book One, section 61: the serpent lifted up is the death of Christ, which heals the serpent’s bite.
// art/fade.py takes it in one ink and fades it into the paper on every side (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Quid est exaltatus serpens nisi mors Christi?
  ], epigraph-source: [De Peccatorum Meritis I, 61], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([Writings on Original Sin], [#text(size: 15pt, weight: "regular", font: "EB Garamond", style: "italic")[Volume One]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[The Merits and Forgiveness of Sins]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[The Soul and Its Origin]],),
  title-size: 21pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 2.3in,
  plate-height: 4.36in,
  plate-dy: 2.45in,
  spine-title: [Writings on Original Sin, Volume One],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
