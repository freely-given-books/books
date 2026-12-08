#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.14.0": press-seal

// Full-wrap paperback cover of Evening by Evening in the plate design (scripts/plate_cover.typ),
// card #243. The plate: Morning by Morning's gate and mountains (cover-vol-1.typ), the gate shut
// for the night, the last afterglow behind the peaks. An engraving made for this edition,
// coloured by ChatGPT; the stars laid on by art/stars.py from their real places: a winter evening
// facing east from London, Orion just risen over the ridge, lying on his side as he rises, the
// Hyades, Aldebaran and the Pleiades above (no moon: an evening crescent stands in the west).
// art/evening.jpg.
//
// ./fgb build gives the cover its interior's page count and trim; `pages` here is only for
// compiling the cover by itself.

// the spine and back: the plate's own colours down its left edge, the night sky, the afterglow,
// the hills in shadow
#let ground = (
  (rgb("#162B6F"), 0%), (rgb("#203684"), 12.5%), (rgb("#304396"), 20.8%), (rgb("#5457AC"), 29%),
  (rgb("#7964B4"), 33%), (rgb("#B376B7"), 37.5%), (rgb("#A17AA0"), 41.7%), (rgb("#5875A4"), 45.8%),
  (rgb("#4D6878"), 54%), (rgb("#4A6574"), 85%), (rgb("#46616C"), 100%),
)

// cover(): the Classic's (below); cover-vol-2-modern.typ calls it with the Modern English
// edition's label, subtitle and back
#let cover(
  edition: none,
  subtitle: [Readings at Eventide for the Family or the Closet],
  epigraph: [When the noise and turmoil of the day are over, it is sweet to commune with God:
    the cool and calm of eventide agree most delightfully with prayer and praise.],
  epigraph-source: [From the Preface],
) = plate-cover(
  edition: edition,
  plate: read("art/evening.jpg", encoding: none),
  plate-at: (dx: 0in, dy: -0.15in, width: 6.2in, height: 9.3in),
  ground: ground,
  front-ground: rgb("#46616C"),
  seal: press-seal,
  title: [Evening],
  tail: [by Evening],
  title-size: 40pt,
  subtitle: subtitle,
  author: [C. H. Spurgeon],
  spine-title: [Evening by Evening],
  spine-author: [Spurgeon],
  pages: 380,
  trim-width: 6in,
  trim-height: 9in,
  // cream type on the night, starlight gold for the author, rules and press; the seal cream
  // with its fountain in the sky's blue
  ink: rgb("#F1E8D2"),
  accent: rgb("#E2BE6E"),
  label: rgb("#F1E8D2"),
  paper: rgb("#1A2A66"),
  epigraph: epigraph,
  epigraph-source: epigraph-source,
)

#cover()
