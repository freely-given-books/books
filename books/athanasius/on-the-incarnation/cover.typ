#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.15.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is blue, the later Greek fathers). The
// picture: Paul speaks before the Areopagus in Athens (Acts 17), Caspar Luyken's etching of 1712,
// Rijksmuseum RP-P-OB-46.088, CC0 (source/SOURCES.md, Cover). Both books answer the Greeks and their idols, and
// On the Incarnation, chapter 42, takes up the words Paul quoted there. art/fade.py takes it without its border,
// in one ink, and fades it into the paper on every side (art/plate.png, 600 ppi).
//
// This file is the Classic's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Archibald Robertson’s Translation], epigraph: [
    When did men begin to desert the worshiping of idols, save since God, the true Word of God, has come among men?
  ], epigraph-source: [On the Incarnation of the Word, §46]) = fathers-cover(
  group: "greek",
  by: [Athanasius],
  title: ([Against the Heathen], [and On the Incarnation]),
  title-size: 21pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-height: 4.3025in,
  spine-title: [Against the Heathen · On the Incarnation],
  pages: 188,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
