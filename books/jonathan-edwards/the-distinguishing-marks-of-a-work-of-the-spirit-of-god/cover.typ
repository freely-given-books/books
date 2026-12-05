#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Cover in the Common Weal Press plate design: warm stone ground, night blue type, gold rules
// (editor 12-05). The framed picture is first light over Northampton and the Connecticut River
// (Distinguishing Marks: "When day light first appears, after a night of darkness, we must expect
// to have darkness mixed with light"), kept with the Marks in art/dawn-northampton.jpg and shared
// by the volume and the other two books. Opaque throughout (no alpha).
#let ink = rgb("#1D2333")
#let gold = rgb("#A8742A")
#let ground = rgb("#E9E0CC")
#let panel = rgb("#D9CDB2")

// edition: the Modern English edition's label (cover-modern.typ); its back carries the Modern wording
#let cover(edition: none) = plate-cover(
  edition: edition,
  ground: ground,
  // the picture in a frame of gold, between the title block and the seal
  art: box(width: 5.5in, height: 8.5in,
    place(dx: 0.9in, dy: 2.9in, block(width: 3.7in, height: 3.2in, stroke: 0.6pt + gold, clip: true,
      image("art/dawn-northampton.jpg", width: 100%, height: 100%, fit: "cover")))),
  // the trim as the default too (./fgb build passes it for the print
  // cover, but the ebook's front is rendered without it)
  trim-width: 5.5in,
  trim-height: 8.5in,
  title-y: 0.8in,
  seal: press-seal,
  title: [The Distinguishing Marks],
  tail: [of a Work of the Spirit of God],
  subtitle: [A Discourse Delivered at New Haven, 1741],
  author: [Jonathan Edwards],
  spine-author: [Edwards],
  title-size: 20pt,
  pages: 40,
  ink: ink,
  accent: gold,
  label: ink,
  paper: rgb("#F3EDE0"),
  epigraph: if edition == none [
    Beloved, believe not every spirit, but try the spirits whether they are of God.
  ] else [
    Beloved, do not believe every Spirit, but test the spirits to see whether they are from God.
  ],
  epigraph-source: [1 John 4:1],
)

#cover()
