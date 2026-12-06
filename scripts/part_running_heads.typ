// Running heads for a print volume made of several works (A Surprising Work of God): the left-hand
// page carries the name of the part (the level-1 heading) the page is in, instead of the volume's
// title; the right-hand page keeps the chapter's short title. The same head as the template's
// (fgbooks 0.15.0: no head on a part or chapter opening or on a blank page, small capitals at 0.9em,
// a title too long for the line set smaller down to 70%, a rule under it), only the left text differs.
//
//   #import "../../../scripts/part_running_heads.typ": part-running-heads
//   #show: part-running-heads.with(main: ("Full part heading": [A Letter to ...], ...))
//
// `names` maps a part heading's plain text to the name the left-hand head shows; a part not listed
// shows its heading as it is. Where the chapter is the work itself (its title the part's own, so the two
// heads would read the same: the editor, 2026-12-05), the right-hand head gives the chapter's current
// section (a level-3 heading) if it has one, else `main[part]`, words saying what the work is ("A
// Letter to Dr. Benjamin Colman").

#let _plain(it) = {
  if type(it) == str { it }
  else if it.has("text") { it.text }
  else if it.has("children") { it.children.map(_plain).join() }
  else if it.has("body") { _plain(it.body) }
  else if it == [ ] { " " }
  else { "" }
}

#let part-running-heads(names: (:), main: (:), doc) = {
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
    if parts.len() == 0 { return }
    let p = parts.last().body
    let part = names.at(_plain(p), default: p)
    if _plain(p) == _plain(short-title) {
      // the work's main text: its current section, else what the work is
      let ch = query(selector(heading.where(level: 2)).before(here())).last()
      let secs = query(selector(heading.where(level: 3)).after(ch.location()).before(here()))
      short-title = if secs.len() > 0 { secs.last().body } else { main.at(_plain(p), default: short-title) }
    }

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
