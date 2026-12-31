#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is green, the later Latin fathers). The picture: a boat
// comes ashore near Marseille, an etching by Jerome Paris after Hackert, 18th century, Rijksmuseum RP-P-1904-641, public domain
// (source/SOURCES.md, Cover): after the storms of the world Vincent came to “the harbor of religion” on that coast (chapter 1).
// art/fade.py takes it without its border and lettering, in one ink, and fades it into the paper (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    In ipsa item catholica ecclesia magnopere curandum est ut id teneamus quod ubique, quod semper, quod ab omnibus creditum est.
  ], epigraph-source: [Commonitorium, 2], pages: 200) = fathers-cover(
  group: "latin",
  by: [Vincent of Lérins],
  title: ([The Commonitory], [with Phoebadius], [and Leporius],),
  title-size: 20pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 5.3in,
  plate-height: 3.35in,
  plate-dy: 2.9in,
  spine-title: [The Commonitory],
  spine-author: [Vincent of Lérins],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
