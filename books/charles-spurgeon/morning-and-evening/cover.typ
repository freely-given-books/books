#import "../../../scripts/panel_cover.typ": *

// PLACEHOLDER cover (2026-12-06) of the combined ebook, Morning and Evening (not printed: the
// paperbacks are the two volumes, cover-vol-1.typ and cover-vol-2.typ). The panel design in All
// of Grace's blues, until the editor picks this book's colour and image.
#let palette = (ground: rgb("#D9E9F3"), panel: rgb("#A6C9E0"), ink: rgb("#123049"),
  rule: rgb("#24557C"), subtitle: rgb("#2A2A2A"))

// cover(): the Classic's (below); cover-modern.typ calls it with the Modern English label
#let cover(
  edition: none,
  epigraph: [The morning is the gate of the day, and should be well guarded with prayer.],
  epigraph-source: [From the Preface to Morning by Morning],
) = panel-cover(
  title: [Morning and Evening],
  subtitle: [Daily Readings],
  edition: edition,
  author: [C. H. Spurgeon],
  spine-author: [Spurgeon],
  pages: 380,
  trim-width: 6in,
  trim-height: 9in,
  palette: palette,
  base: "sky",
  epigraph: epigraph,
  epigraph-source: epigraph-source,
)

#cover()
