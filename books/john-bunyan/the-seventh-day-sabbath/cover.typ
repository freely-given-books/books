#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (scripts/plate_cover.typ), one of
// the four sabbath books (Gouge, Shepard, Bunyan, Owen; the editor's scheme of 2026-12-09, card
// #260, mock-ups in work/sabbath-series/cover/): each sets its own title, no house title block, on
// a pale ground of its own with one accent, under the series line "On the Lord's Day". Bunyan's:
// a band of barley-brown over the spine, as wide on the back as on the front, the author top right over a rule, the title stacked
// left, "Sabbath" in the accent; under it, centred and unframed, the plough laid by at first light (Question V:
// "he also hath ceased from his own works as God did from his", Heb 4:10, and Lev 23, "you shall
// do no servile work therein"), chosen over the wave-sheaf ("We already have sheaves with
// Bunyan"). art/plate.jpg: ChatGPT's engraving and its colouring, the colour laid under the
// approved lines, warmed toward the ground, cropped wide and faded at the edges into the ground
// (art/transfer.py). The plough faces a little across
// the furrows; the editor kept it (2026-12-09) over an edit that broke it.
// The back quotes Question V, exact but for the ellipses.
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself. At 70 pages the spine is under 0.25in,
// so it carries no type.
#let ground = rgb("#EFE3C8")     // wheat
#let accent = rgb("#9A5A1E")     // barley-brown
#let ink = rgb("#26232E")

#let G(size, body, style: "normal", weight: "regular", fill: ink) = text(
  font: "EB Garamond", size: size, style: style, weight: weight, fill: fill, body)
#let C(size, body, fill: accent, tracking: 2pt) = text(
  font: "Cinzel", size: size, fill: fill, tracking: tracking, body)
// lines set one under another, each gap given
#let lines(align-to: left, ..parts) = stack(dir: ttb, ..parts.pos().map(x =>
  if type(x) == length { v(x) } else { align(align-to, x) }))

#let front(edition) = box(width: 5.5in, height: 8.5in, {
  let label = if edition != none { (0.12in, C(7.5pt, tracking: 2.5pt)[#edition]) } else { () }
  // the band of barley-brown is laid across the spine (band, below), not here
  place(top + right, dx: -0.5in, dy: 0.5in, lines(align-to: right,
    C(7pt, tracking: 2.2pt)[On the Lord’s Day], 0.2in,
    C(15pt, fill: ink, tracking: 3pt)[John], 0.1in,
    C(15pt, fill: ink, tracking: 3pt)[Bunyan], 0.1in,
    line(length: 1.9in, stroke: 0.8pt + accent), ..label))
  place(top + left, dx: 0.8in, dy: 1.55in, lines(
    G(32pt, style: "italic")[The], 0.1in,
    G(58pt, weight: "medium")[Seventh-Day], 0.22in,
    G(70pt, weight: "medium", fill: accent)[Sabbath]))
  // centred over the seal, unframed: its edges fade into the wheat (the editor, 2026-12-09, over
  // an arch and a ruled frame)
  place(top + center, dy: 4.2in, image("art/plate.jpg", width: 3.9in))
})

// The band: the spine in barley-brown, running the same width onto the back and the front (the
// editor, 2026-12-10: "ensure that red spine covers the front and back of the cover equally"; the
// two thin rules beside it on the front were dropped the same day). Into the head and foot bleed;
// a fold off by 1/8in only makes one side a little wider.
#let band-side = 0.355in
#let band(spine-x, spine, page-height) = place(top + left, dx: spine-x - band-side,
  rect(width: spine + 2 * band-side, height: page-height, fill: accent))

// edition: the Modern English edition's label (cover-modern.typ), set under the author: the house
// title block, which would carry it, is not used here
#let cover(edition: none, epigraph-text: none) = plate-cover(
  ground: ground,
  trim-width: 5.5in,
  trim-height: 8.5in,
  seal: press-seal,
  title: [], author: [], title-y: -6in,
  art: front(edition),
  wrap-art: band,
  spine-title: [The Seventh-Day Sabbath],
  spine-author: [Bunyan],
  pages: 70,
  ink: ink,
  accent: accent,
  label: accent,
  paper: ground,
  // the Modern gives its own wording of the passage (cover-modern.typ)
  epigraph: if epigraph-text != none { epigraph-text } else [
    The #emph[first day] of the week! That's the day in which, as I hinted before, our Lord was
    wont to preach to his disciples after he rose from the dead; … The day in which he made himself
    #emph[known] to them in #emph[breaking bread:] the day in which he so plentifully poured out the
    Holy Ghost upon them: the day in which the church both at #emph[Jerusalem,] and #emph[those] of
    the #emph[Gentiles,] did use to perform to God divine worship … these things were done on the
    #emph[first] day, on the #emph[first] day, on the #emph[first] day of the week, while all other
    days are, as to name, buried, in everlasting oblivion!
  ],
  epigraph-source: [The Seventh-Day Sabbath, Question V],
)

#cover()
