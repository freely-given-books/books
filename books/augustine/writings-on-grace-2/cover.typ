#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: olive trees near Montpellier: etching by Louis Charles Hora Siccama, 1849,
// Rijksmuseum RP-P-1877-A-447, public domain (source/SOURCES.md, Cover). In Against Two Letters of the
// Pelagians, Book One, section 11, children are born “like a wild olive from an olive,” and must be born again.
// art/fade.py takes it in one ink and fades it into the paper on every side (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Quam multi inimici Christi cotidie subito dei occulta gratia trahuntur ad Christum!
  ], epigraph-source: [Contra Duas Epistulas Pelagianorum I, 37], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([Writings on Grace], [#text(size: 15pt, weight: "regular", font: "EB Garamond", style: "italic")[Volume II]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[The Soul and Its Origin]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[Against Two Letters of the Pelagians]],),
  title-size: 25pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 4.6in,
  plate-height: 3.15in,
  plate-dy: 2.8in,
  spine-title: [Writings on Grace],
  spine-volume: [II],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
