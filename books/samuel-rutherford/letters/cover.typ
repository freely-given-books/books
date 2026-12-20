#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Placeholder type cover until the editor picks the plate (cover card, work/rutherford-letters/cover/
// CONCEPTS.md). This file is the one ebook's cover (not printed); the two paperbacks' covers,
// cover-vol-1.typ and cover-vol-2.typ, call cover() with their volume: the editor's rule (D-127) is
// that they are identical but for "Volume I" / "Volume II". ./fgb build gives each cover its
// interior's page count and trim.
#let parchment = ((rgb("#E8DAC2"), 0%), (rgb("#F2E9D9"), 38%), (rgb("#EEE3D0"), 70%), (rgb("#E4D4B9"), 100%))

// edition, epigraph-text, epigraph-source: the Modern English edition's label and its back text
// in the Modern's own wording (cover-modern.typ)
// volume: none for the ebook, else "I" or "II"
#let cover(edition: none, volume: none, epigraph-text: none, epigraph-source: none) = plate-cover(
  edition: edition,
  ground: parchment,
  trim-width: 6in,
  trim-height: 9in,
  seal: press-seal,
  title: [Letters],
  subtitle: if volume == none [Joshua Redivivus] else [Volume #volume],
  author: [Samuel Rutherford],
  spine-title: if volume == none [Letters] else [Letters #volume],
  spine-author: [Rutherford],
  pages: 360,
  ink: rgb("#3B2416"),
  accent: rgb("#7A4E2D"),
  label: rgb("#F2E8D8"),
  paper: rgb("#4A2E1C"),
  epigraph: if epigraph-text == none { [Seeing it is a righteous thing with God to recompense tribulation to them that trouble you.] } else { epigraph-text },
  epigraph-source: if epigraph-source == none { [2 Thess 1:6, from the 1664 title page] } else { epigraph-source },
)

#cover()
