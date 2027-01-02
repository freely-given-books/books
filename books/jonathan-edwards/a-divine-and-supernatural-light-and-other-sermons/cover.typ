#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.16.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (see scripts/plate_cover.typ) for the
// four sermons. The picture is the title sermon's own: "There is a difference between having a rational
// judgment that honey is sweet, and having a sense of its sweetness". A honeycomb, drawn large and with no
// frame, in the lower half of the front; one drop falling. Vector, drawn here in Typst.
// Opaque throughout: every tint is a colour mixed with the ground, never alpha.
//
// ./fgb build gives the cover its compiled interior's page count and trim; `pages` here is only for
// compiling the cover by itself.
#let ground = rgb("#35223B")   // aubergine
#let ink = rgb("#F2E9DC")
#let gold = rgb("#E0AE4E")
#let honey = rgb("#C98A1E")
#let honey-light = rgb("#F3C961")
#let wax = rgb("#EBD596")
#let tw = float(sys.inputs.at("trim-width", default: "5.5")) * 1in
#let th = float(sys.inputs.at("trim-height", default: "8.5")) * 1in

// a pointy-topped hexagon of circumradius r, centred at (cx, cy)
#let hex(cx, cy, r, fill: none) = place(top + left, polygon(fill: fill, ..range(6).map(i => {
  let a = (60 * i + 30) * 1deg
  (cx + r * calc.cos(a), cy + r * calc.sin(a))
})))

// rows from the top; w = empty wax, h = full of honey
#let rows = ("whhhw", "whhhhw", "hhhhhhh", "whhhhw", "hhhhw", "whhw")
#let comb = box(width: tw, height: th, {
  let r = 0.305in
  let dx = calc.sqrt(3) * r
  let dy = 1.5 * r
  let y0 = 3.5in
  for (j, kinds) in rows.enumerate() {
    for (i, kind) in kinds.clusters().enumerate() {
      let n = kinds.len()
      // each row centred; neighbouring rows differ by one cell, so they interlock
      let cx = tw / 2 + (i - (n - 1) / 2) * dx
      let cy = y0 + j * dy
      let lit = calc.max(0, calc.min(1, 1.1 - j * 0.16 - calc.abs((cx - tw / 2) / 1in) * 0.18))
      hex(cx, cy, r * 0.985, fill: color.mix((wax, 50% + 45% * lit), (ground, 50% - 45% * lit)))
      hex(cx, cy, r * 0.8, fill: if kind == "h" {
        color.mix((honey-light, 15% + 80% * lit), (honey, 85% - 80% * lit))
      } else { color.mix((rgb("#1E1222"), 75%), (ground, 25%)) })
      if kind == "h" {
        place(top + left, dx: cx - r * 0.34, dy: cy - r * 0.46, ellipse(width: r * 0.42, height: r * 0.15,
          fill: color.mix((rgb("#FFF3CF"), 35% + 60% * lit), (honey-light, 65% - 60% * lit))))
      }
    }
  }
  // the drop, from a full cell of the lowest row
  let bx = tw / 2 + dx / 2
  let by = y0 + 5 * dy + r * 0.8
  place(top + left, curve(fill: honey,
    curve.move((bx - 0.03in, by)),
    curve.line((bx + 0.03in, by)),
    curve.cubic((bx + 0.02in, by + 0.2in), (bx + 0.11in, by + 0.3in), (bx + 0.11in, by + 0.42in)),
    curve.cubic((bx + 0.11in, by + 0.57in), (bx - 0.11in, by + 0.57in), (bx - 0.11in, by + 0.42in)),
    curve.cubic((bx - 0.11in, by + 0.3in), (bx - 0.02in, by + 0.2in), (bx - 0.03in, by)),
    curve.close(mode: "straight")))
  place(top + left, dx: bx - 0.065in, dy: by + 0.37in, ellipse(width: 0.05in, height: 0.09in, fill: honey-light))
})

#let classic-epigraph = [
  There is a difference between having a rational judgment that honey is sweet,
  and having a sense of its sweetness. A man may have the former, that knows not
  how honey tastes; but a man can't have the latter unless he has an idea of the
  taste of honey in his mind.
]

// edition: the Modern English edition's label
#let cover(edition: none, epigraph: classic-epigraph) = plate-cover(
  edition: edition,
  trim-width: tw,
  trim-height: th,
  ground: ground,
  art: place(top + left, comb),
  title-y: 0.72in,
  seal: press-seal,
  title: [A Divine and],
  tail: [Supernatural Light],
  subtitle: [and Other Sermons],
  spine-title: [A Divine and Supernatural Light],
  author: [Jonathan Edwards],
  spine-author: [Edwards],
  title-size: 30pt,
  pages: 162,
  ink: ink,
  accent: gold,
  label: gold,
  paper: rgb("#261729"),
  epigraph: epigraph,
  epigraph-source: [A Divine and Supernatural Light],
)

#cover()
