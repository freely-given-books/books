// What the two print files share: the running heads, and the small bold section numbers of our
// translation (#super[*2*] in chapters/modern).

// Running heads: the left-hand page names the writing, the right-hand page its chapters on that
// page ("Chapters 44-45"), so that "1 Clement 44" is found as a verse is in a Bible. No head on a
// page that opens a writing, nor on a blank page (the template's <empty-page-...> marks).
#let _num(h) = {
  let t = if h.body.has("text") { h.body.text } else if h.body.has("children") {
    h.body.children.map(c => if c.has("text") { c.text } else { " " }).join() } else { "" }
  let m = t.match(regex("^\s*(\d+)\."))
  if m != none { int(m.captures.first()) }
}
#let writing-heads(doc) = {
  set page(header: context {
    let i = here().page()
    let empty = query(<empty-page-start>).zip(query(<empty-page-end>)).any(((s, e)) =>
      s.location().page() < i and i < e.location().page())
    if empty { return }
    let works = query(heading.where(level: 2)).filter(h => h.location().page() <= i)
    if works.len() == 0 or works.last().location().page() == i { return }
    let work = works.last()
    let subs = query(selector(heading.where(level: 3)).after(work.location()))
      .filter(h => h.location().page() <= i and h.at("label", default: none) != <bookmark-only>)
    // the chapter the page begins in, and the last one that begins on it
    let before = subs.filter(h => h.location().page() < i)
    let on = subs.filter(h => h.location().page() == i)
    // a chapter opening at the very top of the page: nothing of the one before stands on it
    if on.len() > 0 and on.first().location().position().y < 1.25in { before = () }
    let shown = (before.slice(calc.max(0, before.len() - 1)) + on)
    let nums = shown.map(_num).filter(n => n != none)
    let intro = _num(work) == none and repr(work.body).contains("Introduction")
    let rhead = if intro { [Introduction] } else if nums.len() == 0 { work.body } else if (
      nums.first() == nums.last()) { [Chapter #nums.first()] } else { [Chapters #nums.first()–#nums.last()] }
    set text(0.9em)
    let fit(body, width) = {
      let w = measure(body).width
      if w <= width { body } else { text(size: calc.max(width / w, 0.7) * 1em, body) }
    }
    layout(size => grid(
      columns: (1fr, 10fr, 1fr),
      align: (left, center, right),
      if calc.even(i) [#i],
      fit(smallcaps(if calc.even(i) { work.body } else { rhead }), size.width * 10 / 12),
      if calc.odd(i) [#i],
    ))
    v(-0.4em)
    line(length: 100%, stroke: 0.5pt)
  })
  doc
}

// The centred line under a title (what the writing is; Lightfoot's name) has room below it
#let title-lines(doc) = {
  show align: it => if it.alignment == center { it; v(0.9em) } else { it }
  doc
}

// Section numbers: small, bold, close to the word they stand before
#let section-numbers(doc) = {
  show super: it => if it.body.func() == strong {
    // boxed and joined, so a line never ends on a number whose sentence begins the next
    box(inset: (right: 0.08em), text(size: 0.62em, weight: "bold", baseline: -0.38em, it.body.body)) + "\u{2060}"
  } else { it }
  doc
}

// Where each note is set, for the release's check (colophon's note_faults, NOTE_PAGES in
// source/editorial.py): the notes are numbered afresh in each writing, so the check cannot follow
// their numbers. The page of each note's marker, and the pages it begins and ends on
#let note-pages(doc) = {
  show footnote: it => it + [#metadata(none)<note-mark>]
  // an entry as Typst sets it, with the two marks
  show footnote.entry: it => {
    let loc = it.note.location()
    h(it.indent) + link(loc, super(numbering(it.note.numbering, ..counter(footnote).at(loc))))
    h(0.05em, weak: true) + [#metadata(none)<note-start>] + it.note.body + [#metadata(none)<note-end>]
  }
  doc
  context {
    let at(l) = query(l).map(m => m.location().page())
    [#metadata(at(<note-mark>).zip(at(<note-start>), at(<note-end>)))<note-pages>]
  }
}
