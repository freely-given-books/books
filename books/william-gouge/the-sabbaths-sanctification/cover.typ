#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (scripts/plate_cover.typ), one of
// the four sabbath books (Gouge, Shepard, Bunyan, Owen; the editor's scheme of 2026-12-09, card
// #260, mock-ups in work/sabbath-series/cover/): each sets its own title, no house title block, on
// a pale ground of its own with one accent, under the series line "On the Lord's Day". Gouge's, a
// pocket book (4.25 x 6.875in), kept simple: the title centred, "Sabbath's" the large word,
// "Sanctification" in spaced capitals under a rule; under it, unframed, the lantern clock on its
// wall bracket, its weight on the rope (Question 78: "As weights of a clock by oft winding up are
// kept continually going, so grace by the foresaid duties is kept in continual exercise"). Pale
// olive and olive (chosen over sage and rose). art/plate.png: ChatGPT's engraving in one olive
// ink on the ground (art/plate.sh). At 72 pages the spine carries nothing.
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself.
#let ground = rgb("#E6E3CB")     // pale olive
#let accent = rgb("#6B6A2C")     // olive
#let ink = rgb("#26232E")

#let G(size, body, style: "normal", weight: "regular", fill: ink) = text(
  font: "EB Garamond", size: size, style: style, weight: weight, fill: fill, body)
#let C(size, body, fill: accent, tracking: 2pt) = text(
  font: "Cinzel", size: size, fill: fill, tracking: tracking, body)
#let lines(align-to: left, ..parts) = stack(dir: ttb, ..parts.pos().map(x =>
  if type(x) == length { v(x) } else { align(align-to, x) }))

#let front(edition) = box(width: 4.25in, height: 6.875in, {
  let label = if edition != none { (0.1in, C(6.5pt, tracking: 2.2pt)[#edition]) } else { () }
  place(top + center, dy: 0.42in, box(width: 2.7in,
    grid(columns: (1fr, auto, 1fr), column-gutter: 8pt, align: horizon,
      line(length: 100%, stroke: 0.5pt + accent),
      C(6.5pt, tracking: 2.2pt)[On the Lord’s Day],
      line(length: 100%, stroke: 0.5pt + accent))))
  place(top + center, dy: 0.8in, box(width: 3.3in, lines(align-to: center,
    C(8.5pt, fill: ink, tracking: 3.5pt)[William Gouge], 0.2in,
    G(26pt, style: "italic")[The], 0.08in,
    G(50pt, weight: "medium", fill: accent)[Sabbath’s], 0.16in,
    line(length: 1.6in, stroke: 0.6pt + accent), 0.12in,
    C(15pt, fill: ink, tracking: 3pt)[Sanctification], ..label)))
  place(top + center, dy: 2.66in, image("art/plate.png", height: 2.2in))
})

// edition: the Modern English edition's label (cover-modern.typ), set under the title: the house
// title block, which would carry it, is not used here
#let cover(edition: none) = plate-cover(
  ground: ground,
  trim-width: 4.25in,
  trim-height: 6.875in,
  seal: press-seal,
  title: [], author: [], title-y: -6in,
  art: front(edition),
  spine-title: [The Sabbath’s Sanctification],
  spine-author: [Gouge],
  pages: 60,
  ink: ink,
  accent: accent,
  label: accent,
  paper: ground,
  epigraph: [
    The very life of piety is preserved by a due sanctification of the Lord’s day.
  ],
  epigraph-source: [Gouge, To the Reader],
)

#cover()
