// Running heads for a print volume made of several works (A Surprising Work of God): the left-hand
// page carries the name of the part (the level-1 heading) the page is in, instead of the volume's
// title; the right-hand page keeps the chapter's short title. The same head as the template's
// (fgbooks 0.15.0: no head on a part or chapter opening or on a blank page, small capitals at 0.9em,
// a title too long for the line set smaller down to 70%, a rule under it), only the left text differs.
//
//   #import "../../../scripts/part_running_heads.typ": part-running-heads
//   #show: part-running-heads.with(title: [Volume title], names: ("Full part heading": [Running head], ...))
//
// `names` maps a part heading's plain text to the name the head shows; a part not listed shows its
// heading as it is. Where the chapter's title is the part's own (the work's main text), the two heads
// would read the same, so the left-hand page gives the volume's `title` instead (the editor, 2026-12-05).

#let _plain(it) = {
  if type(it) == str { it }
  else if it.has("text") { it.text }
  else if it.has("children") { it.children.map(_plain).join() }
  else if it.has("body") { _plain(it.body) }
  else if it == [ ] { " " }
  else { "" }
}

#let part-running-heads(title: none, names: (:), doc) = {
  set page(header: context {
    let i = here().page()
    // a blank page kept for page parity (the template's <empty-page-start>/<empty-page-end> marks)
    let empty = query(<empty-page-start>).zip(query(<empty-page-end>)).any(((s, e)) =>
      s.location().page() < i and i < e.location().page())
    if empty { return }
    if query(heading.where(level: 1)).any(it => it.location().page() == i) { return }
    if query(heading.where(level: 2)).any(it => it.location().page() == i) { return }

    let short-title = {
      let meta = query(selector(metadata).before(here()))
        .filter(it => it.value != none and it.label == <short>)
      if meta.len() > 0 { meta.last().value } else {
        let before = query(selector(heading.where(level: 2)).before(here()))
        if before != () { before.last().body }
      }
    }
    if short-title == none { return }

    let parts = query(selector(heading.where(level: 1)).before(here()))
    let part = if parts.len() > 0 {
      let p = parts.last().body
      if title != none and _plain(p) == _plain(short-title) { title } else { names.at(_plain(p), default: p) }
    }
    if part == none { return }

    set text(0.9em)
    let fit(body, width) = {
      let w = measure(body).width
      if w <= width { body } else { text(size: calc.max(width / w, 0.7) * 1em, body) }
    }
    layout(size => grid(
      columns: (1fr, 10fr, 1fr),
      align: (left, center, right),
      row-gutter: 0pt,
      if calc.even(i) [#i],
      fit(smallcaps(if calc.even(i) { part } else { short-title }), size.width * 10 / 12),
      if calc.odd(i) [#i],
    ))
    v(-0.4em)
    line(length: 100%, stroke: 0.5pt)
  })
  doc
}
