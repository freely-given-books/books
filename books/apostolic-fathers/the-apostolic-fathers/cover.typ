#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.15.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is brown, the fathers before Nicaea). The
// picture is the editor's choice (card #291, 2026-12-27): Ignatius facing the lion, Jan Luyken's etching of
// 1685, Rijksmuseum RP-P-OB-44.230, CC0 (source/SOURCES.md, Cover). art/fade.py takes it without its border,
// in one ink, and fades it into the paper on every side (art/plate.png, 600 ppi).
//
// This file is the Classic's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [J. B. Lightfoot’s Translation], epigraph: [
    I am God’s wheat, and I am ground by the teeth of wild beasts that I may be found pure bread [of Christ].
  ], epigraph-source: [Ignatius to the Romans, 4]) = fathers-cover(
  group: "early",
  by: [Clement, Ignatius, Polycarp],
  title: ([The Apostolic], [Fathers]),
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-height: 4.4367in,
  spine-author: false, // the title alone (the editor, 2026-12-27)
  pages: 258,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
