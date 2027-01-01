#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.16.0": press-seal

// Full-wrap paperback cover in the Common Weal Press plate design (see
// scripts/plate_cover.typ). The picture is the sermon's last prayer for the
// people who had dismissed him: "May you have truly a burning and shining light
// set up in this candlestick." One brass candlestick with its candle lit, on a
// plain table. Vector, drawn here in Typst; the candlestick stands above the
// title, which sits low on the front (unlike the other Edwards sermons).
// Opaque throughout: every tint is a colour mixed with the ground, never alpha.
//
// At under 130 pages the spine carries nothing.
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself.
#let ground = rgb("#5B2A2B")   // brick red
#let ink = rgb("#F4E9D4")
#let gold = rgb("#E4B45C")
#let brass = rgb("#C99540")
#let brass-light = rgb("#EBC77C")
#let brass-dark = rgb("#8E6024")
#let wax = rgb("#F3E8CF")
#let wax-dark = rgb("#D5C29B")
#let tw = float(sys.inputs.at("trim-width", default: "4.25")) * 1in
#let th = float(sys.inputs.at("trim-height", default: "6.875")) * 1in

#let cx = tw / 2
#let foot = 3.62in      // where the candlestick stands

// a turned shape, symmetrical about the middle: (half-width, height above the foot) pairs, lit from the left
#let brass-fill = gradient.linear((brass-dark, 0%), (brass, 18%), (brass-light, 34%), (brass, 55%), (brass-dark, 100%))
#let turned(pts, fill: brass-fill) = {
  let l = pts.map(((w, y)) => (cx - w, foot - y))
  let r = pts.rev().map(((w, y)) => (cx + w, foot - y))
  place(top + left, polygon(fill: fill, ..l, ..r))
}

#let art = box(width: tw, height: th, {
  // the light round the flame: rings of the ground's own colour, warmer toward the middle
  let fy = foot - 2.62in
  for i in range(60) {
    let s = i / 59                       // 0 at the rim, 1 by the flame
    let r = 1.0in - 0.78in * s
    let a = 40% * s * s
    place(top + left, dx: cx - r, dy: fy - r, circle(radius: r, fill: color.mix((gold, a), (ground, 100% - a))))
  }
  // the table: one line of shadow under the foot
  place(top + left, dx: cx - 0.95in, dy: foot - 0.05in, ellipse(width: 1.9in, height: 0.13in, fill: color.mix((rgb("#1E0C0C"), 45%), (ground, 55%))))
  // the foot, the stem, the drip pan and the socket
  turned(((0.72in, 0in), (0.72in, 0.05in), (0.60in, 0.11in), (0.40in, 0.17in), (0.20in, 0.24in), (0.11in, 0.32in)))
  turned(((0.11in, 0.31in), (0.17in, 0.36in), (0.17in, 0.41in), (0.08in, 0.46in), (0.07in, 0.58in), (0.10in, 0.72in),
          (0.16in, 0.84in), (0.17in, 0.92in), (0.11in, 1.01in), (0.07in, 1.07in), (0.14in, 1.11in), (0.14in, 1.15in), (0.08in, 1.19in)))
  turned(((0.08in, 1.18in), (0.20in, 1.21in), (0.40in, 1.26in), (0.42in, 1.30in), (0.15in, 1.30in)))
  turned(((0.15in, 1.29in), (0.17in, 1.33in), (0.15in, 1.50in), (0.18in, 1.54in), (0.18in, 1.57in)))
  // the candle, a run of wax down its side
  place(top + left, dx: cx - 0.125in, dy: foot - 2.36in, rect(width: 0.25in, height: 0.80in, radius: (top: 0.03in),
    fill: gradient.linear((wax-dark, 0%), (wax, 30%), (wax, 60%), (wax-dark, 100%))))
  place(top + left, dx: cx + 0.06in, dy: foot - 2.33in, rect(width: 0.06in, height: 0.34in, radius: 0.03in, fill: wax))
  // the wick and the flame
  place(top + left, dx: cx - 0.01in, dy: foot - 2.45in, rect(width: 0.02in, height: 0.1in, fill: rgb("#3A1D12")))
  let flame(w, h, base, fill) = place(top + left, curve(
    fill: fill,
    curve.move((cx, base)),
    curve.cubic((cx - w * 1.25, base - h * 0.08), (cx - w * 0.75, base - h * 0.55), (cx, base - h)),
    curve.cubic((cx + w * 0.75, base - h * 0.55), (cx + w * 1.25, base - h * 0.08), (cx, base)),
    curve.close(),
  ))
  flame(0.135in, 0.46in, foot - 2.385in, rgb("#F0B23E"))
  flame(0.085in, 0.31in, foot - 2.40in, rgb("#FFF0BE"))
})

// the back's words; the Modern English cover (cover-modern.typ) gives its own wording
#let classic-epigraph = [
  May you have truly a burning and shining light set up in this candlestick;
  and may you, not only for a season, but during his whole life, and that a
  long life, be willing to rejoice in his light.
]

// edition: the Modern English edition's label
#let cover(edition: none, epigraph: classic-epigraph) = plate-cover(
  edition: edition,
  trim-width: tw,
  trim-height: th,
  ground: ground,
  // a little smaller and higher on the Modern English cover, so its label clears the seal
  art: if edition == none { place(top + left, dx: tw * 0.05, dy: -0.06in, scale(90%, origin: top + left, art)) }
       else { place(top + left, dx: tw * 0.1, dy: -0.02in, scale(80%, origin: top + left, art)) },
  title-y: if edition == none { 3.5in } else { 3.13in },
  seal: press-seal,
  title: [A Farewell],
  tail: [#v(0.07in)Sermon],   // a little air under "A Farewell"
  subtitle: [Preached at Northampton, June 22, 1750],
  author: [Jonathan Edwards],
  spine-author: [Edwards],
  title-size: 27pt,
  pages: 70,
  ink: ink,
  accent: gold,
  label: gold,
  paper: rgb("#3E1A1B"),
  epigraph: epigraph,
  epigraph-source: [A Farewell Sermon],
)

#cover()
