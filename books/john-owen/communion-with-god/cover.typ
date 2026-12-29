#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// PROVISIONAL (2026-12-28): the type-only proposal, here so that the drafts build; the editor has not
// chosen the cover yet (the other proposals: work/communion-with-god/cover/).
// The title page's own words, "each person distinctly, in love, grace, and consolation": the three
// Persons at the left, the one gift Owen gives to each, large, stepping down to the right.
#let ground = rgb("#33203A")
#let ink = rgb("#F3E9D8")
#let accent = rgb("#D9A65A")
#let G(size, body, fill: ink, ..a) = text(font: "EB Garamond", size: size, fill: fill, ..a, body)
#let C(size, body, fill: ink, tracking: 1pt) = text(font: "Cinzel", size: size, fill: fill, tracking: tracking, body)

#plate-cover(
  ground: ground, front-ground: ground,
  trim-width: 5.5in, trim-height: 8.5in,
  seal: press-seal,
  title: [], author: [], title-y: -6in,
  art: box(width: 5.5in, height: 8.5in, {
    place(top + left, dx: 0.55in, dy: 0.6in, C(13pt, fill: accent, tracking: 4pt)[John Owen])
    place(top + left, dx: 0.53in, dy: 1.0in, C(35pt)[Communion])
    place(top + left, dx: 0.55in, dy: 1.6in, G(27pt, style: "italic")[with God])
    place(top + left, dx: 0.55in, dy: 2.35in, line(length: 4.4in, stroke: 0.8pt + accent))
    for (i, (who, what)) in (([the Father], [Love]), ([the Son], [Grace]), ([the Holy Ghost], [Consolation])).enumerate() {
      let y = 2.7in + i * 1.2in
      place(top + left, dx: 0.55in, dy: y, G(15pt, style: "italic", fill: accent)[#who, in])
      place(top + left, dx: 0.52in, dy: y + 0.27in, G(52pt)[#what])
    }
  }),
  spine-title: [Communion with God],
  spine-author: [Owen],
  pages: 428,
  ink: ink, accent: accent, label: accent, paper: ground,
  epigraph: [So she him to the #emph[Apple-tree] among the trees of the wood: And she adds this reason of it, even because he hath the two eminent things of trees, which the residue of them have not: 1. #emph[Fruit] for food. 2. #emph[Shade] for refreshment: of the one she eateth, under the other she resteth, both with great delight.],
  epigraph-source: [Part II, Chapter I],
)
