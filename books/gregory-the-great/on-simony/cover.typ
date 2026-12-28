#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.15.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is green, the later Latin fathers). The
// picture: the dove seller, Caspar Luyken's etching of 1711, Rijksmuseum RP-P-1896-A-19368-1646, public domain
// (source/SOURCES.md, Cover). Those who sold doves in the temple are Gregory's image, all through this book, of
// those who sell the laying on of hands. art/fade.py takes it without its border and verses, in one ink, and
// fades it into the paper on every side (art/plate.png, 600 ppi).
//
// This file is the Classic's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Barmby’s and Boyle’s English], epigraph: [
    For to sell doves is to receive a temporal consideration for the Holy Spirit.
  ], epigraph-source: [Letters, Book V, 53]) = fathers-cover(
  group: "latin",
  by: [Gregory the Great],
  title: ([On Simony],),
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 4.4in,
  plate-height: 4.4816in,
  plate-dy: 2.5in,
  spine-author: [Gregory],
  pages: 119,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
