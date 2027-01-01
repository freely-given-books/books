#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: the return of
// the prodigal son, Rembrandt's etching of 1636, Rijksmuseum RP-P-OB-164, public domain (source/SOURCES.md, Cover):
// Augustine tells his own story by that parable (Book 1, section 28; Book 8, section 6). art/fade.py takes it without its
// margin, in one ink, and fades it into the paper on every side (art/plate.png, 600 ppi).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Fecisti nos ad te et inquietum est cor nostrum, donec requiescat in te.
  ], epigraph-source: [Liber I, 1], pages: 313) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([Confessions],),
  title-size: 35pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 4.75in,
  plate-height: 4.514in,
  plate-dy: 2.42in,
  spine-title: [Confessions],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
