#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (see
// scripts/plate_cover.typ). The plate is the book's title as an emblem (the
// editor's choice, card #279): the open book of the law on its stand, a crown
// and sceptre set down below it, the law above the king. An engraving made for
// this edition (ChatGPT, two edits: printed pages, no spine on the open book;
// one doubled paragraph number patched out), printed in one ink, law-calf
// brown (art/plate.png, the paper cut away so the ground shows through), on
// a parchment ground. The back gives Rutherford's own words from Question IX,
// on Deut 17:18.
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself.
#let parchment = ((rgb("#E8DAC2"), 0%), (rgb("#F2E9D9"), 38%), (rgb("#EEE3D0"), 70%), (rgb("#E4D4B9"), 100%))

// edition, epigraph-text, epigraph-source: the Modern English edition's label and its back text
// in the Modern's own wording (cover-modern.typ)
#let cover(edition: none, epigraph-text: none, epigraph-source: none) = plate-cover(
  edition: edition,
  plate: read("art/plate.png", encoding: none),
  // the Modern's MODERN ENGLISH label under the subtitle: the plate set 0.3in lower to keep the open book clear of it
  plate-at: (dx: -0.125in, dy: if edition != none { -0.65in } else { -0.95in }, width: 6.25in, height: 9.375in),
  ground: parchment,
  trim-width: 6in,
  trim-height: 9in,
  seal: press-seal,
  title: [Lex, Rex],
  subtitle: [The Law and the Prince],
  author: [Samuel Rutherford],
  spine-title: [Lex, Rex],
  spine-author: [Rutherford],
  pages: 538,
  ink: rgb("#3B2416"),
  accent: rgb("#7A4E2D"),
  label: rgb("#F2E8D8"),
  paper: rgb("#4A2E1C"),
  epigraph: if epigraph-text != none { epigraph-text } else [
    God moulded the first King, Deut 17:18. When he sitteth judging on his
    throne, to look to a written Copy of the law of God, as his rule. Now a
    power to follow God's law is better than a power to follow man's sinful
    will…
  ],
  epigraph-source: if epigraph-source != none { epigraph-source } else [Lex, Rex, Question IX],
)

#cover()
