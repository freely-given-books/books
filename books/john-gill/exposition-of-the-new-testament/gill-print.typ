#import "@local/fgbooks:0.15.0": publisher-page
#import "@local/fgbooks-commentary:0.1.0": *
// Gill in print: 6x9, 8.5 pt, two columns (editor 12-21); Libertinus Serif as on the site. the page is fgbooks-commentary's.
#let cl(b) = text(weight: 600, style: "normal", b)
#let vl(b) = text(weight: 600, b)
#let dc(b) = b
#let fx = foreign
// the volumes' numbers: each Testament by itself, as Gill numbered his sets (editor 12-25); true = one count, Genesis I to Revelation XVII
#let ONECOUNT = false
#let S = 8.5pt
#let LD = 0.52em
#let gill(name: "", body) = commentary(name: name, fonts: ("Libertinus Serif", "Noto Serif Hebrew"), size: S, leading: LD, indent: 1em, heading-size: 11pt,
  margin: (inside: 1.115in, outside: 0.51in, top: 0.75in, bottom: 0.6in), header-ascent: 0.13in, footer-descent: 0.005in,
  notes: (size: 7pt, leading: 0.42em, gap: 0.3em, clearance: 0.6em), note-numbering: "a", one-width: false, body)
// the notes under one-column text stand in as far as the text does (editor 12-25); the sheets of two columns keep the full width
#let INSET = 0.3in
// (it must stand outside "set page": typst takes the notes' style from where the page run begins)
#let innotes(b) = { set std.footnote.entry(separator: pad(left: INSET, line(length: 25%, stroke: 0.4pt))); show std.footnote.entry: it => pad(x: INSET, it); b }
#let introbody(b) = { set text(size: 10pt); set par(leading: 0.62em, spacing: 0.62em); pad(x: INSET, b) }
#let bookhead(book, title, intro, over: [AN EXPOSITION, #emph[etc.]]) = {
  set par(first-line-indent: 0pt); opening(book)
  ruled(over, title, size: 21pt, above: 0.2in, below: 0.22in)
  introbody(intro)
}
#let introtail(p1, b) = introbody({ set par(first-line-indent: (amount: 1em, all: true)); if p1 != none { par(first-line-indent: 0pt, p1) }; b })
#let w(i) = [#metadata(i)<w>]
#let e(i) = [#metadata(i)<e>]
#let sheet = sheet.with(size: 8.5pt, number-size: 9pt, number: counted-number)
#let handnotes(..n) = place(bottom, float: true, scope: "parent", clearance: 0.6em, block(width: 100%, { set text(size: 7pt); set par(leading: 0.42em, spacing: 0.3em, first-line-indent: 0pt, justify: true)
  line(length: 12%, stroke: 0.4pt); v(0.55em, weak: true)
  for (i, b) in n.pos().enumerate() { par[#super("abcdefghijklmnopqrstuvwxyz".at(i))#b] } }))
#let onecol(book, ..b) = if b.pos().len() > 0 { innotes(sheet(1, book, b.pos().first())) } else { x => innotes(sheet(1, book, x)) }
#let twocol(book, b) = sheet(2, book, b)
// a psalm's own title: never parted from the lines after it
#let sub(b) = block(above: LD, below: 0.85em, sticky: true, b)
#let chap = chapter
#let summ(b) = par(first-line-indent: 0pt, b)

// a volume's preface, before its first book: the head the introductions have, pages i, ii ...
#let preface(what, b) = {
  counter(page).update(1)
  set std.footnote.entry(separator: pad(left: INSET, line(length: 25%, stroke: 0.4pt))); show std.footnote.entry: it => pad(x: INSET, it)   // before the page is set, or the notes do not follow
  set page(header: { counter(std.footnote).update(0); context if not opens(<prefopen>) { set text(size: 8.5pt)
      page-head(text(tracking: 0.08em)[THE PREFACE], text(size: 9pt, numbering("i", counted-number(here()))), odd: calc.odd(counted-number(here()))) } },
    footer: opening-foot(<prefopen>, size: 9pt, number: counted-number, pattern: "i"))
  { [#metadata(none)<prefopen>]; place(hide(heading(level: 1, outlined: true, bookmarked: true, "The Preface to the " + what)))
    ruled(none, [The Preface], under: [to the #what], size: 21pt, above: 0.3in, below: 0.22in) }
  introbody(b)
  pagebreak(weak: true, to: "odd"); counter(page).update(1)
}
#let front(vn, vname, testament: "NEW TESTAMENT", years: "1746–48", toc: 1) = {   // toc: a contents page a line or two too long set closer, to stand on one page
  title-page([Exposition], [OF THE #testament], vname, numbering("I", vn + if ONECOUNT and testament.starts-with("NEW") { 11 } else { 0 }), [John Gill], over: [AN])
  page(publisher-page(note: [Set from the first edition, London, #years.]))
  contents(number: counted-number, pattern: h => if h.body.text.starts-with("The Preface") { "i" } else { "1" }, above: 2.3em * toc, below: 1.15em * toc, row: 0.95em * toc)
  pagebreak(weak: true, to: "odd"); counter(page).update(1)
}
#let label(b) = block(above: 0.4em, below: 0.75em, sticky: true, b)
