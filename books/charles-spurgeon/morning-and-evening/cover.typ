#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.14.0": press-seal

// The combined Morning and Evening's cover, the ebook's (not printed: the paperbacks are the two
// volumes, cover-vol-1.typ and cover-vol-2.typ), card #243. The plate: the two volumes' gate and
// mountains seen as one day from east to west, dawn on the left with the gate open and Venus low
// in the gold, night on the right with the gate shut and Orion setting over the peaks (from his
// real place on a spring evening facing west, art/stars.py --setting; stars only where the sky is
// dark). Coloured by ChatGPT; art/combined.jpg.
//
// The type crosses from the pale dawn to the dark night: near-black over the dawn, near-white
// where it stands in the night. The editor's choice (2026-12-07): "Morn" and "Eve", the old short
// words, dark, "ing" and "ning" light; the subtitle dark with its last words light. Tried and set
// aside: gold with a dark edge, a dusk band behind the title, the lettering fading along each line
// (a turn mid-letter goes grey on the mid-blue sky), a fade within the n of Evening ("takes away
// from the morn and eve").
#let dark = rgb("#0B1230")
#let light = rgb("#FFFDF6")
#let navy = rgb("#1A2450")

// the spine and back (never printed; the ebook shows the front): the dawn edge's colours
#let ground = (
  (rgb("#8DB6F2"), 0%), (rgb("#C9D9F0"), 25%), (rgb("#FBD7A8"), 38%), (rgb("#E9C9C0"), 42%),
  (rgb("#A9ADCC"), 47%), (rgb("#9DB37E"), 58%), (rgb("#8FAE72"), 100%),
)

// cover(): the Classic's (below); cover-modern.typ calls it with the Modern English label and
// subtitle. The subtitle is Morning by Morning's (cover-vol-1.typ), in two parts: the dark words
// over the dawn, the light ones over the night.
#let cover(
  edition: none,
  subtitle: ([Daily Readings for the Family or ], [the Closet]),
  epigraph: [The morning is the gate of the day, and should be well guarded with prayer.],
  epigraph-source: [From the Preface to Morning by Morning],
) = plate-cover(
  edition: edition,
  plate: read("art/combined.jpg", encoding: none),
  plate-at: (dx: 0in, dy: -0.15in, width: 6.2in, height: 9.3in),
  ground: ground,
  front-ground: rgb("#8FAE72"),
  seal: press-seal,
  title: [#text(fill: dark)[Morn]#text(fill: light)[ing]],
  tail: [#text(fill: dark)[and Eve]#text(fill: light)[ning]],
  title-size: 40pt,
  subtitle: [#text(fill: dark, subtitle.at(0))#text(fill: light, subtitle.at(1))],
  author: text(fill: dark)[C. H. Spurgeon],
  spine-title: [Morning and Evening],
  spine-author: [Spurgeon],
  pages: 380,
  trim-width: 6in,
  trim-height: 9in,
  // the lettering's own fills above win; these colour the rules, the Modern English label
  // (near-black: gold was faint on the pale-to-mid sky) and the seal
  ink: rgb("#F6EEDB"),
  accent: dark,
  label: rgb("#F1E8D2"),
  paper: navy,
  epigraph: epigraph,
  epigraph-source: epigraph-source,
)

#cover()
