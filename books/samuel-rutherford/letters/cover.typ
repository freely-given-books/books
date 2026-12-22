#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Full-wrap cover in the plate design (scripts/plate_cover.typ). The editor's choice (card #287,
// 2026-12-19): a picture of Rutherford, the 17th-century oil at St Andrews (unidentified painter;
// public domain; Wikimedia Commons "File:Samuel Rutherford St. Andrews.jpg", 1200x1263, the largest
// original Commons holds; SOURCES.md, Cover). art/fade.py sets the painting, unresampled, on a wider
// canvas of the cover's ground and fades it into it on every side (art/plate.jpg, 1500x1413), placed
// 5in wide: 300 ppi. Unframed, centred, the ground the painting's own dark umber; the type in the
// collar's cream and the hair's dull gold. The house title block is switched off: the name stands over
// the portrait and the title under it, the portrait first (the seal and name plate where the house
// puts them). No small text (Lulu's checker): the press's name and the spine's edition mark as outline
// drawings (art/press-name.typ), the diamonds drawn, the smallest type 9pt.
//
// This file is the one ebook's cover (not printed); the two paperbacks' covers, cover-vol-1.typ and
// cover-vol-2.typ, call cover() with their volume: the editor's rule (D-127) is that they are
// identical but for "Volume I" / "Volume II". The Modern English edition's covers (on its branch) add
// its label and its back in the Modern's wording. ./fgb build gives each cover its interior's page
// count and trim.
#let ground = rgb("#2B241F")
#let ink = rgb("#E8DCC4")
#let gold = rgb("#B99A62")

// letterspaced type is set with a blank after its last letter too, which puts centred lines a little to
// the left (seen on the Modern English label, 2026-12-22): take that blank off again
#let spaced(t, body, ..style) = text(tracking: t, ..style, { body; h(-t) })

#let front(volume, edition) = box(width: 6in, height: 9in, {
  place(top + center, dy: 0.62in, spaced(0.32em, font: "EB Garamond", size: 12pt, fill: gold,
    upper[Samuel Rutherford]))
  place(top + center, dy: 5.22in, align(center, stack(dir: ttb,
    spaced(0.06em, font: "Cinzel", weight: "bold", size: 56pt, fill: ink)[Letters],
    v(0.2in),
    diamond-rule(gold, width: 1.5in, drawn: true),
    v(0.2in),
    if volume == none { text(font: "EB Garamond", style: "italic", size: 15pt, fill: ink)[Joshua Redivivus] }
    else { spaced(0.24em, font: "Cinzel", size: 13pt, fill: ink)[Volume #volume] },
    ..if edition != none { (v(0.2in), box(stroke: (top: 0.6pt + gold, bottom: 0.6pt + gold),
      inset: (x: 0.05in, y: 0.07in), spaced(0.3em, font: "EB Garamond", size: 9pt, fill: gold,
      upper(edition)))) } else { () },
  )))
})

// edition, epigraph-text, epigraph-source: the Modern English edition's label and its back text in
// the Modern's own wording (cover-modern.typ, on the Modern's branch)
// volume: none for the ebook, else "I" or "II"
#let cover(edition: none, volume: none, epigraph-text: none, epigraph-source: none) = plate-cover(
  plate: read("art/plate.jpg", encoding: none),
  plate-at: (dx: 0.5in, dy: 0.86in, width: 5in, height: 4.71in),
  ground: ground,
  trim-width: 6in,
  trim-height: 9in,
  seal: press-seal,
  title: [], author: [], title-y: -6in,
  art: front(volume, edition),
  spine-title: if volume == none [Letters] else [Letters #volume],
  spine-author: [Rutherford],
  pages: 351,
  ink: ink,
  accent: gold,
  label: gold,
  paper: ground,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  drawn-diamonds: true,
  edition: edition,
  edition-art: if edition != none { h => image("art/modern-english-spine.svg", height: h) } else { none },
  // the back: Rutherford's own line from the Letters, CXXXIV (Aberdeen, March 13, 1637, to John
  // Ewart), exact from chapters/typ/letters-08.typ; the source at 9pt (the template's 8.5pt is under
  // Lulu's floor)
  epigraph: if epigraph-text == none { [His cross is the sweetest burden that ever I bare: It is such a burden as wings are to a bird, or sails to a ship to carry me forward to my harbor.] } else { epigraph-text },
  epigraph-source: text(size: 9pt, if epigraph-source == none { [Letter CXXXIV, Aberdeen, 1637] } else { epigraph-source }),
)

#cover()
