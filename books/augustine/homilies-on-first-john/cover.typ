#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: John on
// Patmos, Jan Luyken's etching of 1712, Rijksmuseum RP-P-OB-46.095, public domain (source/SOURCES.md, Cover): the
// writer of the letter these homilies explain. art/fade.py takes it without its border, in one ink, and fades it
// into the paper on every side (art/plate.png, 600 ppi).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Dilige, et quod vis fac.
  ], epigraph-source: [Tractatus VII, 8], pages: 188) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([Homilies on], [First John]),
  title-size: 27pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 5.75in,
  plate-height: 4.237in,
  plate-dy: 2.5in,
  spine-title: [Homilies on First John],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
