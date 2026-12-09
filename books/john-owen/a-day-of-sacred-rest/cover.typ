#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// PLACEHOLDER cover (stage 4 proposal round, 2026-12-09): the plate design with no picture yet,
// in the colours of the recommended option A (Noah's dove sent out "the next day after the
// Sabbath", the Second Exercitation; work/day-of-sacred-rest/cover/PROMPTS.md), until the editor
// chooses an option and the art is generated. The back quotes the same passage.
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself.
#let ink = rgb("#F1EEE4")
#let gold = rgb("#D8C48C")
#let ground = rgb("#1F3329")

#let cover(edition: none) = plate-cover(
  edition: edition,
  ground: ground,
  trim-width: 5.5in,
  trim-height: 8.5in,
  seal: press-seal,
  title: [A Day of],
  tail: [Sacred Rest],
  author: [John Owen],
  spine-title: [A Day of Sacred Rest],
  spine-author: [Owen],
  pages: 285,
  ink: ink,
  accent: gold,
  label: gold,
  paper: rgb("#18291F"),
  epigraph: [
    Nor can any reason be given why, notwithstanding the disappointment he met with, the
    #emph[first] and #emph[second time,] he should still abide #emph[seven days] before he sent
    again, if you consider only the natural condition of the flood, or the waters in their
    abatement. A revolution of days, and that upon a #emph[sacred account,] was doubtless
    attended unto by him. And I should suppose that he still sent out the dove the next day after
    the Sabbath, to see as it were, whether God had returned again to rest in the works of his
    hands.
  ],
  epigraph-source: [A Day of Sacred Rest, the Second Exercitation],
)

#cover()
