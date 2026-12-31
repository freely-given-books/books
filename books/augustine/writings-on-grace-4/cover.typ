#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: the potter at
// his wheel, Caspar Luyken's etching of 1694, Rijksmuseum RP-P-OB-44.528, public domain (source/SOURCES.md, Cover):
// “Or has the potter no power over the clay?” (Rom 9:21; On the Predestination of the Saints, section 14).
// art/fade.py takes it without its border and verses, in one ink, and fades it into the paper (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Tutiores igitur vivimus, si totum Deo damus, non autem nos illi ex parte, et nobis ex parte committimus.
  ], epigraph-source: [De Dono Perseverantiae, 12], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([Writings on Grace], [#text(size: 15pt, weight: "regular", font: "EB Garamond", style: "italic")[Volume IV]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[Grace and Free Will · Rebuke and Grace]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[Predestination · Perseverance]],),
  title-size: 25pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 3.89in,
  plate-height: 4.3in,
  plate-dy: 2.46in,
  spine-title: [Writings on Grace],
  spine-volume: [IV],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
