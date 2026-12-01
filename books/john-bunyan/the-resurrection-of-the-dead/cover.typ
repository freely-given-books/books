#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// PROVISIONAL cover (2026-12-01), so the book builds: the plate design with no picture, as
// Mortification, set from the book's own words. Bunyan's four particulars of the rising of the
// just (1 Cor 15:42-44, chapter 3), "raised" in gold. The proposed picture (Bunyan's corn of
// wheat, sown dead and rising a full ear, chapter 3) waits for the editor's art; the ground's
// colour (dark soil, wheat gold) is the editor's to choose. The back quotes the same chapter.
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself.
#let ground = rgb("#2B2619")
#let ink = rgb("#F1ECE2")
#let gold = rgb("#D9B25E")

// opaque: the ink mixed with the ground it sits on, not transparent (Lulu flattens
// transparency into image tiles: scripts/plate_cover.typ)
#let cover(edition: none) = plate-cover(
  edition: edition,
  ground: ground,
  art: box(width: 5.5in, height: 8.5in, {
    let plain(body) = text(font: DISPLAY, size: 14pt, tracking: 0.1em,
      fill: color.mix((ink, 65%), (ground, 35%)), body)
    let gilt(body) = text(font: DISPLAY, weight: "bold", size: 16pt,
      tracking: 0.12em, fill: gold, body)
    place(dx: 0.5in, dy: 3.35in, box(width: 4.5in, {
      set align(center)
      set par(leading: 0.6em, spacing: 0pt)
      for (sown, raised) in (("in corruption", "in incorruption"), ("in dishonor", "in glory"),
                             ("in weakness", "in power"), ("a natural body", "a spiritual body")) {
        plain[It is sown #sown;] + linebreak()
        gilt[it is raised #raised.]
        v(0.16in)
      }
      v(0.06in)
      caps([1 Corinthians xv. 42–44], 9pt, color.mix((gold, 80%), (ground, 20%)), tracking: 0.25em)
    }))
  }),
  title-y: 0.85in,
  seal: press-seal,
  title: [The Resurrection],
  tail: [of the Dead],
  subtitle: [
    and Eternal Judgment: \
    the Truth of the Resurrection of the Bodies, \
    Both of Good and Bad, at the Last Day
  ],
  author: [John Bunyan],
  spine-title: [The Resurrection of the Dead],
  spine-author: [Bunyan],
  pages: 140,
  ink: ink,
  accent: gold,
  label: gold,
  paper: rgb("#1F1B11"),
  // chapter 3, quoted from chapters/typ
  epigraph: [
    First, it is sown a dead corn, it is raised a living one. Secondly, it is
    sown dry, and without comeliness, it riseth green and beautiful. Thirdly,
    it is sown a single corn, it riseth a full ear. Fourthly, it is sown in its
    husk, but in its rising it leaveth that husk behind it.
  ],
  epigraph-source: [From Chapter 3],
)

#cover()
