#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// The Modern English cover uses the same wrap and typography as the Classic.
#let ink = rgb("#2E3B33")

#plate-cover(
  edition: [Modern English],
  wrap-plate: read("art/wrap.jpg", encoding: none),
  ground: rgb("#DCE7F0"),
  title-y: 0.75in,
  title-align: right,
  title-size: 34pt,
  seal: press-seal,
  title: [The \ Bruised \ Reed],
  subtitle: [and Smoking Flax],
  author: [Richard Sibbes],
  spine-title: [The Bruised Reed],
  spine-author: [Sibbes],
  pages: 120,
  ink: ink,
  accent: rgb("#8A6A3A"),
  label: rgb("#C9A24E"),
  paper: ink,
  // Matthew 12:20 as it heads the Modern English edition
  epigraph: [
    A bruised reed He will not break, and smoking flax He will not quench,
    till He brings forth judgment to victory.
  ],
  epigraph-source: [Matthew 12:20],
)
