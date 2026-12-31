#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is brown, the fathers before Nicaea). The picture: Noah's ark,
// etching by Jonas Umbach, 17th century, Rijksmuseum RP-P-OB-11.113, public domain (source/SOURCES.md, Cover): “If anyone
// outside the ark of Noah could escape...” (The Unity of the Catholic Church, section 6). art/fade.py takes it without its
// border, in one ink, and fades it into the paper (art/plate.png).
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
  plate-width: 5.3in,
  plate-height: 3.43in,
  plate-dy: 2.85in,
  spine-title: [The Unity of the Church],
  spine-author: [Cyprian],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
