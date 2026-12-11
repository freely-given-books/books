#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (scripts/plate_cover.typ), one of
// the four sabbath books (Gouge, Shepard, Bunyan, Owen; the editor's scheme of 2026-12-09, card
// #260, mock-ups in work/sabbath-series/cover/): each sets its own title, no house title block, on
// a pale ground of its own with one accent, under the series line "On the Lord's Day". Owen's is
// type only: "Rest" set very large in madder on dawn rose, "A Day of" and "Sacred" above it, set
// left; Heb 4:9 as Owen gives it (Fifth Exercitation) under a rule; the author large and spaced.
// The back quotes the Sixth Exercitation (2.), exact (chapters/typ/exercitation-6.typ).
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself.
#let ground = rgb("#F0DFD8")     // dawn rose
#let accent = rgb("#9C3B2E")     // madder
#let ink = rgb("#26232E")
#let soft = rgb("#5E5966")

#let G(size, body, style: "normal", weight: "regular", fill: ink) = text(
  font: "EB Garamond", size: size, style: style, weight: weight, fill: fill, body)
#let C(size, body, fill: accent, tracking: 2pt) = text(
  font: "Cinzel", size: size, fill: fill, tracking: tracking, body)
// lines set one under another, each gap given
#let lines(align-to: left, ..parts) = stack(dir: ttb, ..parts.pos().map(x =>
  if type(x) == length { v(x) } else { align(align-to, x) }))
#let rule-with-lozenge = grid(columns: (1fr, auto, 1fr), column-gutter: 5pt, align: horizon,
  line(length: 100%, stroke: 0.6pt + accent), text(fill: accent, size: 8pt)[◆],
  line(length: 100%, stroke: 0.6pt + accent))

// verse: Heb 4:9, the Classic in the KJV, the Modern in its glossary's BSB wording (cover-modern.typ)
#let front(edition, verse) = box(width: 5.5in, height: 8.5in, {
  let label = if edition != none { (0.16in, C(8pt, tracking: 2.5pt)[#edition]) } else { () }
  place(top + left, dx: 0.6in, dy: 0.5in, box(width: 2.6in,
    grid(columns: (1fr, auto, 1fr), column-gutter: 8pt, align: horizon,
      line(length: 100%, stroke: 0.5pt + accent),
      C(7pt, tracking: 2.2pt)[On the Lord’s Day],
      line(length: 100%, stroke: 0.5pt + accent))))
  place(top + left, dx: 0.55in, dy: 1.15in, lines(
    G(36pt, style: "italic")[A Day of], 0.16in,
    G(48pt, weight: "medium")[Sacred], 0.12in,
    G(170pt, weight: "medium", fill: accent)[Rest]))
  place(top + left, dx: 0.6in, dy: 5.0in, box(width: 4.3in, lines(
    rule-with-lozenge, 0.14in,
    G(13.5pt, style: "italic", fill: soft)[#verse],
    0.12in,
    C(6.5pt, tracking: 1.2pt)[Hebrews 4:9])))
  place(top + right, dx: -0.55in, dy: 5.85in, lines(align-to: right,
    C(22pt, fill: ink, tracking: 9pt)[John], 0.14in,
    C(22pt, fill: ink, tracking: 9pt)[Owen], ..label))
})

// edition: the Modern English edition's label (cover-modern.typ), set under the author: the house
// title block, which would carry it, is not used here
#let cover(edition: none, back: none, verse: [There remaineth therefore a Sabbatism for the people of God.]) = plate-cover(
  ground: ground,
  trim-width: 5.5in,
  trim-height: 8.5in,
  seal: press-seal,
  title: [], author: [], title-y: -6in,
  art: front(edition, verse),
  spine-title: [A Day of Sacred Rest],
  spine-author: [Owen],
  pages: 285,
  ink: ink,
  accent: accent,
  label: accent,
  paper: ground,
  // the Modern gives its own wording of the passage (cover-modern.typ)
  epigraph: if back != none { back } else [
    That #emph[God appointed this day, to teach us, that as he rested therein, so we should seek
    after rest in him here, and look on this day as a pledge of eternal rest with him hereafter.]
  ],
  epigraph-source: [A Day of Sacred Rest, the Sixth Exercitation],
)

#cover()
