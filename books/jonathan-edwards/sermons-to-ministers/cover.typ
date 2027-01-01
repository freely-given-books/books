#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.16.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (see
// scripts/plate_cover.typ). The picture is the text of the last sermon, John
// 13: the basin and ewer with which Christ washed his disciples' feet, the
// towel laid over the basin's edge; the minister's pattern. Vector, drawn here
// in Typst; the vessels stand on the front under the title, clear of the press seal.
// Opaque throughout: every tint is a colour mixed with the ground, never alpha.
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself.
#let ground = rgb("#1F4A4F")   // deep sea green
#let ink = rgb("#F1EBDC")
#let copper = rgb("#D99A6C")
#let pew = rgb("#AEB9B6")
#let pew-light = rgb("#E2E8E4")
#let pew-dark = rgb("#5F7274")
#let linen = rgb("#F3EBD9")
#let linen-dark = rgb("#CDBF9F")
#let tw = float(sys.inputs.at("trim-width", default: "5.5")) * 1in
#let th = float(sys.inputs.at("trim-height", default: "8.5")) * 1in

#let metal = gradient.linear((pew-dark, 0%), (pew, 20%), (pew-light, 36%), (pew, 58%), (pew-dark, 100%))
#let foot = 6.35in

// a turned shape, symmetrical about `cx`: (half-width, height above the foot) pairs
#let turned(cx, pts, fill: metal) = {
  let l = pts.map(((w, y)) => (cx - w, foot - y))
  let r = pts.rev().map(((w, y)) => (cx + w, foot - y))
  place(top + left, polygon(fill: fill, ..l, ..r))
}
#let shape(fill, ..c) = place(top + left, curve(fill: fill, ..c, curve.close(mode: "straight")))

#let art = box(width: tw, height: th, {
  let bx = tw / 2 - 0.42in    // the basin's middle
  let ex = tw / 2 + 1.22in    // the ewer's
  // the shadow on the floor
  place(top + left, dx: bx - 1.3in, dy: foot - 0.09in, ellipse(width: 3.9in, height: 0.22in, fill: rgb("#153438")))
  // the ewer: handle first, then the turned body, then the lip
  place(top + left, curve(stroke: (paint: pew-dark, thickness: 0.085in, cap: "round"),
    curve.move((ex + 0.17in, foot - 1.98in)),
    curve.cubic((ex + 0.75in, foot - 2.15in), (ex + 0.80in, foot - 1.25in), (ex + 0.40in, foot - 0.95in))))
  shape(metal,
    curve.move((ex - 0.27in, foot)),
    curve.line((ex + 0.27in, foot)),
    curve.cubic((ex + 0.27in, foot - 0.10in), (ex + 0.14in, foot - 0.12in), (ex + 0.14in, foot - 0.20in)),
    curve.cubic((ex + 0.62in, foot - 0.45in), (ex + 0.55in, foot - 1.15in), (ex + 0.17in, foot - 1.50in)),
    curve.cubic((ex + 0.12in, foot - 1.72in), (ex + 0.16in, foot - 1.90in), (ex + 0.24in, foot - 2.10in)),
    curve.line((ex - 0.40in, foot - 2.20in)),
    curve.cubic((ex - 0.22in, foot - 1.98in), (ex - 0.13in, foot - 1.75in), (ex - 0.17in, foot - 1.50in)),
    curve.cubic((ex - 0.55in, foot - 1.15in), (ex - 0.62in, foot - 0.45in), (ex - 0.14in, foot - 0.20in)),
    curve.cubic((ex - 0.14in, foot - 0.12in), (ex - 0.27in, foot - 0.10in), (ex - 0.27in, foot)))
  place(top + left, line(start: (ex - 0.17in, foot - 1.50in), end: (ex + 0.17in, foot - 1.50in), stroke: 1.4pt + pew-dark))
  // the basin: foot, bowl, rim, the water inside
  turned(bx, ((0.50in, 0in), (0.44in, 0.08in), (0.36in, 0.14in), (0.36in, 0.2in)))
  shape(metal,
    curve.move((bx - 1.25in, foot - 0.92in)),
    curve.cubic((bx - 1.15in, foot - 0.45in), (bx - 0.75in, foot - 0.16in), (bx - 0.30in, foot - 0.16in)),
    curve.line((bx + 0.30in, foot - 0.16in)),
    curve.cubic((bx + 0.75in, foot - 0.16in), (bx + 1.15in, foot - 0.45in), (bx + 1.25in, foot - 0.92in)))
  place(top + left, dx: bx - 1.34in, dy: foot - 1.13in, ellipse(width: 2.68in, height: 0.42in, fill: pew-light))
  place(top + left, dx: bx - 1.22in, dy: foot - 1.085in, ellipse(width: 2.44in, height: 0.32in, fill: pew-dark))
  place(top + left, dx: bx - 1.10in, dy: foot - 1.02in, ellipse(width: 2.2in, height: 0.245in, fill: rgb("#7FA9AC")))
  // the towel over the near rim, with two copper stripes
  let l = bx - 0.86in
  shape(linen,
    curve.move((l, foot - 1.03in)),
    curve.cubic((l + 0.2in, foot - 1.10in), (l + 0.5in, foot - 1.06in), (l + 0.72in, foot - 0.97in)),
    curve.cubic((l + 0.75in, foot - 0.6in), (l + 0.70in, foot - 0.3in), (l + 0.74in, foot + 0.06in)),
    curve.cubic((l + 0.5in, foot + 0.12in), (l + 0.25in, foot + 0.02in), (l - 0.02in, foot + 0.07in)),
    curve.cubic((l + 0.03in, foot - 0.3in), (l - 0.03in, foot - 0.7in), (l, foot - 1.03in)))
  for (x, a) in ((0.2in, 0.88in), (0.44in, 0.84in), (0.6in, 0.78in)) {
    place(top + left, curve(stroke: 1.3pt + linen-dark,
      curve.move((l + x, foot - a)),
      curve.cubic((l + x + 0.03in, foot - 0.5in), (l + x - 0.03in, foot - 0.35in), (l + x + 0.01in, foot - 0.02in))))
  }
  for d in (0.12in, 0.20in) {
    place(top + left, curve(stroke: 2.4pt + copper,
      curve.move((l + 0.00in, foot - d + 0.04in)),
      curve.cubic((l + 0.25in, foot - d - 0.01in), (l + 0.5in, foot - d + 0.09in), (l + 0.715in, foot - d + 0.03in))))
  }
})

#let classic-epigraph = [
  Ministers should be animated in this work by a great love to the souls of
  men … They should exercise a meek and condescending spirit to the mean and
  weak and poor, and should as it were wash the feet of Christ's disciples;
  considering how Christ condescended to them.
]

// edition: the Modern English edition's label
#let cover(edition: none, epigraph: classic-epigraph) = plate-cover(
  edition: edition,
  trim-width: tw,
  trim-height: th,
  ground: ground,
  art: place(top + left, art),
  title-y: 1.0in,
  seal: press-seal,
  title: [Sermons],
  // a little air under "Sermons" on the Modern English cover; the Classic's stands as it was
  tail: if edition == none { [to Ministers] } else { [#v(0.07in)to Ministers] },
  subtitle: [Four Sermons, 1743–1749],
  author: [Jonathan Edwards],
  spine-author: [Edwards],
  title-size: 36pt,
  pages: 170,
  ink: ink,
  accent: copper,
  label: copper,
  paper: rgb("#16363A"),
  epigraph: epigraph,
  epigraph-source: [Christ the Great Example of Gospel Ministers],
)

#cover()
