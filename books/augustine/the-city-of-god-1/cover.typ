#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: Aeneas carries his father, who holds the household gods, out of burning Troy: engraving by Nicolas-Gabriel Dupuis
// after Carle van Loo, Paris, between 1736 and 1771, Rijksmuseum RP-P-OB-43.300, public domain (source/SOURCES.md, Cover). Augustine asks in Book One,
// chapter 3, how gods that a beaten man had to carry out of the fire could have kept Rome safe.
// art/fade.py takes it in one ink and fades it into the paper on every side (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Perplexae quippe sunt istae duae civitates in hoc saeculo invicemque permixtae, donec ultimo iudicio dirimantur.
  ], epigraph-source: [Liber I, caput 35], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([The City of God], [#text(size: 14pt, weight: "regular", font: "EB Garamond", style: "italic")[Volume I · Books One to Five]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[The Sack of Rome, and the Gods of Rome]],),
  title-size: 27pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 3.6in,
  plate-height: 4.45in,
  plate-dy: 2.45in,
  spine-title: [The City of God],
  spine-volume: [I],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
