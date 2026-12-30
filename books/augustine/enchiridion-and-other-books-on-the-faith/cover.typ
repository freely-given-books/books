#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: the house on
// the rock, Jan Luyken's etching of 1681, Rijksmuseum RP-P-1896-A-19368-147, public domain (source/SOURCES.md, Cover):
// the foundation of the faith is Christ (section 5), and what is built on it is tried (sections 67 to 69).
// art/fade.py takes the lower part of it, in one ink, and fades it into the paper on every side (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Melius enim iudicavit de malis bene facere, quam mala nulla esse permittere.
  ], epigraph-source: [Enchiridion, 27], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([The Enchiridion], [#text(size: 16pt, weight: "regular", font: "EB Garamond", style: "italic")[and Other Books on the Faith]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[On Catechizing Beginners · On Faith and the Creed]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[On Faith in Things Unseen]],),
  title-size: 27pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 3.24in,
  plate-height: 4.3in,
  plate-dy: 2.46in,
  spine-title: [The Enchiridion and Other Books],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
