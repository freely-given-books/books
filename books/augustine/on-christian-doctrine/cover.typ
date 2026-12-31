#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: Philip and the
// Ethiopian, an etching after J. J. von Sandrart, 1697, Rijksmuseum RP-P-OB-53.916, public domain (source/SOURCES.md,
// Cover): the Ethiopian read Isaiah, and God sent him a man to open it (Prologue, section 7).
// art/fade.py takes it without its border and verses, in one ink, and fades it into the paper (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Quisquis igitur Scripturas divinas vel quamlibet earum partem intellexisse sibi videtur, ita ut eo intellectu non ædificet istam geminam charitatem Dei et proximi, nondum intellexit.
  ], epigraph-source: [I, 40], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([On Christian], [Doctrine],),
  title-size: 30pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 3.55in,
  plate-height: 4.02in,
  plate-dy: 2.55in,
  spine-title: [On Christian Doctrine],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
