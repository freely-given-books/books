// Full-wrap cover for the imprint's single-volume books.
//
// The design is the one The Secret Key of Heaven and The Glorious Feast of the
// Gospel were printed with, and it is what tells those books apart from the
// John Gill commentary (scripts/cover.typ, a dark ground, for a numbered set
// meant to be read as one shelf).  Here every book is its own: a warm ground
// across the whole wrap, a single panel of colour on the front carrying the
// title, and a cream spine.  What distinguishes one author from the next is
// that panel colour, so a palette is the first thing to choose.
//
//   #import "panel_cover.typ": *
//   #panel-cover(
//     title: [Christian Economy],
//     subtitle: [Or, A Short Survey ...],
//     author: [William Perkins],
//     pages: 130,
//     palette: "mulberry",
//     epigraph: [...],
//     epigraph-source: [Joshua 24:15],
//   )
//
// A set can letter its fronts after its printed title page instead
// (front-style: "set", spine-style: "set"; Gouge's four volumes): a framed
// panel, the whole work's contents with this volume's entries picked out, and
// the volume number in a roundel on the front and, at one height, the spine.
//
// A cover has no running text, so panel-cover() is called rather than shown.
//
// The ebook cover is the front panel alone, at the trim size: compile with
// `--input front-only=true` (./fgb build does, rendering it to an image), or
// pass `front-only: true`.
//
// PRINT SPECIFICATIONS  ------------------------------------------------------
//
// Perfect binding, following Lulu's formulas.  Printer specs change, so
// download the live template for the trim and paper you are buying and check
// the wrap against it before ordering.
//
//   document = bleed + trim + spine + trim + bleed  by  bleed + trim + bleed
//   spine    = pages / 444 + 0.06in   (Lulu's published paperback formula)
//
// Everything here is computed from `pages` and the trim, and ./fgb build
// passes both from the compiled interior (--input pages=N, trim-width=W,
// trim-height=H, in inches), so a cover cannot fall out of step with its
// book. The `pages` and trim given in a cover file are only for compiling
// it by itself.

// Paper calipers, in inches per page (one leaf is two pages).
#let CALIPER = (
  "cream-60": 0.0025,          // Lulu 60# cream -- the usual choice for these
  "white-60": 0.002252,
  "white-80-coated": 0.0032,
)

#let BLEED = 0.125in           // trimmed off all four sides
#let SAFETY = 0.5in            // keep type this far inside the trim
#let PANEL_INSET = 0.3in       // the ground showing as a border around the panel

// One palette per author, so a shelf of these reads as a set of individuals
// rather than a series.  `ground` is the colour of the whole wrap, `panel` the
// block of colour on the front, `ink` the type on it and on the spine, `rule`
// the thin decorative lines, and `subtitle` the near-black used for the one
// line set against the ink.
//
// Both the ground and the panel want to be kept apart from the books already
// in print, and apart in hue rather than only in value: near-white creams and
// muted panels all read as the same book from across a room.
#let PALETTES = (
  // Thomas Brooks, The Secret Key of Heaven.
  sage: (
    ground:   rgb("#F5F3EC"),
    panel:    rgb("#C5CEBC"),
    ink:      rgb("#3C5A44"),
    rule:     rgb("#C8982A"),
    subtitle: rgb("#2A2A2A"),
  ),
  // Richard Sibbes, The Glorious Feast of the Gospel.
  sky: (
    ground:   rgb("#F5F5DC"),
    panel:    rgb("#B5D8E8"),
    ink:      rgb("#3A6A8A"),
    rule:     rgb("#3A6A8A"),
    subtitle: rgb("#2A2A2A"),
  ),
  // William Perkins, Christian Economy.  A sand ground rather than the pale
  // creams above -- the ground is most of the wrap, so it is what tells this
  // book from those at a glance.
  //
  // Two panels were cut for it and either works over that ground: mulberry,
  // below, and hearth brick, panel #BE7264 with rule #8A4438.
  mulberry: (
    ground:   rgb("#EADFC8"),
    // Halfway between the first cut of this panel, #A2707F, and #B68A97: the
    // lighter one gave the umber title 4.7:1 to work against but read pink,
    // so this sits between them at about 4:1, with a shade less red to keep
    // it mauve.  Lightening much past #B68A97 also starts closing the panel
    // on the sand ground.
    panel:    rgb("#A97D8A"),
    ink:      rgb("#40261A"),
    rule:     rgb("#6E4250"),
    subtitle: rgb("#2A2A2A"),
  ),
  // William Gouge, Of Domestical Duties, until its set covers took olive
  // (2026-10-17); kept for any book that wants it.  The hearth brick cut as
  // the alternative panel for Perkins and not used: a household book earns
  // it, and it is the one warm red on a shelf whose other panels are a green,
  // a blue and a mauve.  The ground is a paler, greyer cream than Perkins's
  // sand so the two warm books do not read as a pair.
  hearth: (
    ground:   rgb("#F2EDE3"),
    panel:    rgb("#BE7264"),
    ink:      rgb("#33211C"),
    rule:     rgb("#8A4438"),
    subtitle: rgb("#2A2A2A"),
  ),
  // John Bunyan, The Pilgrim's Progress.  Ochre gold, after the gold type of
  // the book's first cover, and the one yellow on a shelf of green, blue,
  // mauve and red; the ground is a cool stone so it does not warm into the
  // creams and sands of the others.
  ochre: (
    ground:   rgb("#E9E8E2"),
    panel:    rgb("#C9A24E"),
    ink:      rgb("#2E2618"),
    rule:     rgb("#7A5A1E"),
    subtitle: rgb("#2A2A2A"),
  ),
  // Benjamin Keach, The Gospel Minister's Maintenance Vindicated.  The one
  // dark book on the shelf: every other wrap is a pale ground, so a midnight
  // navy ground tells this one apart at any distance, face out or end-on.
  // The type turns light to match -- cream on the panel and spine, gold rules
  // -- and the panel is a lifted navy, enough to read as a block on the
  // ground without going pale like Sibbes's sky.
  midnight: (
    ground:   rgb("#18213A"),
    panel:    rgb("#2D3D66"),
    ink:      rgb("#F3EBD3"),
    rule:     rgb("#C9A24E"),
    subtitle: rgb("#DCD4BE"),
  ),
  // John Owen, The Mortification of Sin.  Slate: the one grey on a shelf of
  // green, blue, mauve, red, gold and navy -- a cool blue-grey panel on a
  // warm paper ground, with ink near black-blue, plain as the book is.
  slate: (
    ground:   rgb("#F1EEE6"),
    panel:    rgb("#97A1AB"),
    ink:      rgb("#1F2A35"),
    rule:     rgb("#4A5866"),
    subtitle: rgb("#2A2A2A"),
  ),
  // John Calvin, Institutes of the Christian Religion (six volumes).
  // Oxblood: the second dark book on the shelf, a red where Keach's is navy,
  // with the same cream type and gold rules, as a set of reference volumes
  // is often bound.
  oxblood: (
    ground:   rgb("#3A1D22"),
    panel:    rgb("#6A3039"),
    ink:      rgb("#F3EBD3"),
    rule:     rgb("#C9A24E"),
    subtitle: rgb("#DCD4BE"),
  ),
  // Thomas Boston, The Crook in the Lot.  Heather, for the Ettrick hills:
  // a cool violet panel, bluer than Perkins's mauve so the two do not read
  // as one hue, on a pale grey-lilac ground apart from the creams.
  heather: (
    ground:   rgb("#EEECF1"),
    panel:    rgb("#9A8FB8"),
    ink:      rgb("#261F36"),
    rule:     rgb("#5C4F7A"),
    subtitle: rgb("#2A2A2A"),
  ),
  // William Gouge, Of Domestical Duties (four volumes, front-style "set").
  // Olive, for the household psalm: "thy children like olive plants round
  // about thy table" (Psalm 128:3).  The third dark book, a green where Keach's
  // is navy and Calvin's oxblood, with the same cream type and gold rules.
  olive: (
    ground:   rgb("#1F2416"),
    panel:    rgb("#4A5230"),
    ink:      rgb("#F1EAD2"),
    rule:     rgb("#C9A24E"),
    subtitle: rgb("#DCD4BE"),
  ),
)

// Spaced capitals, for lettering a set's front after its printed title page.
#let lettered(body, size, tracking: 0.18em) = text(size: size, tracking: tracking, upper(body))

// A volume number in a ruled roundel (the set front and spine).
#let roundel(n, pal, size: 0.82in, type-size: 18.5pt) = box(
  width: size, height: size, radius: 50%, stroke: 1.1pt + pal.rule,
  align(center + horizon, box(width: size - 0.12in, height: size - 0.12in,
    radius: 50%, stroke: 0.4pt + pal.rule,
    align(center + horizon, text(size: type-size, fill: pal.ink, tracking: 0.04em, n)))))

#let spine-width(pages, paper: "cream-60") = pages * CALIPER.at(paper) * 1in

// Lulu publishes its own paperback spine formula, `pages / 444 + 0.06in`,
// which is not the same as page count times caliper.  The two agree to within
// a thousandth of an inch under about 240 pages and drift apart as a book
// grows: at 800 pages they differ by 0.14in, more than the 0.125in trim
// tolerance, which is enough to put the fold onto a cover.  Lulu's is the
// one every cover uses; spine-width() is kept for comparison.
#let lulu-spine(pages) = (pages / 444.0 + 0.06) * 1in

#let panel-cover(
  title: [Book],
  subtitle: none,
  author: [Author],
  // A volume label for a set ("Volume II"), set under the title on the front
  // and after the title on the spine.  Four volumes shelved together have to
  // be tellable apart end-on, so the spine carries it in either style.
  volume: none,
  // the edition, for a second edition of the same book ([Modern English]): a small ruled
  // label in capitals under the subtitle on the front and a mark after the title on the
  // spine; the rest is the first edition's (MODERN-ENGLISH-RULES.md §8.5)
  edition: none,
  pages: 200,
  // The paper caliper of spine-width(); unused now that the spine is Lulu's
  // formula, and kept so older cover files still compile.
  paper: "cream-60",
  trim-width: 5.5in,
  trim-height: 8.5in,
  // A name from PALETTES, or a dictionary of the same keys.  A dictionary is
  // merged over the palette named by `base`, so a book can take one of the
  // above and change a single colour of it.
  palette: "mulberry",
  base: "mulberry",
  // The back cover: a passage, its reference, and optionally something set
  // above them (a table of contents, a note on the text).
  epigraph: none,
  epigraph-source: none,
  back-lead: none,
  // How the spine is set.  "plain" is the title and author with a rule between
  // them, which is what the books already printed carry; "ruled" brackets them
  // with a pair of rules at head and foot and sets the title in tracked caps.
  // One per book, so a shelf of these is tellable apart end-on.
  //
  // The spine is never given a colour of its own, in any style.  A wrap folded
  // slightly off-centre puts part of the spine onto a cover, and a spine in
  // its own colour shows that as a stripe down the front; keeping it the same
  // as the ground makes a crooked fold invisible.
  spine-style: "plain",
  // Sizes worth reaching for when a title is long or a spine is thin.
  title-size: 32pt,
  subtitle-size: 11pt,
  spine-title-size: 11pt,
  // Lulu needs a clear white field to drop the barcode into, but only once the
  // book has an ISBN; before that the foot of the back cover is just left
  // empty for it.
  isbn: none,
  // An explicit spine width, overriding Lulu's formula (lulu-spine): only
  // for a printer whose template says otherwise.
  spine: none,
  font: ("Libertinus Serif", "Liberation Serif"),
  // How the front is set.  "panel" is the title, subtitle and author on the
  // panel, as every single book is.  "set" letters the panel after a set's
  // printed title page (Gouge, after 1622): a double-ruled frame, the title as
  // `title-display` (lettered() lines), a line under it (`kicker`), the whole
  // work's contents with this volume's entries picked out, the volume number
  // in a roundel, the author and an imprint line.  The spine follows it
  // (spine-style "set": spaced caps, the number in a roundel low on every
  // volume, so a shelved set lines up).
  front-style: "panel",
  title-display: none,
  kicker: none,
  // (label, entry) pairs, and the indexes of this volume's entries
  contents: (),
  current: (),
  contents-height: 1.95in,
  // the bare number for the roundel ("II"); `volume` is the label
  volume-number: none,
  imprint: none,
  // the author as the spine gives it ("Gouge"); default the full name
  spine-author: none,
  // Only the front cover, trimmed (no bleed, spine or back): the ebook cover.
  front-only: sys.inputs.at("front-only", default: "false") == "true",
) = {
  let pal = PALETTES.at(base) + (
    if type(palette) == str { PALETTES.at(palette) } else { palette }
  )
  // the interior's page count and trim, when ./fgb build passes them
  let pages = int(sys.inputs.at("pages", default: str(pages)))
  let trim-width = if "trim-width" in sys.inputs {
    float(sys.inputs.at("trim-width")) * 1in } else { trim-width }
  let trim-height = if "trim-height" in sys.inputs {
    float(sys.inputs.at("trim-height")) * 1in } else { trim-height }
  let spine = if spine != none { spine } else { lulu-spine(pages) }

  let page-width = 2 * BLEED + 2 * trim-width + spine
  let page-height = 2 * BLEED + trim-height

  let back-x = BLEED
  let spine-x = BLEED + trim-width
  let front-x = spine-x + spine

  set page(width: page-width, height: page-height, margin: 0pt) if not front-only
  set page(width: trim-width, height: trim-height, margin: 0pt) if front-only
  set text(font: font)

  // The whole wrap is laid out either way; for the front alone it is shifted
  // so the front's trim box is the page, and the rest falls outside it.
  let wrap(body) = if front-only {
    place(top + left, dx: -front-x, dy: -BLEED,
      box(width: page-width, height: page-height, body))
  } else { body }
  wrap({

  // The ground runs the whole sheet, so the bleed is covered on every side and
  // the spine is the same colour as the covers: a fold that drifts has nothing
  // to reveal.
  place(top + left, rect(width: 100%, height: 100%, fill: pal.ground))

  // --- Front cover ---------------------------------------------------------
  // The panel is inset from the trim rather than run to the bleed, so the
  // ground frames it on all four sides after the cut.
  place(top + left, dx: front-x + PANEL_INSET, dy: BLEED + PANEL_INSET,
    rect(width: trim-width - 2 * PANEL_INSET,
         height: trim-height - 2 * PANEL_INSET,
         fill: pal.panel))

  if front-style == "set" {
    let dim = color.mix((pal.ink, 52%), (pal.panel, 48%))   // opaque (Lulu flattens transparency)
    // the frame sits inside the panel; type keeps SAFETY from the trim
    place(top + left, dx: front-x + PANEL_INSET + 0.16in, dy: BLEED + PANEL_INSET + 0.16in,
      box(width: trim-width - 2 * PANEL_INSET - 0.32in,
          height: trim-height - 2 * PANEL_INSET - 0.32in,
          stroke: 1.6pt + pal.rule, inset: 3.5pt,
        box(width: 100%, height: 100%, stroke: 0.5pt + pal.rule)))
    place(top + left, dx: front-x + SAFETY + 0.08in, dy: BLEED + SAFETY + 0.26in,
      box(width: trim-width - 2 * SAFETY - 0.16in,
          height: trim-height - 2 * SAFETY - 0.5in)[
        #set align(center)
        #set text(fill: pal.ink)
        #if title-display != none { title-display } else { text(size: title-size, title) }
        #if kicker != none {
          v(0.02in)
          text(size: 15pt, style: "italic", kicker)
        }
        #v(0.1in)
        #line(length: 100%, stroke: 0.5pt + pal.rule)
        #if contents.len() > 0 {
          v(0.06in)
          set text(size: 9pt)
          set par(leading: 0.42em, justify: false)
          // a fixed height, so the roundel stands at the same place on every
          // volume whichever entries (set bolder, so wider) wrap
          box(height: contents-height, align(horizon, grid(columns: (2.4em, 1fr), column-gutter: 0.6em, row-gutter: 0.6em,
            align: (right + top, left + top),
            ..contents.enumerate().map(((i, entry)) => {
              let on = i in current
              let style = (fill: if on { pal.ink } else { dim },
                           weight: if on { "semibold" } else { "regular" })
              (text(..style, entry.at(0)), text(..style, style: "italic", entry.at(1)))
            }).flatten())))
          v(0.04in)
          line(length: 100%, stroke: 0.5pt + pal.rule)
        }
        #v(1fr)
        #if volume-number != none { roundel(volume-number, pal) }
        #if volume != none {
          v(0.05in)
          lettered(volume, 9pt, tracking: 0.3em)
        }
        #v(1fr)
        #line(length: 100%, stroke: 0.5pt + pal.rule)
        #v(0.08in)
        #lettered(author, 12pt, tracking: 0.22em)
        #if imprint != none {
          v(0.02in)
          text(size: 8.5pt, style: "italic", imprint)
        }
      ])
  } else {
  place(top + left, dx: front-x + SAFETY, dy: BLEED + SAFETY,
    box(width: trim-width - 2 * SAFETY, height: trim-height - 2 * SAFETY)[
      #set align(center)
      #set text(fill: pal.ink)

      #v(1.4in)
      #text(size: title-size, title)
      #if volume != none {
        v(0.18in)
        text(size: 13pt, tracking: 0.22em, upper(volume))
      }
      #v(0.35in)
      #line(length: 2.2in, stroke: 0.75pt + pal.rule)
      #if subtitle != none {
        v(0.25in)
        text(size: subtitle-size, fill: pal.subtitle, style: "italic", subtitle)
        v(0.25in)
        line(length: 2.2in, stroke: 0.75pt + pal.rule)
      }
      #if edition != none {
        v(0.3in)
        box(stroke: (top: 0.6pt + pal.rule, bottom: 0.6pt + pal.rule), inset: (x: 0.05in, y: 0.07in),
          text(size: 8.5pt, tracking: 0.22em, fill: pal.rule, upper(edition)))
      }

      #v(1fr)
      #text(size: 12pt, tracking: 0.15em, upper(author))
      #v(0.3in)
    ])
  }

  // --- Spine ---------------------------------------------------------------
  // Rotated to read top to bottom, as a book laid face up on a table reads.
  let ruled = spine-style == "ruled"

  if spine-style == "set" {
    // bands at head and foot and the volume's roundel above the foot band, at
    // the same heights on every volume of the set; the lettering below the head
    place(top + left, dx: spine-x, dy: BLEED, box(width: spine, height: trim-height, {
      set align(center)
      set text(fill: pal.ink)
      let band = spine - 0.12in
      for (edge, sign) in ((top, 1.0), (bottom, -1.0)) {
        place(edge + center, dy: sign * 0.45in, rect(width: band, height: 1.4pt, fill: pal.rule))
        place(edge + center, dy: sign * 0.52in, rect(width: band, height: 0.5pt, fill: pal.rule))
      }
      if volume-number != none {
        let d = calc.min(0.36in, spine - 0.1in)
        place(bottom + center, dy: -0.75in,
          box(width: d, height: d, radius: 50%, stroke: 0.8pt + pal.rule,
            align(center + horizon, text(size: 10pt * (d / 0.36in), volume-number))))
      }
      place(top + center, dy: 0.75in,
        rotate(90deg, reflow: true, box(height: spine, width: trim-height - 2.6in,
          align(left + horizon)[
            #show linebreak: [ ]
            #lettered(title, spine-title-size - 0.5pt, tracking: 0.2em)
            #h(0.9em) #text(size: 7pt, fill: pal.rule)[#sym.diamond.filled] #h(0.9em)
            #lettered(if spine-author != none { spine-author } else { author },
                      spine-title-size - 2pt, tracking: 0.14em)
          ])))
    }))
  } else {
  place(top + left, dx: spine-x, dy: BLEED,
    box(width: spine, height: trim-height)[
      #set align(center + horizon)

      // The rules run across the spine rather than along it, so they read as
      // caps on the lettering when the book is shelved.  Held inside the spine
      // by a sixteenth of an inch, the same clearance the type gets.
      #if ruled {
        let rule-width = spine - 0.125in
        for edge in (top + center, bottom + center) {
          let sign = if edge == top + center { 1.0 } else { -1.0 }
          place(edge, dy: sign * 0.5in,
            rect(width: rule-width, height: 1.2pt, fill: pal.rule))
          place(edge, dy: sign * 0.56in,
            rect(width: rule-width, height: 0.5pt, fill: pal.rule))
        }
      }

      #rotate(90deg, box(width: trim-height - 1.5in)[
        #set align(center)
        #set text(fill: pal.ink)
        // a title set on two lines on the front runs on along the spine
        #show linebreak: [ ]
        #if ruled {
          text(size: spine-title-size - 1.5pt, tracking: 0.18em, upper(title))
          if volume != none {
            h(0.8em)
            text(size: spine-title-size - 2.5pt, tracking: 0.18em, upper(volume))
          }
          h(1.2em)
          text(size: (spine-title-size - 1.5pt) * 0.8,
               fill: pal.rule)[#sym.diamond.filled]
          h(1.2em)
          text(size: spine-title-size - 2.5pt, tracking: 0.12em, upper(author))
        } else {
          text(size: spine-title-size, weight: "bold", tracking: 0.05em, title)
          if volume != none {
            h(0.6em)
            text(size: spine-title-size - 1pt, weight: "bold", volume)
          }
          if edition != none {
            h(0.6em)
            text(size: (spine-title-size - 1pt) * 0.6, fill: pal.rule)[#sym.diamond.filled]
            h(0.6em)
            text(size: spine-title-size - 3pt, tracking: 0.12em, fill: pal.rule, upper(edition))
          }
          h(1em)
          text(fill: pal.rule)[|]
          h(1em)
          text(size: spine-title-size - 1pt, author)
        }
      ])
    ])
  }

  // --- Back cover ----------------------------------------------------------
  place(top + left, dx: back-x + SAFETY, dy: BLEED + SAFETY,
    box(width: trim-width - 2 * SAFETY, height: trim-height - 2 * SAFETY)[
      #set align(center)
      #set par(leading: 0.9em)
      #set text(fill: pal.subtitle)

      #if back-lead != none {
        v(0.6in)
        back-lead
      }

      #if epigraph != none {
        v(if back-lead == none { 1.8in } else { 0.4in })
        pad(x: 0.2in)[
          #text(size: 13pt, fill: pal.ink, style: "italic", epigraph)
          #v(0.3in)
          #line(length: 1.5in, stroke: 0.75pt + pal.rule)
          #v(0.2in)
          #text(size: 11pt, epigraph-source)
        ]
      }

      #v(1fr)

      // The barcode field, or the space kept clear for one.
      #if isbn != none {
        box(fill: white, width: 2in, height: 1.2in)
        v(0.1in)
        text(size: 8pt)[ISBN #isbn]
      } else {
        v(1.5in)
      }
    ])
  })
}
