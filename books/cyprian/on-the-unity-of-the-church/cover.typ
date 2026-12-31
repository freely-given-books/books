#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is brown, the fathers before Nicaea). The picture: The Three
// Oaks, etching by Jacob van Ruisdael, 1649, Rijksmuseum RP-P-OB-4866, public domain (source/SOURCES.md, Cover): “the
// branches of a tree are many but its strength is one, founded on a root that holds fast” (The Unity of the Catholic
// Church, section 5). art/fade.py takes it without its border, in one ink, and fades it into the paper (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Si heredes Christi sumus, in Christi pace maneamus: \ si filii Dei sumus, pacifici esse debemus.
  ], epigraph-source: [De Catholicae Ecclesiae Unitate, 24], pages: 200) = fathers-cover(
  group: "early",
  by: [Cyprian],
  title: ([The Unity of], [the Catholic Church], [and Other Treatises],),
  title-size: 22pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 4.35in,
  plate-height: 3.65in,
  plate-dy: 2.75in,
  spine-title: [The Unity of the Church],
  spine-author: [Cyprian],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
