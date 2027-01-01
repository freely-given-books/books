// The covers of the early church fathers (the editor, 2026-12-28, D-135): one design for the whole block, on
// plate_cover.typ. Cream paper, dark ink, the title on a deep band that runs round the spine and back, an old
// engraving below it, faded into the paper. Only the band's colour and the picture change. The colour is the
// group's:
//   early      brown     the fathers before Nicaea (Apostolic Fathers, Justin, Irenaeus)
//   greek      blue      the later Greek fathers (Athanasius, Basil, Chrysostom)
//   latin      green     the later Latin fathers (Gregory, Ambrose, Leo)
//   augustine  wine red  Augustine
// Each picture is made by the book's art/fade.py with the INK and GROUND below, so its edge is the paper.
// The smallest type is 9pt; the press's name is an outline drawing (Lulu's checker).
#import "plate_cover.typ": plate-cover, diamond-rule

#let GROUND = rgb("#F1E9D7")
#let INK = rgb("#2A2320")
#let BANDS = (early: rgb("#5A3A22"), greek: rgb("#24415A"), latin: rgb("#2F4A38"), augustine: rgb("#6E2B2B"))
#let ON-BAND = rgb("#F6F0E1")
#let RULE = rgb("#E9DDBF")
#let BAND-HEIGHT = 2.375in

#let fathers-cover(
  group: "early",
  by: [],             // the line over the title: the author, or the writers in the book
  title: (),          // the title's lines, each set at one size
  title-size: 31pt,
  label: [],          // what edition it is, under the title
  plate: none,        // read("art/plate.png", encoding: none)
  plate-width: 5.75in, // a tall picture is set narrower, centred, to stand clear of the press's seal
  plate-height: 4.5in,
  plate-dy: 2.36in,
  spine-title: none,
  spine-volume: none, // a volume of a set: its Roman numeral, upright under the title on the spine
  spine-author: none, // none: `by`; false: the title alone
  ..rest,
) = {
  let band = BANDS.at(group)
  let front = box(width: 5.5in, height: 8.5in, place(top + center, dy: 0.5in, align(center, stack(dir: ttb,
    text(font: "EB Garamond", size: 10pt, tracking: 0.3em, fill: RULE, upper(by)),
    v(0.14in),
    diamond-rule(RULE, drawn: true),
    v(0.16in),
    ..title.map(l => text(font: "Cinzel", weight: "bold", size: title-size, fill: ON-BAND, l)).intersperse(v(0.12in)),
    v(0.17in),
    box(stroke: (top: 0.6pt + RULE, bottom: 0.6pt + RULE), inset: (x: 0.05in, y: 0.065in),
      text(font: "EB Garamond", size: 9pt, tracking: 0.26em, fill: RULE, upper(label))),
  ))))
  plate-cover(
    plate: plate,
    plate-at: (dx: if plate-width == 5.75in { 0in } else { (5.5in - plate-width) / 2 }, dy: plate-dy, width: plate-width, height: plate-height),
    ground: GROUND,
    band: (height: BAND-HEIGHT, fill: band, text: ON-BAND, accent: RULE),
    title: [], author: [], title-y: -6in,
    art: front,
    spine-title: {
      if spine-title != none { spine-title } else { title.join([ ]) }
      if spine-volume != none {
        h(2.2em)
        context box(baseline: measure(spine-volume).width / 2 - 0.326em.to-absolute(), rotate(-90deg, reflow: true, spine-volume))
      }
    },
    spine-author: if spine-author != none { spine-author } else { by },
    ink: INK, accent: band, label: band, paper: rgb("#F3EDE0"),
    drawn-diamonds: true,
    ..rest,
  )
}
