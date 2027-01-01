#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Full-wrap cover in the plate design. The editor's choice (card #293, 2026-12-28): the apple tree among
// the trees of the wood, Owen on Song of Songs 2:3 (Part II, Chapter I), the one living tree in a
// leafless wood. The picture was made with ChatGPT for this edition from our sketch (art/apple-tree.png);
// art/ground.py lays it on the cover's sky blue (the editor, 2026-12-29: we have a lot of cream; art/plate.jpg), unframed. No small text (Lulu's checker):
// the press's name as outline drawings, the diamonds drawn, the smallest type 9pt.
#let ground = rgb("#B4CDD9")

// edition: the Modern English edition's label; its back quotes the Modern's own words (cover-modern.typ)
#let cover(edition: none, back: none) = plate-cover(
  edition: edition,
  plate: read("art/plate.jpg", encoding: none),
  plate-at: (dx: 0.2in, dy: 2.82in, width: 5.1in, height: 3.4in),
  ground: ground, front-ground: ground,
  trim-width: 5.5in, trim-height: 8.5in,
  seal: press-seal,
  title: [Communion], tail: box(inset: (top: 0.07in))[with God], title-size: 38pt, title-y: 0.75in,
  author: [John Owen],
  spine-title: [Communion with God],
  spine-author: [Owen],
  pages: 428,
  ink: rgb("#1B303D"), accent: rgb("#7E2A22"), label: rgb("#274638"), paper: ground,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  drawn-diamonds: true,
  // the back: the verse as Owen prints it, then his own words on the shade, from the same section
  epigraph: if back != none { back } else { [As the apple-tree among the trees of the wood, so is my beloved among the sons, I sat down under his shadow with great delight and his fruit was sweet to my taste.#v(0.2in)#text(style: "normal")[Who can express the joy of a soul safe shadowed from wrath, under the covert of the righteousness of the Lord Jesus?]] },
  epigraph-source: text(size: 9pt)[Part II, Chapter I],
)

#cover()
