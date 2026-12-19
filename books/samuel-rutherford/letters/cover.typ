#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Placeholder type cover for the machine pass (stage 1): the cover art and the title are the
// editor's cards, still open. ./fgb build gives the cover its interior's page count and trim.
#let parchment = ((rgb("#E8DAC2"), 0%), (rgb("#F2E9D9"), 38%), (rgb("#EEE3D0"), 70%), (rgb("#E4D4B9"), 100%))

// edition, epigraph-text, epigraph-source: the Modern English edition's label and its back text
// in the Modern's own wording (cover-modern.typ)
#let cover(edition: none, epigraph-text: none, epigraph-source: none) = plate-cover(
  edition: edition,
  ground: parchment,
  trim-width: 6in,
  trim-height: 9in,
  seal: press-seal,
  title: [Letters],
  subtitle: [Joshua Redivivus],
  author: [Samuel Rutherford],
  spine-title: [Letters],
  spine-author: [Rutherford],
  pages: 538,
  ink: rgb("#3B2416"),
  accent: rgb("#7A4E2D"),
  label: rgb("#F2E8D8"),
  paper: rgb("#4A2E1C"),
    epigraph: [Seeing it is a righteous thing with God to recompense tribulation to them that trouble you.],
  epigraph-source: [2 Thess 1:6, from the 1664 title page],
)

#cover()
