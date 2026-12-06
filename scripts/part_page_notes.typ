// Part pages that carry a descriptive note under the part's title (the editor, 2026-12-05, card #410:
// A Surprising Work of God's three parts show their works' own title-page lines).
//
// fgbooks 0.15.0's part page (the level-1 heading rule in lib.typ) sets only the title. This sets the same
// page, line for line, with the part's note below the rule; a part with no note is left to the template.
// If the template's part page changes, change it here too.
//
//   #import "../../../scripts/part_page_notes.typ": part-page-notes
//   #show: part-page-notes.with(("Full part heading": [the note, ...], ...))
//
// `notes` maps a part heading's plain text to its note (content). Keep it with part-running-heads: both
// read the template's <empty-page-start>/<empty-page-end> marks around a part page.

#let _plain(it) = {
  if type(it) == str { it }
  else if it == [ ] { " " }
  else if it.has("text") { it.text }
  else if it.has("children") { it.children.map(_plain).join() }
  else if it.has("body") { _plain(it.body) }
  else { "" }
}

#let part-page-notes(notes, doc) = {
  show heading.where(level: 1): it => {
    let note = notes.at(_plain(it.body), default: none)
    if note == none { return it }
    // the template's detectable-pagebreak, then its part page
    [#metadata(none) <empty-page-start>]
    pagebreak(to: "odd")
    [#metadata(none) <empty-page-end>]
    let number = if it.numbering != none { counter(heading).display(it.numbering) }
    page(header: none, {
      v(1fr)
      align(center, {
        if number != none {
          text(14pt, tracking: 0.2em, upper[Part #number])
          v(1.5em)
        }
        line(length: 30%, stroke: 0.75pt)
        v(1em)
        text(28pt, weight: 700, smallcaps(it.body))
        v(1em)
        line(length: 30%, stroke: 0.75pt)
        v(1.6em)
        block(width: 78%, {
          set text(size: 10.5pt)
          set par(leading: 0.6em, spacing: 0.9em, first-line-indent: 0pt, justify: false)
          note
        })
      })
      v(1fr)
      [#metadata(none) <empty-page-start>]
    })
    pagebreak(to: "odd", weak: true)
    [#metadata(none) <empty-page-end>]
  }
  doc
}
