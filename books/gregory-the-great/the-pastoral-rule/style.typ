// What the two print files share: the contents and the running heads.

// "Chapter IV. That ...", "4. How ...", "Prologue": the chapter as the running head names it
#let _text(b) = if b.has("text") { b.text } else if b.has("children") {
  b.children.map(_text).join() } else if b == [ ] { " " } else { "" }
#let _num(h) = {
  let t = _text(h.body)
  let m = t.match(regex("^\s*(?:Chapter ([IVXL]+)|(\d+))\."))
  if m == none { if t.starts-with("Prologue") { "Prologue" } } else if m.captures.at(0) != none {
    m.captures.at(0) } else { m.captures.at(1) }
}
#let _short(h) = {
  let t = _text(h.body)
  let m = t.match(regex("^Part \w+"))
  if m != none { m.text } else { t }
}

// Running heads: the left-hand page names the Part, the right-hand page the chapters on that page. No
// head on a page that opens a Part, nor on a blank page (the template's <empty-page-...> marks).
#let part-heads(doc) = {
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
    let before = subs.filter(h => h.location().page() < i)
    let on = subs.filter(h => h.location().page() == i)
    // a chapter opening at the very top of the page: nothing of the one before stands on it
    if on.len() > 0 and on.first().location().position().y < 1.25in { before = () }
    let shown = (before.slice(calc.max(0, before.len() - 1)) + on)
    let nums = shown.map(_num).filter(n => n != none)
    let rhead = if nums.len() == 0 { [#_short(work)] } else if nums.first() == nums.last() {
      if nums.first() == "Prologue" { [Prologue] } else { [Chapter #nums.first()] }
    } else if nums.first() == "Prologue" { [Prologue – Chapter #nums.last()] } else {
      [Chapters #nums.first()–#nums.last()] }
    set text(0.9em)
    layout(size => grid(
      columns: (1fr, 10fr, 1fr),
      align: (left, center, right),
      if calc.even(i) [#i],
      smallcaps(if calc.even(i) { if _short(work).starts-with("Part") [The Pastoral Rule · #_short(work)] else [#_short(work)] } else { rhead }),
      if calc.odd(i) [#i],
    ))
    v(-0.4em)
    line(length: 100%, stroke: 0.5pt)
  })
  doc
}

// The centred line under a title (Barmby's name) has room below it
#let title-lines(doc) = {
  show align: it => if it.alignment == center { it; v(0.9em) } else { it }
  doc
}

// Where each note is set, for the release's check (colophon's note_faults, NOTE_PAGES in
// source/editorial.py): the notes are numbered afresh in each Part, so the check cannot follow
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

// The contents: the Parts with their chapters (the template lists Parts only), and no chapter title
// broken at a hyphen
#let whole-titles(doc) = {
  show heading: set text(hyphenate: false)
  doc
}
#let contents = {
  show outline.entry: it => {
    let loc = it.element.location()
    let top = it.level == 2
    set text(hyphenate: false, size: if top { 1em } else { 0.88em }, weight: if top { "bold" } else { "regular" })
    block(sticky: top, above: if top { 0.9em } else { 0.46em }, below: 0.46em,
      inset: (left: if top { 0em } else { 1em }), width: 100%, link(loc, grid(
        columns: (1fr, 1.8em), align: (left, right + bottom),
        par(first-line-indent: 0pt, justify: false, leading: 0.55em, hanging-indent: if top { 0em } else { 1.3em },
          [#it.element.body #box(width: 1fr, if top { [] } else { it.fill })]), str(loc.page()))))
  }
  text(1.2em, weight: "bold")[Contents]
  outline(title: none, depth: 3)
  pagebreak(to: "odd", weak: true)
}
