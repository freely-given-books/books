#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (scripts/plate_cover.typ), one of
// the four sabbath books (Gouge, Shepard, Bunyan, Owen; the editor's scheme of 2026-12-09, card
// #260, mock-ups in work/sabbath-series/cover/): each sets its own title, no house title block, on
// a pale ground of its own with one accent, under the series line "On the Lord's Day". Shepard's is
// type only, a ruled title page: a double rule round the front, "THESES" spaced between rules,
// "Sabbaticae" large in mulberry italic, a double rule, the 1650 title's "Or, The Doctrine of the
// Sabbath", the author under a rule; warm stone (chosen over morning blue, "cold, not restful",
// and dusk lavender). The back quotes the title page's motto, as the edition gives it
// (theses-sabbaticae.typ, preface).
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself.
#let ground = rgb("#EAE2D9")     // warm stone
#let accent = rgb("#7A4A5E")     // mulberry
#let ink = rgb("#26232E")

#let G(size, body, style: "normal", weight: "regular", fill: ink) = text(
  font: "EB Garamond", size: size, style: style, weight: weight, fill: fill, body)
#let C(size, body, fill: accent, tracking: 2pt) = text(
  font: "Cinzel", size: size, fill: fill, tracking: tracking, body)
#let lines(align-to: left, ..parts) = stack(dir: ttb, ..parts.pos().map(x =>
  if type(x) == length { v(x) } else { align(align-to, x) }))
#let ruled(body, gutter: 12pt, stroke: 0.6pt) = grid(columns: (1fr, auto, 1fr),
  column-gutter: gutter, align: horizon,
  line(length: 100%, stroke: stroke + accent), body, line(length: 100%, stroke: stroke + accent))

// or-line: the "Or," over the subtitle, which the Modern drops (its title "Theses Sabbaticae: The
// Doctrine of the Sabbath", card #263)
#let front(edition, or-line) = box(width: 5.5in, height: 8.5in, {
  let label = if edition != none { (0.22in, C(8pt, tracking: 2.5pt)[#edition]) } else { () }
  let gap = if edition != none { 1.08in } else { 1.3in }
  place(top + left, dx: 0.32in, dy: 0.32in, rect(width: 4.86in, height: 7.86in, stroke: 1.1pt + accent))
  place(top + left, dx: 0.39in, dy: 0.39in, rect(width: 4.72in, height: 7.72in, stroke: 0.35pt + accent))
  place(top + center, dy: 0.65in, box(width: 3.0in,
    ruled(C(7pt, tracking: 2.2pt)[On the Lord’s Day], gutter: 8pt, stroke: 0.5pt)))
  place(top + center, dy: 1.4in, box(width: 4.4in, lines(align-to: center,
    ruled(C(28pt, fill: ink, tracking: 10pt)[Theses]),
    0.2in,
    G(76pt, style: "italic", fill: accent)[Sabbaticae],
    0.25in,
    line(length: 100%, stroke: 0.6pt + accent), 0.05in, line(length: 100%, stroke: 0.3pt + accent),
    0.35in,
    // the Modern keeps the line's height, so the author stays where the Classic has it
    if or-line { G(15pt, style: "italic")[Or,] } else { hide(G(15pt, style: "italic")[Or,]) }, 0.1in,
    C(12.5pt, fill: ink, tracking: 3.5pt)[The Doctrine of the Sabbath],
    ..label,
    gap,
    ruled(text(fill: accent, size: 8pt)[◆], gutter: 6pt, stroke: 0.5pt), 0.35in,
    C(17pt, fill: ink, tracking: 7pt)[Thomas Shepard])))
})

// edition: the Modern English edition's label (cover-modern.typ), set under the title: the house
// title block, which would carry it, is not used here
// back: the Modern's own wording of the motto (cover-modern.typ, §8.5)
#let cover(edition: none, or-line: true, back: none) = plate-cover(
  ground: ground,
  trim-width: 5.5in,
  trim-height: 8.5in,
  seal: press-seal,
  title: [], author: [], title-y: -6in,
  art: front(edition, or-line),
  // the spine mark (MODERN-ENGLISH-RULES §8.5); the house title block that would also carry it is set off the page
  edition: edition,
  spine-title: [Theses Sabbaticae],
  spine-author: [Shepard],
  pages: 300,
  ink: ink,
  accent: accent,
  label: accent,
  paper: ground,
  epigraph: if back != none { back } else [
    #emph[If ye hallow the Sabbath to do no work therein, then shall there enter into the gates of
    this city kings and princes.]
  ],
  epigraph-source: [Jeremiah 17:24–25, on the title page of 1650],
)

#cover()
