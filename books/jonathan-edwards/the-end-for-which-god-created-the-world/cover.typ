#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.16.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (see scripts/plate_cover.typ). The picture
// is Edwards's own figure in Chapter I, Section II: the root and stock of a tree sending forth its sap and
// life into its buds, leaves and fruits. Vector, drawn here in Typst, opaque throughout.
// ./fgb build gives the cover its interior's page count and trim; `pages` is only for compiling it alone.
#let ground = rgb("#43304F")   // aubergine
#let ink = rgb("#F3ECDD")
#let gold = rgb("#E0B45C")
#let bark = rgb("#C9B8C4")
#let leaf = rgb("#9DB98A")
#let leaf-2 = rgb("#C4D3A0")
#let tw = float(sys.inputs.at("trim-width", default: "5.5")) * 1in
#let th = float(sys.inputs.at("trim-height", default: "8.5")) * 1in

// one limb: a tapering stroke that forks; leaves and fruit at the tips
#let limb(x, y, a, l, w, d, seed) = {
  let bend = (calc.rem(seed * 37, 11) - 5) * 1.6deg
  let (x1, y1) = (x + l * calc.cos(a), y - l * calc.sin(a))
  place(top + left, curve(stroke: (paint: bark, thickness: w, cap: "round"),
    curve.move((x, y)),
    curve.quad((x + l * 0.5 * calc.cos(a + bend), y - l * 0.5 * calc.sin(a + bend)), (x1, y1))))
  if d == 0 {
    for k in range(3) {
      let b = a + (k - 1) * 48deg
      let (lx, ly) = (x1 + 0.085in * calc.cos(b), y1 - 0.085in * calc.sin(b))
      place(top + left, dx: lx - 0.075in, dy: ly - 0.036in,
        rotate(-b, ellipse(width: 0.15in, height: 0.072in, fill: if calc.rem(seed + k, 2) == 0 { leaf } else { leaf-2 })))
    }
    if calc.rem(seed, 5) == 0 { place(top + left, dx: x1 - 0.05in, dy: y1 - 0.02in, circle(radius: 0.052in, fill: gold)) }
  } else {
    let s = 21deg + calc.rem(seed * 13, 7) * 1.5deg
    limb(x1, y1, a + s, l * 0.80, w * 0.66, d - 1, seed * 2 + 1)
    limb(x1, y1, a - s, l * 0.80, w * 0.66, d - 1, seed * 2 + 2)
  }
}
#let root(x, y, a, l, w, d, seed) = {
  let (x1, y1) = (x + l * calc.cos(a), y - l * calc.sin(a))
  place(top + left, curve(stroke: (paint: bark, thickness: w, cap: "round"),
    curve.move((x, y)), curve.quad((x + l * 0.6 * calc.cos(a), y - l * 0.25 * calc.sin(a)), (x1, y1))))
  if d > 0 {
    root(x1, y1, a + 17deg, l * 0.66, w * 0.55, d - 1, seed + 1)
    root(x1, y1, a - 19deg, l * 0.66, w * 0.55, d - 1, seed + 2)
  }
}
#let art = box(width: tw, height: th, {
  let (cx, base) = (tw / 2, 5.62in)
  for (a, l) in ((200deg, 0.50in), (232deg, 0.42in), (270deg, 0.40in), (308deg, 0.42in), (340deg, 0.50in)) {
    root(cx, base - 0.02in, a, l, 5pt, 2, 1)
  }
  limb(cx, base, 90deg, 0.72in, 11pt, 6, 1)
})

// edition, epigraph: the Modern English edition's label and its wording of the back (cover-modern.typ)
#let cover(edition: none, epigraph: [
  The beams of glory come from God, and are something of God, and are refunded back again to their
  original. So that the whole is of God, and in God, and to God; and God is the beginning, middle and
  end~in~this~affair.
]) = plate-cover(
  edition: edition,
  trim-width: tw,
  trim-height: th,
  ground: ground,
  art: place(top + left, art),
  title-y: 0.85in,
  seal: press-seal,
  title: [The End for Which],
  tail: box(inset: (top: 0.17in))[God Created the World],
  spine-title: [The End for Which God Created the World],
  author: [Jonathan Edwards],
  spine-author: [Edwards],
  title-size: 28pt,
  pages: 190,
  ink: ink,
  accent: gold,
  label: gold,
  paper: rgb("#34253E"),
  epigraph: epigraph,
  epigraph-source: [Chapter II, Section VII],
)

#cover()
