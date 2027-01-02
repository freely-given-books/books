#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.16.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (see scripts/plate_cover.typ). The picture
// is Edwards's own figure, which two of the discourses use: the scales. In Pressing into the Kingdom of God all
// a man's labor and pains are put in the scale against salvation, "and how little does it subtract"; in
// Justification by Faith Alone his goodness is "a finite on the balance against an infinite". A balance hung
// from the head of the cover: a few small weights high in one pan, the crown low in the other. Vector, drawn
// here in Typst, opaque throughout. The title stands under it, at the left.
// ./fgb build gives the cover its interior's page count and trim; `pages` is only for compiling it alone.
#let ground = rgb("#D9A13B")   // ochre
#let ink = rgb("#2A1B14")
#let red = rgb("#6E1F16")
#let ivory = rgb("#FBF1D8")
#let ivory-dark = rgb("#E6CF9C")
#let tw = float(sys.inputs.at("trim-width", default: "6")) * 1in
#let th = float(sys.inputs.at("trim-height", default: "9")) * 1in

#let seg(a, b, w) = place(top + left, line(start: a, end: b, stroke: (paint: ink, thickness: w, cap: "round")))
#let disc(x, y, r, c, ..s) = place(top + left, dx: x - r, dy: y - r, circle(radius: r, fill: c, ..s))
// a pan hung by three cords from (x, y); gives nothing back: its rim is `drop` below, `r` its half width
#let cords(x, y, drop, r) = {
  for d in (-r, 0in, r) { seg((x, y), (x + d, y + drop), 1.3pt) }
  disc(x, y, 0.05in, ink)
}
#let dish(x, y, r) = {
  place(top + left, curve(fill: ink, curve.move((x - r, y)),
    curve.cubic((x - r * 0.8, y + r * 0.52), (x + r * 0.8, y + r * 0.52), (x + r, y)), curve.close(mode: "straight")))
  seg((x - r - 0.03in, y), (x + r + 0.03in, y), 3pt)
}
// a small round weight with a groove and a ring to lift it by, standing on (x, y)
#let weight(x, y, w, h) = {
  place(top + left, dx: x - 0.05in, dy: y - h - 0.085in, circle(radius: 0.05in, stroke: 1.5pt + red))
  place(top + left, dx: x - w / 2, dy: y - h, rect(width: w, height: h, radius: (top: 0.03in), fill: red))
  place(top + left, line(start: (x - w / 2, y - h * 0.62), end: (x + w / 2, y - h * 0.62), stroke: 1pt + ground))
}
// the crown, standing on (x, y): a band, five points, a pearl on each
#let crown(x, y, w, h) = {
  let b = h * 0.26
  let line-ink = (paint: ink, thickness: 1.5pt, join: "round")
  let tips = ((-0.60, 0.86), (-0.32, 0.98), (0, 1.06), (0.32, 0.98), (0.60, 0.86)).map(((u, v)) => (x + w * u, y - h * v))
  let dips = ((-0.38, 0.5), (-0.15, 0.54), (0.15, 0.54), (0.38, 0.5)).map(((u, v)) => (x + w * u, y - h * v))
  place(top + left, polygon(fill: ivory, stroke: line-ink, (x - w / 2, y - b), tips.at(0), dips.at(0), tips.at(1), dips.at(1),
    tips.at(2), dips.at(2), tips.at(3), dips.at(3), tips.at(4), (x + w / 2, y - b)))
  for t in tips { disc(t.at(0), t.at(1), 0.055in, ivory, stroke: 1.5pt + ink) }
  place(top + left, dx: x - w / 2, dy: y - b, rect(width: w, height: b, fill: ivory-dark, stroke: line-ink))
  for (k, u) in (-0.36, -0.18, 0, 0.18, 0.36).enumerate() {
    let (cx, cy, r) = (x + w * u, y - b / 2, b * 0.27)
    if calc.even(k) { place(top + left, polygon(fill: red, (cx - r, cy), (cx, cy - r * 1.15), (cx + r, cy), (cx, cy + r * 1.15))) }
    else { disc(cx, cy, r * 0.6, ink) }
  }
}

#let art = box(width: tw, height: th, {
  let m = tw / 2
  let pivot = 1.12in
  let tilt = 21deg
  let arm = 1.66in
  let (lx, ly) = (m - arm * calc.cos(tilt), pivot - arm * calc.sin(tilt))
  let (rx, ry) = (m + arm * calc.cos(tilt), pivot + arm * calc.sin(tilt))
  // the hanger, from beyond the head of the cover, and the tongue
  seg((m, -0.2in), (m, pivot - 0.46in), 2.4pt)
  place(top + left, polygon(stroke: (paint: ink, thickness: 2.4pt, join: "round"),
    (m, pivot - 0.46in), (m - 0.13in, pivot - 0.02in), (m + 0.13in, pivot - 0.02in)))
  // the beam, thickest at the pivot
  let n(u, v) = (m + u * calc.cos(tilt) - v * calc.sin(tilt), pivot + u * calc.sin(tilt) + v * calc.cos(tilt))
  place(top + left, polygon(fill: ink, n(-arm, -0.022in), n(0in, -0.075in), n(arm, -0.022in), n(arm, 0.022in),
    n(0in, 0.075in), n(-arm, 0.022in)))
  disc(m, pivot, 0.12in, ink)
  disc(m, pivot, 0.05in, ground)
  // the light pan: all the labor and pains
  cords(lx, ly, 1.42in, 0.66in)
  weight(lx - 0.27in, ly + 1.42in, 0.22in, 0.17in)
  weight(lx + 0.02in, ly + 1.42in, 0.26in, 0.22in)
  weight(lx + 0.29in, ly + 1.42in, 0.18in, 0.13in)
  dish(lx, ly + 1.42in, 0.66in)
  // the heavy pan: the crown
  cords(rx, ry, 1.72in, 0.80in)
  crown(rx, ry + 1.72in, 0.94in, 0.74in)
  dish(rx, ry + 1.72in, 0.80in)
})

// edition, epigraph: the Modern English edition gives its own (cover-modern.typ)
#let classic-epigraph = [
  Put all the labor, and pains, and long continued difficulties and strugglings … in the scale against
  salvation, and how little does it subtract … What is either added or subtracted, is lighter than vanity,
  and a thing worthy of no consideration, when compared with that infinite benefit that is~obtained.
]
#let cover(edition: none, epigraph: classic-epigraph) = plate-cover(
  edition: edition,
  trim-width: tw,
  trim-height: th,
  ground: ground,
  art: place(top + left, art),
  title-y: 4.55in,
  title-align: left,
  seal: press-seal,
  title: box({ set par(leading: 0.5em); [Justification \ by Faith Alone] }),
  tail: box(inset: (top: 0.16in))[and Other Discourses],
  spine-title: [Justification by Faith Alone],
  author: [Jonathan Edwards],
  spine-author: [Edwards],
  title-size: 35pt,
  pages: 260,
  ink: ink,
  accent: red,
  label: ink,
  paper: rgb("#F3D9A0"),
  epigraph: epigraph,
  epigraph-source: [Pressing into the Kingdom of God],
)

#cover()
