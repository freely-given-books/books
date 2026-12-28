// PLACEHOLDER: type only, until the editor chooses the cover's image.
#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

#let cover(edition: none, epigraph: [
    As this broken bread was scattered upon the mountains and being gathered together became one,
    so may Thy Church be gathered together from the ends of the earth into Thy kingdom.
  ], epigraph-source: [The Teaching of the Apostles, 9]) = plate-cover(
  edition: edition,
  ground: rgb("#EFE6D2"),
  seal: press-seal,
  title: [The Apostolic], tail: [Fathers],
  author: [Clement, Ignatius, Polycarp, and Others],
  spine-title: [The Apostolic Fathers],
  spine-author: [Fathers],
  title-size: 27pt,
  title-y: 1.2in,
  pages: 300,
  ink: rgb("#2A2320"), accent: rgb("#6B4A2B"), label: rgb("#2A2320"), paper: rgb("#F3EDE0"),
  epigraph: epigraph, epigraph-source: epigraph-source,
)
#cover()
