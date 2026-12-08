#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.14.0": press-seal

// The combined Morning and Evening's cover, the ebook's (not printed: the paperbacks are the two
// volumes, cover-vol-1.typ and cover-vol-2.typ), card #243. The plate: the two volumes' gate and
// mountains seen as one day from east to west, dawn on the left with the gate open and Venus low
// in the gold, night on the right with the gate shut and Orion setting over the peaks (from his
// real place on a spring evening facing west, art/stars.py --setting; stars only where the sky is
// dark). Coloured by ChatGPT; art/combined.jpg.
//
// The title crosses from the pale dawn to the dark night, so it needs help to read on both:
// `title-style` "edge", gold lettering with a dark edge; "band", a soft dusk band behind the
// title block with cream lettering; "fade", the lettering itself turning from dark ink over the
// dawn to cream over the night, where the sky turns. (--input title-style=edge|band|fade.)
#let style = sys.inputs.at("title-style", default: "fade")

#let navy = rgb("#1A2450")
#let gold = rgb("#F2D58A")
#let cream = rgb("#F6EEDB")
#let edged(body, w: 0.7pt) = text(stroke: w + navy, body)
// "fade": near-black over the dawn, near-white over the night (the fill is the lettering's own,
// as the shared script mixes `ink` for the subtitle).
#let dark = rgb("#0B1230")
#let light = rgb("#FFFDF6")
// the editor's choice (2026-12-07): every word near-black over the dawn, only the endings near-white,
// where they stand in the night
#let ing(stem) = [#text(fill: dark, stem)#text(fill: light)[ing]]
// Morn and Eve, the old short words, dark; "ing" and "ning" light (the editor, 2026-12-07: a
// fade across the n of Evening was tried and "takes away from the morn and eve")
#let eve = [#text(fill: dark)[and Eve]#text(fill: light)[ning]]
// the subtitle: dark over the dawn, turning light where it runs into the night (the sky behind it
// falls through 0.45 at about 0.65 of the title box, art/combined.jpg); --input sub=words keeps
// it dark and sets only its last words light, as the title's endings
#let sub-style = sys.inputs.at("sub", default: "turn")
#let sub-line(body) = block(width: 5in, above: 0pt, below: 0pt, align(center, text(
  fill: gradient.linear((dark, 0%), (dark, 62%), (light, 74%), (light, 100%)), body)))

// the spine and back (never printed; the ebook shows the front): the dawn edge's colours
#let ground = (
  (rgb("#8DB6F2"), 0%), (rgb("#C9D9F0"), 25%), (rgb("#FBD7A8"), 38%), (rgb("#E9C9C0"), 42%),
  (rgb("#A9ADCC"), 47%), (rgb("#9DB37E"), 58%), (rgb("#8FAE72"), 100%),
)

// a dusk band behind the title block: deep violet-blue, fading out above and below (ebook only,
// so its transparency is no print risk)
#let band = rect(width: 6.25in, height: 3.3in, fill: gradient.linear(dir: ttb,
  (rgb(26, 36, 90, 0), 0%), (rgb(26, 36, 90, 150), 22%), (rgb(26, 36, 90, 170), 50%),
  (rgb(26, 36, 90, 150), 78%), (rgb(26, 36, 90, 0), 100%)))

// cover(): the Classic's (below); cover-modern.typ calls it with the Modern English label
#let cover(
  edition: none,
  // Morning by Morning's own (cover-vol-1.typ); cover-modern.typ passes the Modern's
  subtitle: [Daily Readings for the Family or the Closet],
  epigraph: [The morning is the gate of the day, and should be well guarded with prayer.],
  epigraph-source: [From the Preface to Morning by Morning],
) = plate-cover(
  edition: edition,
  plate: read("art/combined.jpg", encoding: none),
  plate-at: (dx: 0in, dy: -0.15in, width: 6.2in, height: 9.3in),
  ground: ground,
  front-ground: rgb("#8FAE72"),
  art: if style == "band" { place(dx: -0.125in, dy: 0.15in, band) },
  seal: press-seal,
  title: if style == "edge" { edged[Morning] } else if style == "fade" { ing[Morn] } else [Morning],
  tail: if style == "edge" { edged(w: 0.5pt)[and Evening] } else if style == "fade" { eve } else [and Evening],
  title-size: 40pt,
  subtitle: if style == "edge" { edged(w: 0.25pt, subtitle) } else if style == "fade" { if type(subtitle) == array { [#text(fill: dark, subtitle.at(0))#text(fill: light, subtitle.at(1))] } else if sub-style == "turn" { sub-line(subtitle) } else { text(fill: dark, subtitle) } } else { subtitle },
  author: if style == "edge" { edged(w: 0.3pt)[C. H. Spurgeon] } else if style == "fade" { text(fill: dark)[C. H. Spurgeon] } else [C. H. Spurgeon],
  spine-title: [Morning and Evening],
  spine-author: [Spurgeon],
  pages: 380,
  trim-width: 6in,
  trim-height: 9in,
  ink: if style == "edge" { gold } else { cream },
  // the rules and the Modern English label: near-black with the lettering (gold was faint on the
  // pale-to-mid sky)
  accent: if style == "fade" { dark } else { gold },
  label: rgb("#F1E8D2"),
  paper: navy,
  epigraph: epigraph,
  epigraph-source: epigraph-source,
)

#cover()
