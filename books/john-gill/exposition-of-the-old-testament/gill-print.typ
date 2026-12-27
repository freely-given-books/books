#import "@preview/droplet:0.3.1": dropcap
#import "@local/fgbooks:0.15.0": publisher-page
// Gill in print: 6x9, 8.5 pt, two columns (editor 12-21); Libertinus Serif as on the site. intro=1|2 columns.
#let I = int(sys.inputs.at("intro", default: "1"))
#let ROM = ("I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV","XVI","XVII","XVIII","XIX","XX","XXI","XXII","XXIII","XXIV","XXV","XXVI","XXVII","XXVIII")
#let cl(b) = text(weight: 600, style: "normal", b)
#let vl(b) = text(weight: 600, b)
#let dc(b) = b
// Arabic and Syriac hang far below the line: in the notes, set close, the line takes the room its letters need
#let deep(b) = context if text.size < 7.5pt { text(bottom-edge: "bounds", b) } else { b }
#let fx(l, b) = if l == "ar" { deep(text(font: "Noto Naskh Arabic", size: 0.86em, lang: "ar", dir: rtl, style: "normal", b)) } else if l == "syr" { deep(text(font: ("Noto Sans Syriac", "Noto Serif Hebrew"), size: 0.86em, lang: "syr", dir: rtl, style: "normal", b)) } else if l == "he" { text(font: "Noto Serif Hebrew", size: 0.9em, lang: "he", dir: rtl, style: "normal", b) } else { text(style: "normal", b) }
#let dropped(l, b) = { set par(first-line-indent: 0pt); dropcap(height: 3, gap: 3pt, hanging-indent: 0pt, overhang: 0pt, l + b) }
#let vs(c, a, b) = [#metadata((c, a, b))<vs>]
// the volumes' numbers: each Testament by itself, as Gill numbered his sets (editor 12-25); true = one count, Genesis I to Revelation XVII
#let ONECOUNT = false
#let S = 8.5pt
#let LD = 0.52em
// the running head: page, book, and the verses on the page (1:1-9)
#let spans(all) = { let d = (:); let prev = none; for m in all { let (c, a, b) = m.value; let p = str(m.location().page()); if p not in d { d.insert(p, (pre: prev, first: m, last: none)) }; d.at(p).last = m; prev = m }; d }
#let ref-range(name) = context {
  let pg = here().page()
  if query(<opening>).any(m => m.location().page() == pg) { return none }
  let mine = query(selector(<vs>).after(query(selector(<opening>).before(here())).last().location()))
  let on = mine.filter(m => m.location().page() == pg)
  let r = none
  if mine.len() > 0 {
    let pre = if on.len() > 0 { mine.at(mine.position(m => m.location() == on.first().location()) - 1, default: none) } else { mine.filter(m => m.location().page() < pg).at(-1, default: none) }
    if pre != none and pre.location().page() > pg { pre = none }
    let first = if pre != none { pre.value } else if on.len() > 0 { on.first().value }
    if on.len() > 0 { let p = on.first().location().position(); if p.y < 0.85in and p.x < 2in { first = on.first().value } }
    let last = if on.len() > 0 { on.last().value } else { first }
    if first != none { r = if first.at(0) == last.at(0) [#first.at(0):#first.at(1)#if last.at(2) != first.at(1) [–#last.at(2)]] else [#first.at(0):#first.at(1)–#last.at(0):#last.at(2)] }
  }
  set text(size: 8.5pt)
  let n = text(size: 9pt, str(counter(page).get().first()))
  let mid = text(tracking: 0.08em, upper(name))
  if calc.odd(counter(page).get().first()) { grid(columns: (1fr, auto, 1fr), [], mid, align(right)[#r #h(1.2em) #n]) } else { grid(columns: (1fr, auto, 1fr), [#n #h(1.2em) #r], mid, []) }
}
#let gill(name: "", body) = {
  set document(title: name)
  set page(width: 6in, height: 9in, margin: (inside: 1.115in, outside: 0.51in, top: 0.75in, bottom: 0.6in), header-ascent: 0.13in, footer-descent: 0.005in,
    header: none, footer: none)
  set columns(gutter: 0.2in)
  set text(font: ("Libertinus Serif", "Noto Serif Hebrew"), size: S, lang: "en", hyphenate: true, number-type: "lining")
  set par(justify: true, leading: LD, first-line-indent: (amount: 1em, all: true), spacing: LD)
  show heading: it => { set text(size: 11pt, weight: "regular"); it.body }
  set footnote(numbering: "a")
  set footnote.entry(indent: 0pt, gap: 0.3em, clearance: 0.6em, separator: line(length: 25%, stroke: 0.4pt))
  show footnote.entry: set text(size: 7pt)
  show footnote.entry: set par(leading: 0.42em, first-line-indent: 0pt)
  body
  // for the release's check (colophon, note_faults): the page of each note's marker, and the pages it begins and ends on
  context { let at(l) = query(l).map(m => m.location().page()); [#metadata(at(<note-mark>).zip(at(<note-start>), at(<note-end>)))<note-pages>] }
}
// the notes under one-column text stand in as far as the text does (editor 12-25); the sheets of two columns keep the full width
#let INSET = 0.3in
// (it must stand outside "set page": typst takes the notes' style from where the page run begins)
#let innotes(b) = { set footnote.entry(separator: pad(left: INSET, line(length: 25%, stroke: 0.4pt))); show footnote.entry: it => pad(x: INSET, it); b }
#let introbody(b) = { set text(size: 10pt); set par(leading: 0.62em, spacing: 0.62em); pad(x: INSET, b) }
#let bookhead(book, title, intro, over: [AN EXPOSITION, #emph[etc.]]) = {
  set par(first-line-indent: 0pt); [#metadata(none)<opening>]; place(hide(heading(level: 1, outlined: true, bookmarked: true, book)))
  align(center, {
    v(0.3in)
    line(length: 100%, stroke: 1.2pt); v(2.2pt, weak: true); line(length: 100%, stroke: 0.4pt)
    v(0.2in, weak: true)
    { set par(justify: false); text(size: 10.5pt, tracking: 0.18em, hyphenate: false, over) }
    v(0.24in, weak: true)
    { set par(justify: false); text(size: 21pt, hyphenate: false, title) }
    v(0.22in, weak: true)
    line(length: 1.1in, stroke: 0.4pt)
    v(0.22in, weak: true)
  })
  introbody(intro)
}
#let introtail(p1, b) = introbody({ set par(first-line-indent: (amount: 1em, all: true)); if p1 != none { par(first-line-indent: 0pt, p1) }; b })
#let w(i) = [#metadata(i)<w>]
#let e(i) = [#metadata(i)<e>]
#let sheet(n, book, b) = {
  set page(columns: n, header: { counter(footnote).update(0); ref-range(book) },
    footer: context if query(<opening>).any(m => m.location().page() == here().page()) { align(center, text(size: 9pt, counter(page).display())) })
  b
}
#let handnotes(..n) = place(bottom, float: true, scope: "parent", clearance: 0.6em, block(width: 100%, { set text(size: 7pt); set par(leading: 0.42em, spacing: 0.3em, first-line-indent: 0pt, justify: true)
  line(length: 12%, stroke: 0.4pt); v(0.55em, weak: true)
  for (i, b) in n.pos().enumerate() { par[#super("abcdefghijklmnopqrstuvwxyz".at(i))#b] } }))
#let onecol(book, ..b) = if b.pos().len() > 0 { innotes(sheet(1, book, b.pos().first())) } else { x => innotes(sheet(1, book, x)) }
#let twocol(book, b) = sheet(2, book, b)
// a psalm's own title: never parted from the lines after it
#let sub(b) = block(above: LD, below: 0.85em, sticky: true, b)
#let chap(n, t, short: auto) = block(above: 1.9em, below: 1em, width: 100%, sticky: true, breakable: false, { set par(first-line-indent: 0pt); align(center, text(size: 11pt, tracking: 0.12em, heading(level: 2, supplement: if short == auto { [#n] } else { short }, t))) })
#let summ(b) = par(first-line-indent: 0pt, b)

// a volume's preface, before its first book: the head the introductions have, pages i, ii ...
#let preface(what, b) = {
  counter(page).update(1)
  set footnote.entry(separator: pad(left: INSET, line(length: 25%, stroke: 0.4pt))); show footnote.entry: it => pad(x: INSET, it)   // before the page is set, or the notes do not follow
  set page(header: context { counter(footnote).update(0); set text(size: 8.5pt)
      if query(<prefopen>).any(m => m.location().page() == here().page()) { return none }
      let n = text(size: 9pt, counter(page).display("i")); let mid = text(tracking: 0.08em)[THE PREFACE]
      if calc.odd(counter(page).get().first()) { grid(columns: (1fr, auto, 1fr), [], mid, align(right, n)) } else { grid(columns: (1fr, auto, 1fr), n, mid, []) } },
    footer: context if query(<prefopen>).any(m => m.location().page() == here().page()) { align(center, text(size: 9pt, counter(page).display("i"))) })
  { set par(first-line-indent: 0pt); [#metadata(none)<prefopen>]; place(hide(heading(level: 1, outlined: true, bookmarked: true, "The Preface to the " + what)))
    align(center, { v(0.3in); line(length: 100%, stroke: 1.2pt); v(2.2pt, weak: true); line(length: 100%, stroke: 0.4pt); v(0.3in, weak: true)
      text(size: 21pt)[The Preface]; v(0.12in, weak: true); text(size: 11pt, style: "italic")[to the #what]; v(0.22in, weak: true); line(length: 1.1in, stroke: 0.4pt); v(0.22in, weak: true) }) }
  introbody(b)
  pagebreak(weak: true, to: "odd"); counter(page).update(1)
}
#let front(vn, vname, testament: "NEW TESTAMENT", years: "1746–48", toc: 1) = {   // toc: a contents page a line or two too long set closer, to stand on one page
  set par(first-line-indent: 0pt, justify: false)
  let num = numbering("I", vn + if ONECOUNT and testament.starts-with("NEW") { 11 } else { 0 })
  page(align(center, { v(1.5in)
    text(size: 13pt, tracking: 0.2em)[AN]; v(0.12in)
    text(size: 27pt, weight: "bold", tracking: 0.04em)[Exposition]; v(0.12in)
    text(size: 13pt, tracking: 0.14em)[OF THE #testament]; v(0.3in); line(length: 1.65in, stroke: 0.6pt); v(0.3in)
    text(size: 17pt, style: "italic", vname); v(0.16in); text(size: 11pt, tracking: 0.14em)[VOLUME #num]; v(0.5in)
    text(size: 9pt)[◆]; v(0.35in); text(size: 14pt, smallcaps[John Gill]) }))
  page(publisher-page(note: [Set from the first edition, London, #years.]))
  page({ v(0.2in); align(center, text(size: 15pt, tracking: 0.08em)[Contents]); v(0.35in)
    context { let hs = query(heading.where(level: 1)); let cs = query(heading.where(level: 2)); set text(size: 10pt)
      for (i, h) in hs.enumerate() {
        let nx = if i + 1 < hs.len() { hs.at(i + 1).location().page() } else { 9999 }
        let mine = cs.filter(c => c.location().page() >= h.location().page() and c.location().page() < nx)
        let pn(l) = str(counter(page).at(l).first()); let pre = h.body.text.starts-with("The Preface")
        block(above: 2.3em * toc, below: 1.15em * toc, sticky: true, link(h.location())[#text(size: 12.5pt, h.body) #box(width: 1fr, repeat(gap: 0.25em)[.]) #if pre { numbering("i", counter(page).at(h.location()).first()) } else { pn(h.location()) }])
        block(inset: (left: 0.6em), grid(columns: (1fr,) * 4, column-gutter: 0.3in, row-gutter: 0.95em * toc, ..mine.map(c => link(c.location())[#c.supplement #box(width: 1fr, repeat(gap: 0.25em)[.]) #pn(c.location())])))
      } } })
  pagebreak(weak: true, to: "odd"); counter(page).update(1)
}
#let label(b) = block(above: 0.4em, below: 0.75em, sticky: true, b)
// a note, saying where it is set (note-pages, above)
#let footnote(b) = { std.footnote({ [#metadata(none)<note-start>]; b; [#metadata(none)<note-end>] }); [#metadata(none)<note-mark>] }
