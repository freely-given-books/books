#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: Plato teaching among his friends in the grove of the Academy: etching by
// Salvator Rosa, 1662, Rijksmuseum RP-P-OB-37.051, public domain (source/SOURCES.md, Cover). In Book Eight Augustine weighs Plato and
// his followers, who of all the philosophers came nearest to the truth about God.
// art/fade.py takes it in one ink and fades it into the paper on every side (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Si sapientia Deus est, per quem facta sunt omnia, sicut divina auctoritas veritasque monstravit, verus philosophus est amator Dei.
  ], epigraph-source: [Liber VIII, caput 1], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([The City of God], [#text(size: 14pt, weight: "regular", font: "EB Garamond", style: "italic")[Volume II · Books Six to Ten]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[The Gods, the Philosophers, and True Worship]],),
  title-size: 27pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 2.75in,
  plate-height: 4.4in,
  plate-dy: 2.45in,
  spine-title: [The City of God],
  spine-volume: [II],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
