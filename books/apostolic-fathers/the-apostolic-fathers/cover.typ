#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Full-wrap cover in the plate design (scripts/plate_cover.typ). The editor's choice (card #291, 2026-12-27):
// old public-domain art of the fathers, Ignatius facing the lion: Jan Luyken's etching of 1685, Rijksmuseum
// RP-P-OB-44.230, CC0 (source/SOURCES.md, Cover). art/fade.py takes it without its border, in one ink, and
// fades it into the ground on every side (art/plate.png, 600 ppi). The title block is our own, both words of
// the title at one size; the smallest type is 9pt, the press's name an outline drawing (Lulu's checker).
//
// This file is the Classic's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let ground = rgb("#EFE6D2")
#let ink = rgb("#2A2320")
#let brown = rgb("#6B4A2B")

#let front(label) = box(width: 5.5in, height: 8.5in, place(top + center, dy: 0.5in, align(center, stack(dir: ttb,
  text(font: "EB Garamond", size: 10pt, tracking: 0.3em, fill: brown, upper[Clement, Ignatius, Polycarp]),
  v(0.14in),
  diamond-rule(brown, drawn: true),
  v(0.16in),
  text(font: "Cinzel", weight: "bold", size: 31pt, fill: ink)[The Apostolic],
  v(0.12in),
  text(font: "Cinzel", weight: "bold", size: 31pt, fill: ink)[Fathers],
  v(0.17in),
  box(stroke: (top: 0.6pt + brown, bottom: 0.6pt + brown), inset: (x: 0.05in, y: 0.065in),
    text(font: "EB Garamond", size: 9pt, tracking: 0.26em, fill: brown, upper(label))),
))))

#let cover(label: [J. B. Lightfoot’s Translation], epigraph: [
    I am God’s wheat, and I am ground by the teeth of wild beasts that I may be found pure bread [of Christ].
  ], epigraph-source: [Ignatius to the Romans, 4]) = plate-cover(
  plate: read("art/plate.png", encoding: none),
  plate-at: (dx: 0in, dy: 2.18in, width: 5.75in, height: 4.5617in),
  ground: ground,
  seal: press-seal,
  title: [], author: [], title-y: -6in,
  art: front(label),
  spine-title: [The Apostolic Fathers],
  spine-author: false, // the title alone (the editor, 2026-12-27)
  pages: 258,
  ink: ink, accent: brown, label: ink, paper: rgb("#F3EDE0"),
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  drawn-diamonds: true,
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
