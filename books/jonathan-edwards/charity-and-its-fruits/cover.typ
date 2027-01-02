#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.16.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (see scripts/plate_cover.typ). The picture
// is Edwards's own figure in the last lecture, Heaven a World of Love: "Every saint in heaven is as a flower in
// that garden of God". Vector, drawn here in Typst, opaque throughout.
// ./fgb build gives the cover its interior's page count and trim; `pages` is only for compiling it alone.
#let ground = rgb("#2C5688")   // cornflower blue
#let ink = rgb("#F7F1E3")
#let gold = rgb("#F2C14E")
#let rose = rgb("#E58C8A")
#let rose-dark = rgb("#C4605F")
#let white = rgb("#F4EFE4")
#let white-dark = rgb("#CFD3DA")
#let lilac = rgb("#B9A3D6")
#let lilac-dark = rgb("#8E78B5")
#let leaf = rgb("#7FB08A")
#let leaf-2 = rgb("#5A9170")
#let tw = float(sys.inputs.at("trim-width", default: "6")) * 1in
#let th = float(sys.inputs.at("trim-height", default: "9")) * 1in
#let foot = 6.62in

#let at(x, y, body) = place(top + left, dx: x, dy: y, body)
// a petal: a pointed oval from the origin, `l` long and `w` wide, turned to angle `a`
#let petal(x, y, a, l, w, fill) = {
  let p(u, v) = (x + u * calc.cos(a) - v * calc.sin(a), y - u * calc.sin(a) - v * calc.cos(a))
  place(top + left, curve(fill: fill, curve.move(p(0in, 0in)),
    curve.cubic(p(l * 0.25, w * 0.75), p(l * 0.8, w * 0.6), p(l, 0in)),
    curve.cubic(p(l * 0.8, -w * 0.6), p(l * 0.25, -w * 0.75), p(0in, 0in)), curve.close(mode: "straight")))
}
#let stem(x, h, lean, c) = place(top + left, curve(stroke: (paint: c, thickness: 2.6pt, cap: "round"),
  curve.move((x, foot)), curve.quad((x, foot - h * 0.55), (x + lean, foot - h))))
#let leaves(x, h, s, c) = {
  petal(x, foot - h * 0.12, 90deg - s * 34deg, h * 0.5, 0.15in, c)
  petal(x, foot - h * 0.05, 90deg + s * 40deg, h * 0.4, 0.14in, c)
}
#let daisy(x, y, r, c, d, eye) = {
  for k in range(12) { petal(x, y, k * 30deg, r, r * 0.34, if calc.even(k) { c } else { d }) }
  at(x - r * 0.3, y - r * 0.3, circle(radius: r * 0.3, fill: eye))
}
#let tulip(x, y, r, c, d) = {
  petal(x, y + r * 0.7, 112deg, r * 1.75, r * 0.95, d)
  petal(x, y + r * 0.7, 68deg, r * 1.75, r * 0.95, d)
  petal(x, y + r * 0.75, 90deg, r * 1.65, r * 1.0, c)
}
#let bell(x, y, r, c, d) = for k in range(7) {   // a spike of small bells
  let yy = y + k * r * 0.52
  let s = r * (0.34 + k * 0.05)
  petal(x, yy, 200deg, s * 1.5, s * 0.9, d)
  petal(x, yy, -20deg, s * 1.5, s * 0.9, c)
}
#let art = box(width: tw, height: th, {
  let m = tw / 2
  // (x from the middle, height, lean, kind, size)
  let bed = (
    (-1.72in, 1.34in, -0.06in, "bell", 0.26in), (-1.28in, 1.84in, -0.05in, "daisy", 0.31in),
    (-0.84in, 1.02in, 0.00in, "tulip", 0.23in), (-0.42in, 2.45in, -0.03in, "bell", 0.28in),
    (0.02in, 1.22in, 0.02in, "rose", 0.32in), (0.46in, 2.02in, 0.02in, "tulip", 0.25in),
    (0.88in, 1.04in, 0.00in, "daisy", 0.28in), (1.30in, 2.20in, 0.03in, "bell", 0.27in),
    (1.72in, 1.32in, 0.06in, "tulip", 0.23in),
  )
  for (i, (dx, h, lean, kind, r)) in bed.enumerate() {
    let c = if calc.even(i) { leaf } else { leaf-2 }
    stem(m + dx, h, lean, c)
    leaves(m + dx, h, if calc.even(i) { 1 } else { -1 }, c)
  }
  for (dx, h, lean, kind, r) in bed {
    let (x, y) = (m + dx + lean, foot - h)
    if kind == "daisy" { daisy(x, y, r, white, white-dark, gold) }
    if kind == "rose" { daisy(x, y, r, rose, rose-dark, gold) }
    if kind == "tulip" { tulip(x, y, r, gold, rgb("#D99A2B")) }
    if kind == "bell" { bell(x, y, r, lilac, lilac-dark) }
  }
  // the ground the garden stands in
  place(top + left, line(start: (m - 2.0in, foot), end: (m + 2.0in, foot), stroke: (paint: leaf-2, thickness: 3pt, cap: "round")))
})

// edition, back-words, back-source: set by the Modern English edition (cover-modern.typ)
#let cover(
  edition: none,
  back-words: [
    Every saint in heaven is as a flower in that garden of God, and holy love is the fragrance and sweet odor
    that they all send forth, and with which they fill the bowers of that paradise~above.
  ],
  back-source: [Heaven, a World of Charity, or Love],
) = plate-cover(
  edition: edition,
  trim-width: tw,
  trim-height: th,
  ground: ground,
  art: place(top + left, art),
  title-y: 1.0in,
  seal: press-seal,
  title: [Charity],
  tail: box(inset: (top: 0.17in))[and Its Fruits],
  spine-title: [Charity and Its Fruits],
  author: [Jonathan Edwards],
  spine-author: [Edwards],
  title-size: 42pt,
  pages: 300,
  ink: ink,
  accent: gold,
  label: gold,
  paper: rgb("#21436B"),
  epigraph: back-words,
  epigraph-source: back-source,
)

#cover()
