#import "../../../scripts/panel_cover.typ": *

// PLACEHOLDER cover (2026-12-06): the panel design in All of Grace's blues, until the editor
// picks this book's colour and image. ./fgb build gives it the interior's page count and trim;
// `pages` is only for compiling the cover by itself.
#let palette = (ground: rgb("#D9E9F3"), panel: rgb("#A6C9E0"), ink: rgb("#123049"),
  rule: rgb("#24557C"), subtitle: rgb("#2A2A2A"))

// cover(): the Classic's (below); cover-vol-2-modern.typ calls it with the Modern English
// edition's label, subtitle and back
#let cover(
  edition: none,
  subtitle: [Readings at Eventide for the Family or the Closet],
  epigraph: [When the noise and turmoil of the day are over, it is sweet to commune with God:
    the cool and calm of eventide agree most delightfully with prayer and praise.],
  epigraph-source: [From the Preface],
) = panel-cover(
  title: [Evening by Evening],
  subtitle: subtitle,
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
