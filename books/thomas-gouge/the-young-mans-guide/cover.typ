#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// PLACEHOLDER until the cover card is answered (EDITION-RULES 6: an image from the book, options
// in one round, colour by ChatGPT): the plate design with no picture, Gouge's olive ground as The
// Surest Way's. Full-wrap paperback cover (scripts/plate_cover.typ); ./fgb build gives it the
// interior's page count and trim, and with --input front-only=true renders the front alone (the
// ebook cover); `pages` here is only for compiling the cover by itself.
#let ink = rgb("#EEEBE0")
#let gold = rgb("#D6A55A")
#let ground = rgb("#2C311F")

#let cover(edition: none) = plate-cover(
  edition: edition,
  ground: ground,
  title-y: 0.85in,
  seal: press-seal,
  title: [The Young Man’s],
  tail: [Guide],
  subtitle: [Through the Wilderness of This World to the Heavenly Canaan],
  author: [Thomas Gouge],
  spine-title: [The Young Man’s Guide],
  spine-author: [Gouge],
  pages: 200,
  ink: ink,
  accent: gold,
  label: gold,
  paper: rgb("#1E2215"),
  epigraph: [
    The days of thy youth … the prime of thy time, the flower of thine age,
    the strength of thy life, when thou art able to do him the best service.
  ],
  epigraph-source: [The Young Man’s Guide],
)

#cover()
