#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (see scripts/plate_cover.typ).
// The plate is the harvest at the end of the world, Matt 13:30, 40, which Bunyan quotes in
// chapter 6: "As therefore the tares are gathered and burned in the fire, so shall it be in the
// end of this world." It is an engraving made for this edition (ChatGPT, after the c.1570
// Van Groeningen print of the parable; prompt in work/resurrection-of-the-dead/cover-prompt.md,
// the tares bundle edited out of the foreground at the editor's word). The wheat is reaped, the
// tares pulled and carried to the fire, the cart at the barn; no lord of the field, nothing in
// the sky. Set as a framed picture, as God Glorified's and Surest Way's (the editor's choice
// for this book, 2026-12-01), coloured by ChatGPT (fgbooks-generated-art
// "Resurrection Harvest (coloured)") and that colour laid under the approved engraving's own
// lines by art/transfer.py into art/plate.jpg (from the 2x line, work/resurrection-of-the-dead/art/plate-2x.png), on the dark soil ground.
// The back quotes chapter 6 (the editor, 2026-12-01).
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself.
#let ground = rgb("#2B2619")
#let ink = rgb("#F1ECE2")
#let gold = rgb("#D9B25E")

// opaque: the ink mixed with the ground it sits on, not transparent (Lulu flattens
// transparency into image tiles: scripts/plate_cover.typ)
#let cover(edition: none) = plate-cover(
  edition: edition,
  ground: ground,
  // the picture in a frame of gold, cut from the top of the sky (the fire and its smoke kept)
  // down to the stubble under the sheaf
  art: box(width: 5.5in, height: 8.5in, place(dx: 1.0in, dy: if edition != none { 3.1in } else { 2.88in },
    block(width: 3.5in, height: 3.86in, clip: true, stroke: 0.6pt + gold,
      place(top + left, dy: -0.98in,
        image("art/plate.jpg", width: 3.5in, height: 5.25in))))),
  title-y: 0.85in,
  seal: press-seal,
  title: [The Resurrection],
  tail: [of the Dead],
  subtitle: [
    and Eternal Judgment: \
    the Truth of the Resurrection of the Bodies, \
    Both of Good and Bad, at the Last Day
  ],
  author: [John Bunyan],
  spine-title: [The Resurrection of the Dead],
  spine-author: [Bunyan],
  pages: 130,
  ink: ink,
  accent: gold,
  label: gold,
  paper: rgb("#1F1B11"),
  // chapter 6, quoted from chapters/typ (Bunyan quoting Matt 13:40-42)
  epigraph: [
    As therefore the tares are gathered and burned in the fire, so shall it be
    in the end of this world. The Son of man shall send forth his angels, and
    they shall gather out of his kingdom all things that offend, and them that
    do iniquity, and shall cast them into a furnace of fire.
  ],
  epigraph-source: [From Chapter 6, on Matthew 13:40–42],
)

#cover()
