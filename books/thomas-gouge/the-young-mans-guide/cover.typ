#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal
// Full-wrap paperback cover (scripts/plate_cover.typ), type only (the editor, 2026-12-12: after picture
// options from the book were tried and set aside, "a nice plate with no pictures", on the trajectory of the
// editor's own reference): a printer's title page in red and black on cream, after Gouge's of 1676, heavy
// capitals (Cinzel Bold), the subtitle in mixed italic and capitals, drawn lozenge rules and corners. No
// small text anywhere (Lulu's checker): the smallest type is 8.7pt, the press's name an outline drawing,
// the diamonds drawn. The back quotes Psalm 119:9 from the 1676 title page (the Modern: the BSB).
// ./fgb build gives the cover its interior's page count and trim; `pages` is only for compiling it alone.
#let ground = rgb("#F3ECDD")
#let ink = rgb("#1E1A17")
#let red = rgb("#9A2620")
#let I(size, body, fill: ink) = text(font: "EB Garamond", size: size, style: "italic", fill: fill, hyphenate: false, body)
#let B(size, body, fill: ink, tracking: 1pt) = text(font: "Cinzel", weight: "bold", size: size, fill: fill, tracking: tracking, upper(body))
// a lozenge between two rules (drawn, so no symbol font is needed)
#let lozenge(s: 4pt) = box(baseline: -0.5pt, polygon(fill: red, (0pt, s), (s, 0pt), (2*s, s), (s, 2*s)))
#let divider(w: 1.45in) = box(stack(dir: ltr, spacing: 6pt, line(length: w, stroke: 0.9pt + red), lozenge(), line(length: w, stroke: 0.9pt + red)))
#let double(w: 3.1in) = stack(dir: ttb, spacing: 3pt, line(length: w, stroke: 0.7pt + red), line(length: w, stroke: 0.7pt + red))
// corner piece: a small lozenge with two short arms along the inner rule
#let corner = box(width: 0.42in, height: 0.42in, {
  place(top + left, line(length: 0.36in, stroke: 0.9pt + red))
  place(top + left, line(angle: 90deg, length: 0.36in, stroke: 0.9pt + red))
  place(top + left, dx: 0.09in, dy: 0.09in, polygon(fill: red, (0pt, 5pt), (5pt, 0pt), (10pt, 5pt), (5pt, 10pt)))
})
#let front(edition) = box(width: 5.5in, height: 8.5in, {
  place(top + left, dx: 0.34in, dy: 0.34in, rect(width: 4.82in, height: 7.82in, stroke: 2.4pt + red))
  place(top + left, dx: 0.44in, dy: 0.44in, rect(width: 4.62in, height: 7.62in, stroke: 0.7pt + red))
  place(top + left, dx: 0.52in, dy: 0.52in, corner)
  place(top + right, dx: -0.52in, dy: 0.52in, rotate(90deg, corner))
  place(bottom + left, dx: 0.52in, dy: -0.52in, rotate(-90deg, corner))
  place(bottom + right, dx: -0.52in, dy: -0.52in, rotate(180deg, corner))
  place(top + center, dy: 0.86in, align(center, stack(dir: ttb,
    box(stack(dir: ltr, spacing: 10pt, align(horizon, line(length: 0.8in, stroke: 1pt + ink)), B(16pt, tracking: 6pt)[The], align(horizon, line(length: 0.8in, stroke: 1pt + ink)))),
    v(0.2in),
    B(32pt, fill: red, tracking: 0.5pt)[Young Man’s],
    v(0.1in),
    B(66pt, fill: red, tracking: 1.5pt)[Guide],
    v(0.26in), divider(), v(0.26in),
    I(19pt)[through the], v(0.1in),
    B(24pt, tracking: 4pt)[Wilderness], v(0.1in),
    I(19pt)[of this World to the], v(0.1in),
    B(21pt, fill: red, tracking: 1.5pt)[Heavenly Canaan],
    v(0.26in), divider(), v(0.28in),
    I(17.5pt)[Showing him how to carry himself], v(0.1in),
    I(17.5pt)[Christian-like in the whole course of his life],
    v(0.3in), double(), v(0.12in),
    B(17pt, tracking: 6pt)[Thomas Gouge],
    v(0.1in), double(),
    ..if edition != none { (v(0.12in), B(9pt, fill: red, tracking: 3pt)[#edition]) } else { () },
  )))
})
#let cover(edition: none, epigraph-text: none, epigraph-source: none) = plate-cover(
  ground: ground, trim-width: 5.5in, trim-height: 8.5in, seal: press-seal,
  title: [], author: [], title-y: -6in, art: front(edition),
  spine-title: [The Young Man’s Guide], spine-author: [Gouge], pages: 219,
  ink: ink, accent: red, label: red, paper: ground,
  // no small text on the cover (Lulu's checker): the press's name as outlines (art/press-name-*.svg, made by art/press-name.typ
  // at the plates' sizes), the diamonds drawn
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt), back: image("art/press-name-back.svg", height: 4.55pt)),
  drawn-diamonds: true,
  edition: edition,
  // the spine's MODERN ENGLISH mark (5pt at this spine's width) as a drawing too
  edition-art: if edition != none { h => image("art/modern-english-spine.svg", height: h) } else { none },
  epigraph: if epigraph-text != none { epigraph-text } else [Wherewithal shall a young man cleanse his way? by taking heed thereto, according to thy word.],
  epigraph-source: if epigraph-source != none { epigraph-source } else [Psalm 119:9, on the title page of 1676],
)
#cover()
