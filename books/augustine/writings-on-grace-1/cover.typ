#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: Moses with the
// tables of the law, an engraving after Abraham Bloemaert, after 1610, Rijksmuseum RP-P-BI-1211, public domain
// (source/SOURCES.md, Cover): in On the Spirit and the Letter the letter is the law written on stone (sections 28 to 30).
// art/fade.py takes it in one ink and fades it into the paper on every side (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Lex ergo data est, ut gratia quaereretur, gratia data est, ut lex inpleretur.
  ], epigraph-source: [De Spiritu et Littera, 34], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([Writings on Grace], [#text(size: 15pt, weight: "regular", font: "EB Garamond", style: "italic")[Volume I]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[The Merits and Forgiveness of Sins]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[The Spirit and the Letter · Nature and Grace]],),
  title-size: 25pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 3.23in,
  plate-height: 4.2in,
  plate-dy: 2.6in,
  spine-title: [Writings on Grace],
  spine-volume: [I],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
