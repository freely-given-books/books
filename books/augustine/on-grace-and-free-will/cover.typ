#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: Esther before
// King Ahasuerus, Jean Pesne's engraving after Nicolas Poussin, Rijksmuseum RP-P-OB-63.405, public domain
// (source/SOURCES.md, Cover): God turned the king's heart from anger to gentleness (On Grace and Free Will, section 42).
// art/fade.py takes it without its border and verses, in one ink, and fades it into the paper (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Si ergo Dei dona sunt bona merita tua, non Deus coronat merita tua tanquam merita tua, sed tanquam dona sua.
  ], epigraph-source: [De Gratia et Libero Arbitrio, 15], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([On Grace], [and Free Will], [and On Rebuke and Grace],),
  title-size: 22pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 5.3in,
  plate-height: 3.18in,
  plate-dy: 2.95in,
  spine-title: [Grace and Free Will],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
