#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.16.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is wine red, Augustine's). The picture: olive trees near Montpellier: etching by Louis Charles Hora Siccama, 1849,
// Rijksmuseum RP-P-1877-A-447, public domain (source/SOURCES.md, Cover). In On Marriage and Desire, Book One, sections 21 and 37 to 38, Augustine
// takes the olive, whose seed grows up a wild olive, as a picture of parents who are forgiven and children who must still be born again.
// art/fade.py takes it in one ink and fades it into the paper on every side (art/plate.png).
//
// This file is the Latin original's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [Latin original], epigraph: [
    Beata itaque olea, cuius remissae sunt iniquitates et cuius tecta sunt peccata, beata, cui non inputauit dominus peccatum.
  ], epigraph-source: [De Nuptiis et Concupiscentia I, 38], pages: 200) = fathers-cover(
  group: "augustine",
  by: [Augustine],
  title: ([Writings on Original Sin], [#text(size: 15pt, weight: "regular", font: "EB Garamond", style: "italic")[Volume Two]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[Marriage and Desire]], [#text(size: 12.5pt, weight: "regular", font: "EB Garamond", style: "italic")[Against Two Letters of the Pelagians]],),
  title-size: 21pt,
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-width: 4.6in,
  plate-height: 3.15in,
  plate-dy: 2.8in,
  spine-title: [Writings on Original Sin, Volume Two],
  spine-author: [Augustine],
  pages: pages,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
