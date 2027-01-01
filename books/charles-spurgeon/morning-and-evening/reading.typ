// Morning and Evening: the print volumes' page design (layout-test/day.typ and reading.typ,
// approved by the editor 2026-12-06). 6x9in, Libertinus Serif 10.5pt; one reading to a page:
// the date alone in bold, centred; the verse line in italics, never hyphenated, its
// "— Reference" never split from itself; clear space before the reading; hymn verses indented
// with space above and below; Spurgeon's capital runs in small capitals (marked in the TEI,
// set here all-small-caps); the running head the page number alone, at the outer corner.
// A long reading runs on to the next page; the next reading starts on a new page.
//
// Every chapter file imports `chapter` and `text-line` (editorial.py TYPST_PREAMBLE); the two
// volume files (morning-and-evening-vol-1.typ, -vol-2.typ) `#show: volume` after the template.

#let lead = 0.78

// #chapter[January 1 ◆ Morning][January 1]: a reading's heading (colophon's review reads a #chapter line as the file title). The first argument is the
// ebook's title; the print volumes set the second, the date alone. The Modern English ebook is
// made from these files by Typst's HTML export (tei_epub.py --chapters), so there the heading is
// the first, as the Classic ebook's from the TEI ("January 1 ◆ Evening").
#let chapter(title, short) = context if target() == "html" {
  heading(level: 2, title)
  v(1.3em)
} else {
  pagebreak(weak: true)
  // a level-2 heading for the PDF's bookmarks, set as the design's one line
  heading(level: 2, outlined: true, bookmarked: true, short)
  v(1.3em)
}

// #text-line[#emph[“Continue in prayer.”]] then #text-ref[Col 4:2]: the verse (in italics as
// printed) and its reference, two blocks in the chapter file (so colophon lines each up with its
// printed paragraph), set as one centred line: text-line keeps the verse, text-ref sets both.
#let verse-held = state("verse-held", none)
#let text-line(verse) = verse-held.update(verse)
#let text-ref(ref) = context {
  let verse = verse-held.get()
  v(0.5em, weak: true)
  block(width: 100%, {
    set par(first-line-indent: 0pt, justify: false, spacing: 0.5em)
    set align(center)
    set text(hyphenate: false)
    par[#verse #box[— #ref]]
  })
  v(1.1em, weak: true)
}

#let volume(body) = {
  set page(
    header-ascent: 0.15in,
    header: context {
      let n = here().page()
      set text(0.8em)
      if calc.odd(n) { h(1fr); [#n] } else { [#n]; h(1fr) }
    },
  )
  set text(size: 10.5pt, hyphenate: true)
  set par(spacing: lead * 1em, leading: lead * 1em, first-line-indent: 12pt, justify: true)
  set smallcaps(all: true)
  show heading.where(level: 2): it => align(center, block(above: 1em, below: 0pt,
    par(first-line-indent: 0pt, text(1.15em, weight: "bold", it.body))))
  // hymn verses: indented, a little closer set, space above and below
  show quote.where(block: true): it => block(above: 0.9em, below: 0.9em, pad(left: 2em,
    par(first-line-indent: 0pt, justify: false, leading: lead * 0.85em, it.body)))
  body
}
