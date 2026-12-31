#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: Gideon wrings the
// dew out of the fleece, Caspar Luyken, 1712, Rijksmuseum RP-P-OB-45.837, public domain (source/SOURCES.md, Cover): the dew
// on the fleece is grace hidden in Israel, the dew on the ground grace open to all nations (On Original Sin, section 29).
// art/fade.py takes it without its border, in one ink, and fades it into the paper (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Non lege atque doctrina insonante forinsecus, sed interna et occulta, mirabili ac ineffabili potestate operari deum in cordibus hominum non solum ueras reuelationes, sed bonas etiam uoluntates.
  ], epigraph-source: [De Gratia Christi, 25], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([Writings on Grace], [#text(size: 15pt, weight: "regular", font: "EB Garamond", style: "italic")[Volume III]], [#text(size: 11.5pt, weight: "regular", font: "EB Garamond", style: "italic")[Man’s Perfection · The Proceedings of Pelagius]], [#text(size: 11.5pt, weight: "regular", font: "EB Garamond", style: "italic")[The Grace of Christ · Original Sin · Marriage and Desire]],),
  title-size: 25pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 3.9in,
  plate-height: 4.35in,
  plate-dy: 2.45in,
  spine-title: [Writings on Grace],
  spine-volume: [III],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
