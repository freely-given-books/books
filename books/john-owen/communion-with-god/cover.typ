#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// Full-wrap cover in the plate design. The editor's choice (card #293, 2026-12-28): the apple tree among
// the trees of the wood, Owen on Song of Songs 2:3 (Part II, Chapter I), the one living tree in a
// leafless wood. The picture was made with ChatGPT for this edition from our sketch (art/apple-tree.png);
// art/ground.py lays it on the cover's cream (art/plate.jpg), unframed. No small text (Lulu's checker):
// the press's name as outline drawings, the diamonds drawn, the smallest type 9pt.
#let ground = rgb("#EFE8D2")

#plate-cover(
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
  ink: rgb("#3A2A1C"), accent: rgb("#8C2F27"), label: rgb("#3F5631"), paper: ground,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  drawn-diamonds: true,
  epigraph: [So she him to the #emph[Apple-tree] among the trees of the wood: And she adds this reason of it, even because he hath the two eminent things of trees, which the residue of them have not: 1. #emph[Fruit] for food. 2. #emph[Shade] for refreshment: of the one she eateth, under the other she resteth, both with great delight.],
  epigraph-source: text(size: 9pt)[Part II, Chapter I],
)
