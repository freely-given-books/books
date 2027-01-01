#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.14.0": press-seal

// Full-wrap paperback cover of Morning by Morning in the plate design (scripts/plate_cover.typ),
// card #243. The plate: a gate standing open in a tall rail fence, the path running through it to
// mountains close behind, the light of a sunrise not yet risen on the peaks ("The morning is the
// gate of the day", Preface to the combined edition). Its pair, Evening by Evening
// (cover-vol-2.typ), has the same gate shut under the night sky. An engraving made for this
// edition, coloured by ChatGPT (no sun drawn, at the editor's wish); Venus, the morning star, laid
// on low in the dawn by art/venus.py: art/morning.jpg. The prompts are in the cover-design skill's
// references/prompts.md.
//
// ./fgb build gives the cover its interior's page count and trim; `pages` here is only for
// compiling the cover by itself.

// the spine and back: the plate's own colours down its left edge, the dawn sky, the ridge, the
// green hills
#let ground = (
  (rgb("#99BEEE"), 0%), (rgb("#B1CEF2"), 12.5%), (rgb("#D1DDEC"), 25%), (rgb("#F2E4D4"), 33%),
  (rgb("#FDDCAE"), 37.5%), (rgb("#E0B998"), 41.7%), (rgb("#9CA3C5"), 45.8%), (rgb("#8E9CC1"), 50%),
  (rgb("#8C9A7E"), 56%), (rgb("#859572"), 88%), (rgb("#7D8F6B"), 100%),
)

// cover(): the Classic's (below); cover-vol-1-modern.typ calls it with the Modern English
// edition's label, subtitle and back
#let cover(
  edition: none,
  subtitle: [Daily Readings for the Family or the Closet],
  epigraph: [The first fresh hour of every morning should be dedicated to the Lord, whose mercy
    gladdens it with golden light.],
  epigraph-source: [From the Preface],
) = plate-cover(
  edition: edition,
  plate: read("art/morning.jpg", encoding: none),
  // the whole picture to the bleed, cut at the fold: 2048 px over 6.2in, about 330 ppi
  plate-at: (dx: 0in, dy: -0.15in, width: 6.2in, height: 9.3in),
  ground: ground,
  front-ground: rgb("#7D8F6B"),
  seal: press-seal,
  title: [Morning],
  tail: [by Morning],
  title-size: 40pt,
  subtitle: subtitle,
  author: [C. H. Spurgeon],
  spine-title: [Morning by Morning],
  spine-author: [Spurgeon],
  pages: 380,
  trim-width: 6in,
  trim-height: 9in,
  // a deep slate for the type, a dark warm brown for the author, rules and press (it must
  // read on the green at the back's foot as well as on the sky)
  ink: rgb("#1F2A44"),
  accent: rgb("#5E3E16"),
  label: rgb("#1F2A44"),
  paper: rgb("#F3EBD8"),
  epigraph: epigraph,
  epigraph-source: epigraph-source,
)

#cover()
