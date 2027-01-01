// Full-wrap cover for the Common Weal Press "plate" design: the front is an
// engraved plate (a black-ink engraving, cut out and printed in the book's
// own colours, or hand-tinted) run to the bleed, with the house's title block
// over it and the press's seal at the foot. The spine and back are the
// plate's own ground, so the book reads as one picture wrapped round it.
//
// What every plate cover shares (the house): Cinzel over EB Garamond; the
// title block (author, rule, title, subtitle); the seal and name plate at the
// foot of the front, the spine and the back. What each book brings: its plate,
// where the plate sits, its three colours, its back-cover words.
//
//   #import "../../../scripts/plate_cover.typ": *
//   #import "@local/fgbooks:0.14.0": press-seal
//   #plate-cover(
//     plate: read("art/plate.jpg", encoding: none),
//     plate-at: (dx: -0.85in, dy: -0.9in, width: 6.35in, height: 9.525in),
//     seal: press-seal,
//     title: [The Pilgrim’s], tail: [Progress], ...
//   )
//
// ./fgb build passes the interior's page count and trim (--input pages=N
// trim-width=W trim-height=H), so the spine is always Lulu's
// `pages / 444 + 0.06in`; with --input front-only=true the front alone is
// the ebook cover. The fonts come from the repository's fonts/ (./fgb sets
// TYPST_FONT_PATHS).
//
// NO TRANSPARENCY OVER THE GROUND (2026-11-13): Lulu's prepress flattens any
// transparency (a cut-out plate PNG over the gradient) into JPEG tiles, which
// never quite match the vector gradient beside them, so a faint box showed
// round the plate in its print-ready files. So a cover with a plate is built
// in two passes (colophon's ./fgb build): `--input layer=ground` draws only
// the grounds and the plate, rendered at 300 ppi; then the cover itself is
// compiled with `--input background=/path/from/root.png`, that picture laid
// as the whole sheet in place of the grounds and plate, the type over it as
// vector. Nothing on the cover is drawn semi-transparent.
//
// PRINT: bleed 0.125in on every side; type at least 0.5in inside the trim;
// on the spine, inside 0.125in of each fold (Lulu trims to within that).
// The spine shares the back's ground, which is the plate's own colours, so a
// fold that drifts has no stripe to show.

#let BLEED = 0.125in
#let SAFETY = 0.5in
#let SPINE_TRIM = 0.125in
// a thin spine's type, as a share of the strip its capitals could fill: room
// for the ink beyond them (round letters, the diamond), centred on its bounds
#let FIT = 0.85
#let DISPLAY = "Cinzel"
#let SERIF = "EB Garamond"

#let caps(body, size, fill, tracking: 0.3em) = text(font: SERIF, size: size,
  tracking: tracking, fill: fill, upper(body))

// a filled diamond: the glyph, or (drawn: true) a drawn lozenge of the same size, so a cover can carry no
// small text for Lulu's checker to flag (The Young Man's Guide, 2026-12-12)
#let diamond(size, colour, drawn: false) = if drawn {
  let s = size * 0.36
  box(baseline: -size * 0.12, polygon(fill: colour, (0pt, s), (s, 0pt), (2 * s, s), (s, 2 * s)))
} else { text(size: size, fill: colour, sym.diamond.filled) }

#let diamond-rule(colour, width: 1.1in, drawn: false) = box(width: width, grid(
  columns: (1fr, auto, 1fr), column-gutter: 0.08in, align: horizon,
  line(length: 100%, stroke: 0.6pt + colour),
  diamond(7pt, colour, drawn: drawn),
  line(length: 100%, stroke: 0.6pt + colour)))

#let plate-cover(
  // the plate (bytes: read("art/plate.jpg", encoding: none)), and where it
  // sits relative to the front's trim box (it may run past it: it is cut at
  // the bleed and at the spine fold)
  plate: none,
  // or, in place of a plate image, art drawn in Typst: content laid on the
  // front, its origin the front's top-left trim corner (it may run into the
  // bleed). Drawn after the plate, before the title.
  art: none,
  // art laid across the whole wrap (back, spine and front) after the grounds and before the
  // type: a function of (spine-x, spine, page-height) giving content whose origin is the sheet's
  // top-left corner, bleed included (Bunyan's band across the spine, 2026-12-10). On a
  // front-only render (the ebook cover) the front's part shows.
  wrap-art: none,
  // the front's own ground when it differs from the spine and back's (a
  // radial glow behind a vignette): a fill; none uses `ground`
  front-ground: none,
  // where the title block sits: its top, measured from the trim, and its
  // alignment (center, or left for a title set at the left margin)
  title-y: 0.6in,
  title-align: center,
  title-width: none,
  plate-at: (dx: 0in, dy: 0in, width: 5.5in, height: 8.5in),
  // or one picture across the whole wrap, back, spine and front (Keach's vineyard,
  // 2026-11-29): bytes, laid to fill the sheet's height with its right edge at the
  // bleed, so the front keeps the picture's right-hand part; replaces the grounds.
  // wrap-dy raises it (negative) over `ground`, which shows below it
  wrap-plate: none,
  wrap-dy: 0in,
  // the ground of the spine and back: gradient stops from head to foot,
  // matched to the plate's colours down its edge
  ground: ((rgb("#C0D0CA"), 0%), (rgb("#F4E7C0"), 42%), (rgb("#E8E4BC"), 52%), (rgb("#BEC898"), 100%)),
  // the press's seal (fgbooks' press-seal), so the cover need not reach
  // the template itself
  seal: none,
  title: [Title],
  tail: none,
  subtitle: none,
  author: [Author],
  spine-title: none,
  // spine-author: none takes `author`; false (opt-in) leaves the name off a wide spine, the title alone
  // and larger (The Apostolic Fathers)
  spine-author: none,
  // the clear space between anything on a thin spine and each fold: Lulu's
  // 1/8in, the most its trim can move the spine toward either cover
  spine-clearance: float(sys.inputs.at("spine-clearance", default: "0.125")) * 1in,
  title-size: 32pt,
  // ink: the title; accent: author, rules; label: the name plate and seal
  ink: rgb("#1E3524"),
  accent: rgb("#7E6220"),
  label: rgb("#1E3524"),
  paper: rgb("#F0E6CC"),
  // small type as drawings (opt-in; Lulu's checker flags text under its minimum size): press-name the
  // press's name for the front plate and the back as outlined images, (front: image(...), back: image(...))
  // (an SVG from Typst's export draws each glyph as a path); drawn-diamonds the ◆ as drawn lozenges
  press-name: none,
  drawn-diamonds: false,
  // edition-art: the edition's spine mark as a drawing, a function of the cap height (h => image(..., height: h)),
  // for a spine too narrow for its label to reach the checker's minimum size
  edition-art: none,
  // the back: a passage and its source
  epigraph: none,
  epigraph-source: none,
  isbn: none,
  // band: a deep band round the whole wrap behind the title block (opt-in; the church fathers,
  // scripts/fathers_cover.typ): (height: from the trim's head, fill, text, accent). On the spine the
  // author stands in it (nothing with spine-author: false, but a diamond) and the title below it; the
  // back's words begin under it. It crosses the folds level, so a spine that drifts shows nothing.
  band: none,
  pages: 200,
  trim-width: 5.5in,
  trim-height: 8.5in,
  front-only: sys.inputs.at("front-only", default: "false") == "true",
  // the edition, for a second edition of the same book ([Modern English]): a small label
  // under the title block and after the title on the spine; the rest of the cover as the
  // first edition's, so the two are one book on a shelf (MODERN-ENGLISH-RULES.md)
  edition: none,
  // the two passes of a plate cover (above): "ground" draws the grounds and
  // the plate alone; background, the picture of them to lay instead
  layer: sys.inputs.at("layer", default: "all"),
  background: sys.inputs.at("background", default: none),
) = {
  let pages = int(sys.inputs.at("pages", default: str(pages)))
  let trim-width = if "trim-width" in sys.inputs { float(sys.inputs.at("trim-width")) * 1in } else { trim-width }
  let trim-height = if "trim-height" in sys.inputs { float(sys.inputs.at("trim-height")) * 1in } else { trim-height }
  let spine = (pages / 444.0 + 0.06) * 1in
  let page-width = 2 * BLEED + 2 * trim-width + spine
  let page-height = 2 * BLEED + trim-height
  let back-x = BLEED
  let spine-x = BLEED + trim-width
  let front-x = spine-x + spine

  set text(font: SERIF, fill: ink)
  set page(width: page-width, height: page-height, margin: 0pt) if not front-only
  set page(width: trim-width, height: trim-height, margin: 0pt) if front-only

  // The press tab: the seal over a name plate, at one height on every front.
  let press-tab(at-y, size: 0.74in) = {
    if seal != none {
      place(center + top, dy: at-y, seal(width: size, roundel: label, fountain: paper))
    }
    place(center + top, dy: at-y + size + 0.1in, box(fill: label, inset: (x: 0.13in, y: 0.065in),
      if press-name != none { press-name.front } else { caps([Common Weal Press], 6.5pt, paper) }))
  }

  let wrap(body) = if front-only {
    place(top + left, dx: -front-x, dy: -BLEED, box(width: page-width, height: page-height, body))
  } else { body }

  wrap({
    if background != none {
      // the grounds and plate, rendered whole (the ground pass): one opaque picture
      place(top + left, image(background, width: page-width, height: page-height))
    } else if wrap-plate != none {
      // one picture across the sheet, its height the sheet's, its right edge the front's bleed
      place(top + left, rect(width: page-width, height: page-height, fill: ground))
      place(top + right, dy: wrap-dy, image(wrap-plate, height: page-height))
    } else {
      // --- spine and back: the plate's ground --------------------------------
      // `ground` is gradient stops (head to foot) or any fill
      let ground-fill = if type(ground) == array { gradient.linear(dir: ttb, ..ground) } else { ground }
      // (with a band the ground is one colour: it runs under the front too, so no hairline shows at the fold)
      place(top + left, rect(width: if band != none { page-width } else { front-x }, height: page-height, fill: ground-fill))

      // --- front: the plate, cut at the fold and the bleed --------------------
      place(top + left, dx: front-x, box(width: trim-width + BLEED, height: page-height, clip: true, {
        place(rect(width: 100%, height: 100%,
          fill: if front-ground != none { front-ground } else { ground-fill }))
        if plate != none {
          place(dx: plate-at.dx, dy: BLEED + plate-at.dy,
            box(width: plate-at.width, height: plate-at.height,
              image(plate, width: 100%, height: 100%)))
        }
      }))
    }
    // the ground pass ends here; the rest is the type over it
    if layer != "ground" {
    if band != none {
      place(top + left, rect(width: page-width, height: BLEED + band.height, fill: band.fill))
    }
    if wrap-art != none {
      place(top + left, wrap-art(spine-x, spine, page-height))
    }
    if art != none {
      place(top + left, dx: front-x, box(width: trim-width + BLEED, height: page-height, clip: true,
        place(dy: BLEED, art)))
    }

    // the title block, the house's order: author, rule, title, subtitle
    place(top + left, dx: front-x + SAFETY, dy: BLEED + title-y,
      box(width: if title-width != none { title-width } else { trim-width - 2 * SAFETY }, {
        set align(title-align)
        set par(spacing: 0pt, leading: 0.3em, justify: false)
        caps(author, 10pt, accent)
        v(0.16in)
        if title-align == left { line(length: 0.9in, stroke: 1.3pt + accent) } else { diamond-rule(accent, drawn: drawn-diamonds) }
        v(0.2in)
        text(font: DISPLAY, weight: "bold", size: title-size, fill: ink, title)
        if tail != none {
          linebreak()
          v(0.04in)
          text(font: DISPLAY, size: title-size * 0.66, fill: ink, tail)
        }
        if subtitle != none {
          v(0.22in)
          block(width: 100%, {
            set par(leading: 0.5em)
            // ink a shade lighter, mixed opaque (no transparency on a cover)
            text(style: "italic", size: 11pt, fill: color.mix((ink, 85%), (paper, 15%)), subtitle)
          })
        }
        // (a cover with edition-art sets its own front label in its art: The Young Man's Guide)
        if edition != none and edition-art == none {
          v(0.24in)
          box(stroke: (top: 0.6pt + accent, bottom: 0.6pt + accent), inset: (x: 0.04in, y: 0.07in),
            caps(edition, 8pt, accent))
        }
      }))
    place(top + left, dx: front-x, dy: BLEED, box(width: trim-width, height: trim-height,
      press-tab(trim-height - SAFETY - 1.18in)))

    // --- spine ------------------------------------------------------------------
    // Rules across head and foot, the seal at the foot. The author's surname
    // has a fixed place under the head rules, at the same height on every
    // book, so a shelf of these reads as a row of names: across the spine
    // when it is wide enough for the name at a readable size, otherwise
    // running down it from that same point. The title runs down the rest.
    // Everything inside what survives the trim.
    let safe = spine - 2 * SPINE_TRIM
    let spine-name = if spine-author == false { [] } else if spine-author != none { spine-author } else { author }
    let spine-title = if spine-title != none { spine-title } else { title }
    if band != none and spine - 2 * spine-clearance <= 0.06in {
      // a banded cover under about 110 pages: no room for type `spine-clearance` from both folds, so the spine
      // is plain, the band running across it
    } else if band != none and safe <= 0.2in {
      // a banded cover with a thin spine (about 100 to 180 pages): the name in the band and the title under it,
      // each on one line down the strip that is `spine-clearance` from both folds; no seal
      let w = spine - 2 * spine-clearance
      let size = calc.min(12pt, w / 0.7 * FIT)
      let down(from, to, body) = place(top + center, dy: from, rotate(90deg, reflow: true,
        box(width: to - from, height: spine, align(center + horizon, {
          set text(top-edge: "bounds", bottom-edge: "bounds")
          body
        }))))
      place(top + left, dx: spine-x, dy: BLEED, box(width: spine, height: trim-height, {
        set align(center)
        if spine-author != false {
          down(0.5in, band.height - 0.14in, text(font: SERIF, weight: "medium", size: size * 0.95, tracking: 0.1em,
            fill: band.text, upper(spine-name)))
        }
        down(band.height + 0.2in, trim-height - 0.5in, text(font: DISPLAY, weight: "bold", size: size, fill: ink,
          upper(spine-title)))
      }))
    } else if band != none {
      place(top + left, dx: spine-x, dy: BLEED, box(width: spine, height: trim-height, {
        set align(center)
        for (y, w, c) in ((0.42in, 1.2pt, band.accent), (0.48in, 0.5pt, band.accent)) {
          place(top + center, dy: y, rect(width: safe, height: w, fill: c))
        }
        for (y, w) in ((0.42in, 1.2pt), (0.48in, 0.5pt)) {
          place(bottom + center, dy: -y, rect(width: safe, height: w, fill: accent))
        }
        let s = calc.min(safe, 0.5in)
        if seal != none { place(bottom + center, dy: -0.62in, seal(width: s, roundel: label, fountain: paper)) }
        let foot = trim-height - 0.62in - s - 0.16in
        // a line of type running down the spine between two heights, as large as fits
        let down(from, to, body, most) = context {
          let w = measure(body(10pt)).width
          let size = calc.min(most, 10pt * ((to - from) / w))
          place(top + center, dy: from, rotate(90deg, reflow: true,
            box(width: to - from, height: safe, align(center + horizon, body(size)))))
        }
        if spine-author == false {
          place(top + center, dy: (0.48in + band.height) / 2 - 5pt, diamond(12pt, band.accent, drawn: true))
        } else {
          down(0.62in, band.height - 0.14in, size => text(font: SERIF, weight: "medium", size: size,
            tracking: 0.1em, fill: band.text, upper(spine-name)), calc.min(12pt, safe / 1in * 72pt * 0.5))
        }
        down(band.height + 0.2in, foot, size => text(font: DISPLAY, weight: "bold", size: size, fill: ink,
          spine-title), calc.min(20pt, safe / 1in * 72pt * 0.62))
      }))
    } else if safe > 0.2in {
      place(top + left, dx: spine-x, dy: BLEED, box(width: spine, height: trim-height, {
        set align(center)
        for (edge, sign) in ((top, 1.0), (bottom, -1.0)) {
          place(edge + center, dy: sign * 0.42in, rect(width: safe, height: 1.2pt, fill: accent))
          place(edge + center, dy: sign * 0.48in, rect(width: safe, height: 0.5pt, fill: accent))
        }
        let s = calc.min(safe, 0.5in)
        if seal != none {
          place(bottom + center, dy: -0.62in, seal(width: s, roundel: label, fountain: paper))
        }
        // where the name begins, and where the title must end (above the seal)
        let name-y = 0.66in
        let foot = trim-height - 0.62in - s - 0.16in
        let title-size = calc.min(14pt, safe / 1in * 72pt * 0.42)
        if spine-author == false {
          place(top + center, dy: name-y, rotate(90deg, reflow: true,
            box(width: foot - name-y, height: safe, align(center + horizon,
              text(font: DISPLAY, weight: "bold", size: calc.min(20pt, safe / 1in * 72pt * 0.62), fill: ink, spine-title)))))
        } else {
        let name-text(size) = text(font: SERIF, weight: "medium", size: size, tracking: 0.1em,
          fill: accent, upper(spine-name))
        context {
          // the name across the spine, as large as fits, up to 10.5pt
          let w = measure(name-text(10pt)).width
          let across = calc.min(10.5pt, 10pt * ((safe * 0.94) / w))
          if across >= 7pt {
            place(top + center, dy: name-y, name-text(across))
            place(top + center, dy: name-y + across * 1.25 + 0.06in,
              diamond(6pt, accent, drawn: drawn-diamonds))
            let top-y = name-y + across * 1.25 + 0.28in
            place(top + center, dy: top-y, rotate(90deg, reflow: true,
              box(width: foot - top-y, height: safe, align(center + horizon, {
                text(font: DISPLAY, weight: "bold", size: title-size, fill: ink, spine-title)
                if edition != none { h(0.1in); diamond(6pt, accent, drawn: drawn-diamonds); h(0.1in); if edition-art != none { box(baseline: 0pt, edition-art(title-size * 0.6 * 0.66)) } else { text(font: SERIF, weight: "medium", size: title-size * 0.6, tracking: 0.1em, fill: accent, upper(edition)) } }
              }))))
          } else {
            // a thin spine: the name runs down it from the same place, then the title
            place(top + center, dy: name-y, rotate(90deg, reflow: true,
              box(width: foot - name-y, height: safe, align(left + horizon, {
                name-text(calc.min(10.5pt, safe / 1in * 72pt * 0.55))
                h(0.12in)
                diamond(6pt, accent, drawn: drawn-diamonds)
                h(0.12in)
                text(font: DISPLAY, weight: "bold", size: title-size, fill: ink, spine-title)
                if edition != none { h(0.1in); diamond(6pt, accent, drawn: drawn-diamonds); h(0.1in); if edition-art != none { box(baseline: 0pt, edition-art(title-size * 0.6 * 0.66)) } else { text(font: SERIF, weight: "medium", size: title-size * 0.6, tracking: 0.1em, fill: accent, upper(edition)) } }
              }))))
          }
        }
        }
      }))
    } else if spine > 2 * spine-clearance {
      // A thin spine (about 80 to 170 pages). Lulu's trim can move the spine
      // 1/8in toward either cover, so nothing comes nearer a fold than
      // `spine-clearance`; in the strip between, the name and title run down
      // it on one line, sized so their ink fills the strip (`FIT`) and centred
      // on the ink itself, a rule across head and foot as wide, and
      // the seal at the foot where the strip is wide enough for it to read.
      let w = spine - 2 * spine-clearance
      let size = calc.min(10pt, w / 0.7 * FIT)
      let s = if w >= 0.15in { w } else { 0in }
      place(top + left, dx: spine-x, dy: BLEED, box(width: spine, height: trim-height, {
        set align(center)
        for (edge, sign) in ((top, 1.0), (bottom, -1.0)) {
          place(edge + center, dy: sign * 0.42in, rect(width: w, height: 0.8pt, fill: accent))
        }
        if seal != none and s > 0in {
          place(bottom + center, dy: -0.58in, seal(width: s, roundel: label, fountain: paper))
        }
        place(top + center, dy: 0.66in, rotate(90deg, reflow: true,
          box(width: trim-height - 1.32in - s - 0.3in, height: spine, align(left + horizon, {
            set text(top-edge: "bounds", bottom-edge: "bounds")
            text(font: SERIF, weight: "medium", size: size * 0.9, tracking: 0.1em, fill: accent,
              upper(spine-name))
            h(0.1in)
            // drawn, not a glyph: at half the lettering's size it fell under Lulu's
            // 5pt type floor on thin spines (a warning on Grace Abounding)
            box(height: size * 0.7, align(horizon, rotate(45deg, square(size: size * 0.22, fill: accent))))
            h(0.1in)
            text(font: DISPLAY, weight: "bold", size: size, fill: ink, upper(spine-title))
            if edition != none { h(0.1in); box(height: size * 0.7, align(horizon, rotate(45deg, square(size: size * 0.22, fill: accent)))); h(0.1in); if edition-art != none { box(baseline: 0pt, edition-art(size * 0.7 * 0.66)) } else { text(font: SERIF, weight: "medium", size: size * 0.7, tracking: 0.1em, fill: accent, upper(edition)) } }
          }))))
      }))
    }

    // --- back ---------------------------------------------------------------------
    place(top + left, dx: back-x + SAFETY, dy: BLEED + SAFETY,
      box(width: trim-width - 2 * SAFETY, height: trim-height - 2 * SAFETY, {
        set align(center)
        v(if band != none { band.height - SAFETY + 0.55in } else { 0.55in })
        if epigraph != none {
          diamond-rule(accent, width: 1.2in, drawn: drawn-diamonds)
          v(0.3in)
          block(width: 100%, inset: (x: 0.1in), {
            set par(justify: false, leading: 0.7em)
            text(size: 11.5pt, style: "italic", fill: ink, epigraph)
          })
          if epigraph-source != none {
            v(0.2in)
            caps(epigraph-source, 8.5pt, accent, tracking: 0.16em)
          }
          v(0.3in)
          diamond-rule(accent, width: 1.2in, drawn: drawn-diamonds)
        }
        v(1fr)
        // the press at the foot, left; the lower right kept clear for a
        // barcode (2in x 1.2in) once the book has an ISBN (a pocket trim keeps
        // less clear, so the press's name stays on one line)
        grid(columns: (1fr, auto), align: (left + bottom, right + bottom),
          grid(columns: 2, column-gutter: 0.12in, align: left + horizon,
            if seal != none { seal(width: 0.46in, roundel: label, fountain: paper) },
            if press-name != none { press-name.back } else { caps([Common Weal Press], 7pt, accent, tracking: 0.2em) }),
          if isbn != none {
            stack(box(fill: white, width: 2in, height: 1.2in), v(0.06in),
              text(size: 7.5pt)[ISBN #isbn])
          } else { box(width: calc.min(2in, trim-width - 2 * SAFETY - 2.1in), height: 1.2in) })
      }))
    }
  })
}
