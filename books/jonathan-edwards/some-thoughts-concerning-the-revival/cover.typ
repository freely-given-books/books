#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.16.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (see scripts/plate_cover.typ). The picture
// is Edwards's own figure for the revival in Part I: the church as corn, which gradually brings forth its
// fruit, and is first green before it is ripe. One plant of wheat at five ages, from the green blade to the
// full ear. Vector, drawn here in Typst, opaque throughout.
// ./fgb build gives the cover its interior's page count and trim; `pages` is only for compiling it alone.
#let ground = rgb("#7C4428")   // russet
#let ink = rgb("#F8EFDC")
#let gold = rgb("#F0BE55")
#let gold-dark = rgb("#D0922F")
#let tw = float(sys.inputs.at("trim-width", default: "6")) * 1in
#let th = float(sys.inputs.at("trim-height", default: "9")) * 1in
#let foot = 6.62in

// a pointed oval from (x, y), `l` long and `w` wide, turned to angle `a`
#let petal(x, y, a, l, w, fill) = {
  let p(u, v) = (x + u * calc.cos(a) - v * calc.sin(a), y - u * calc.sin(a) - v * calc.cos(a))
  place(top + left, curve(fill: fill, curve.move(p(0in, 0in)),
    curve.cubic(p(l * 0.2, w * 0.7), p(l * 0.75, w * 0.6), p(l, 0in)),
    curve.cubic(p(l * 0.75, -w * 0.6), p(l * 0.2, -w * 0.7), p(0in, 0in)), curve.close(mode: "straight")))
}
// a long blade leaf that arches over to one side (s: 1 right, -1 left)
#let blade(x, y, s, l, h, w, c) = place(top + left, curve(fill: c,
  curve.move((x, y)),
  curve.cubic((x + s * l * 0.15, y - h * 0.9), (x + s * l * 0.6, y - h * 1.15), (x + s * l, y - h * 0.45)),
  curve.cubic((x + s * l * 0.6, y - h * 1.15 + w * 1.3), (x + s * l * 0.3, y - h * 0.7 + w), (x, y + w * 1.2)),
  curve.close(mode: "straight")))
#let stalk(x, h, w, c) = place(top + left, line(start: (x, foot), end: (x, foot - h),
  stroke: (paint: c, thickness: w, cap: "round")))
// an ear: pairs of grains up the stalk, each with its beard
#let ear(x, y, n, g, c, d, beard) = {
  for k in range(n) {
    let yy = y - k * g * 0.56
    let s = 1 - 0.035 * k
    if beard > 0in {
      for a in (68deg, 112deg) {
        place(top + left, line(start: (x, yy - g * 0.4), end: (x + beard * calc.cos(a), yy - g * 0.4 - beard * calc.sin(a)),
          stroke: 0.9pt + d))
      }
    }
    petal(x + 0.01in, yy, 52deg, g * s, g * 0.46 * s, c)
    petal(x - 0.01in, yy, 128deg, g * s, g * 0.46 * s, d)
  }
  petal(x, y - n * g * 0.56 + g * 0.1, 90deg, g * 0.95, g * 0.42, c)
}
#let art = box(width: tw, height: th, {
  let m = tw / 2
  let green = rgb("#A9C06B")
  let green-2 = rgb("#86A352")
  // 1: the blade, just through the ground
  let x = m - 1.72in
  petal(x, foot, 96deg, 0.52in, 0.09in, green)
  petal(x, foot, 62deg, 0.36in, 0.08in, green-2)
  // 2: a tuft of leaves
  let x = m - 0.98in
  petal(x, foot, 91deg, 1.02in, 0.10in, green)
  blade(x, foot - 0.10in, 1, 0.34in, 0.62in, 0.06in, green-2)
  blade(x, foot - 0.04in, -1, 0.30in, 0.44in, 0.06in, green-2)
  // 3: the ear, still green
  let x = m - 0.16in
  let (a, b) = (rgb("#BFCB70"), rgb("#98AC55"))
  stalk(x, 1.55in, 2.6pt, b)
  blade(x, foot - 0.42in, 1, 0.40in, 0.56in, 0.07in, green)
  blade(x, foot - 0.16in, -1, 0.40in, 0.52in, 0.07in, green-2)
  ear(x, foot - 1.42in, 5, 0.21in, a, b, 0in)
  // 4: the ear filling, turning
  let x = m + 0.72in
  let (a, b) = (rgb("#DEC862"), rgb("#B7AA48"))
  stalk(x, 2.0in, 2.8pt, b)
  blade(x, foot - 0.62in, 1, 0.42in, 0.60in, 0.07in, rgb("#B9B858"))
  blade(x, foot - 0.26in, -1, 0.42in, 0.58in, 0.07in, rgb("#9AA650"))
  ear(x, foot - 1.86in, 7, 0.235in, a, b, 0.34in)
  // 5: the full corn in the ear
  let x = m + 1.62in
  stalk(x, 2.3in, 3pt, gold-dark)
  blade(x, foot - 0.84in, 1, 0.38in, 0.52in, 0.07in, gold-dark)
  blade(x, foot - 0.36in, -1, 0.42in, 0.60in, 0.07in, gold-dark)
  ear(x, foot - 2.16in, 9, 0.26in, gold, gold-dark, 0.46in)
  // the ground they stand in
  place(top + left, line(start: (m - 2.05in, foot), end: (m + 2.05in, foot),
    stroke: (paint: rgb("#E3C48F"), thickness: 2.4pt, cap: "round")))
})

// edition and epigraph: the Modern English edition's label and back wording (cover-modern.typ)
#let cover(edition: none, epigraph: [
  There is nothing that the church of God is in Scripture more frequently represented by than vegetables; as a
  tree, a vine, corn, etc.—which gradually bring forth their fruit, and are first green before they are~ripe.
]) = plate-cover(
  edition: edition,
  trim-width: tw,
  trim-height: th,
  ground: ground,
  art: place(top + left, art),
  title-y: 0.8in,
  seal: press-seal,
  title: [Some Thoughts],
  tail: box(inset: (top: 0.17in), { set par(leading: 0.62em); [Concerning the Revival \ in New England] }),
  spine-title: [Some Thoughts Concerning the Revival],
  author: [Jonathan Edwards],
  spine-author: [Edwards],
  title-size: 34pt,
  pages: 300,
  ink: ink,
  accent: gold,
  label: gold,
  paper: rgb("#5C301A"),
  epigraph: epigraph,
  epigraph-source: [Part I],
)

#cover()
