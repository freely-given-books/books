#import "../../../scripts/panel_cover.typ": *

// PLACEHOLDER cover (2026-12-06): the panel design in All of Grace's blues, until the editor
// picks this book's colour and image. ./fgb build gives it the interior's page count and trim;
// `pages` is only for compiling the cover by itself.
#let palette = (ground: rgb("#D9E9F3"), panel: rgb("#A6C9E0"), ink: rgb("#123049"),
  rule: rgb("#24557C"), subtitle: rgb("#2A2A2A"))

#panel-cover(
  title: [Morning by Morning],
  subtitle: [Daily Readings for the Family or the Closet],
  author: [C. H. Spurgeon],
  spine-author: [Spurgeon],
  pages: 380,
  trim-width: 6in,
  trim-height: 9in,
  palette: palette,
  base: "sky",
  epigraph: [The first fresh hour of every morning should be dedicated to the Lord, whose mercy
    gladdens it with golden light.],
  epigraph-source: [From the Preface],
)
