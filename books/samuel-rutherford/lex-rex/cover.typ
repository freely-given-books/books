#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// PLACEHOLDER cover (stage 2b, so the EPUB and PDF build): plain type on a ground. Stage 4
// replaces it (cover card: one image from the book's own figures). ./fgb build gives the
// cover its page count and trim; `pages` here is only for compiling it alone.
#plate-cover(
  ground: rgb("#EAE2D9"),
  trim-width: 6in,
  trim-height: 9in,
  seal: press-seal,
  title: [Lex, Rex],
  subtitle: [The Law and the Prince],
  author: "Samuel Rutherford",
  spine-title: [Lex, Rex],
  spine-author: [Rutherford],
  pages: 540,
  ink: rgb("#26232E"),
  accent: rgb("#7A4A5E"),
  label: rgb("#7A4A5E"),
  paper: rgb("#EAE2D9"),
  epigraph: [A placeholder until the cover is drawn.],
  epigraph-source: [Lex, Rex, 1644],
)
