#import "../../../scripts/plate_cover.typ": *
#import "@local/fgbooks:0.15.0": press-seal

// PLACEHOLDER cover (stage 4, 2026-12-08): the plate design with no picture, on a plain dark
// ground, so the build can make the wrap and the ebook front. Opaque (no image, no alpha).
// Stage 4 proposal: card #252 offers A the wave-sheaf of first-fruits (Question V, Lev 23;
// recommended), B manna gathered early in the morning (Question V, Exod 16), C the scales and
// "a little more" (To the Reader); mock-ups and prompts in work/seventh-day-sabbath/cover/.
// The back quotes Question V, exact but for the ellipses; it may change with the chosen option.
//
// ./fgb build gives the cover its compiled interior's page count and trim,
// and with --input front-only=true renders the front alone (the ebook cover);
// `pages` here is only for compiling the cover by itself. At 70 pages the spine is under 0.25in,
// so it carries no type.
#let ink = rgb("#F3ECDE")
#let gold = rgb("#E6C27A")
#let ground = rgb("#5A2420")

#let cover(edition: none, epigraph-text: none) = plate-cover(
  edition: edition,
  ground: ground,
  trim-width: 5.5in,
  trim-height: 8.5in,
  seal: press-seal,
  title: [The Seventh-Day],
  tail: [Sabbath],
  subtitle: [Questions about Its Nature and Perpetuity, and Proof That the First Day of the Week Is the True Christian Sabbath],
  author: [John Bunyan],
  spine-title: [The Seventh-Day Sabbath],
  spine-author: [Bunyan],
  pages: 70,
  ink: ink,
  accent: gold,
  label: gold,
  paper: rgb("#4A1D1A"),
  epigraph: if epigraph-text != none { epigraph-text } else {
[
    The #emph[first day] of the week! That's the day in which, as I hinted before, our Lord was
    wont to preach to his disciples after he rose from the dead; … The day in which he made himself
    #emph[known] to them in #emph[breaking bread:] the day in which he so plentifully poured out the
    Holy Ghost upon them: the day in which the church both at #emph[Jerusalem,] and #emph[those] of
    the #emph[Gentiles,] did use to perform to God divine worship … these things were done on the
    #emph[first] day, on the #emph[first] day, on the #emph[first] day of the week, while all other
    days are, as to name, buried, in everlasting oblivion!
  ]
  },
  epigraph-source: [The Seventh-Day Sabbath, Question V],
)

#cover()
