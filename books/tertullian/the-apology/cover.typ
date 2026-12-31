#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is brown, the fathers before Nicaea). The picture: a sower,
// Jan Luyken, 1703, Rijksmuseum RP-P-1896-A-19368-2124, public domain (source/SOURCES.md, Cover): “the blood of Christians is
// seed” (chapter 50). art/fade.py takes it without its border, in one ink, and fades it into the paper (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Plures efficimur, quotiens metimur a vobis: semen est sanguis Christianorum!
  ], epigraph-source: [Apologeticum, 50], pages: 200) = fathers-cover(
  group: "early",
  by: [Tertullian],
  title: ([The Apology], [and Other Writings],),
  title-size: 25pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 3.95in,
  plate-height: 4.26in,
  plate-dy: 2.45in,
  spine-title: [The Apology and Other Writings],
  spine-author: [Tertullian],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
