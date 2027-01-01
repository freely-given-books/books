// Jerome's Commentary on the Minor Prophets in print: 6x9, one column, 10 pt, English only (the editor, 2026-12-28);
// Libertinus Serif as in our Gill. The page is the
// template's (fgbooks-commentary); the text is text/<book>.typ (make.py).
#import "@local/fgbooks:0.15.0": publisher-page
#import "@local/fgbooks-commentary:0.1.0": *
#let S = 10pt
#let pl = super(typographic: false, baseline: -0.3em, size: 0.65em)[+]
#let jerome(name: "", body) = commentary(name: name, author: "Jerome", costs: (orphan: 0%), body)

// a Book of the commentary, where it has more than one
#let part(b) = middle(above: 2.4em, below: 1.1em, text(size: S + 4pt, tracking: 0.14em, upper(b)))
#let prologue(b) = { if lower(b.at("text", default: "")) == "prologue" { place(hide(heading(level: 2, bookmarked: false, supplement: [Prologue], [Prologue]))) }
  middle(above: 1.2em, below: 0.9em, text(size: S + 1pt, tracking: 0.12em, upper(b))) }
#let chapter(n) = middle(text(size: S + 2pt, tracking: 0.12em, heading(level: 2, supplement: [#n])[#text(size: S + 2pt)[CHAPTER #n]]))
#let passage(b) = middle(above: 1.5em, below: 0.7em, text(size: S + 0.5pt, weight: "semibold", b))
// the verse as the Hebrew has it (Jerome's own Latin), then as the LXX has it
#let lemma(kind, b) = block(above: 0.75em, below: 0.75em, inset: (x: 1.6em), {
  set par(first-line-indent: 0pt); set text(costs: (orphan: 100%))   // two lines of it at least under its heading
  if kind == "hebrew" { text(weight: "semibold", b) } else { text(style: "italic", { show emph: set text(style: "normal"); b }) } })

#let book(name, b) = {
  pagebreak(weak: true, to: "odd")
  sheet(1, "Jerome on " + name, on: passage-on-page, { opening(name); ruled([COMMENTARY ON], upper(name)); b })
}

#let front(num, vname) = {
  title-page([Commentary], [ON THE MINOR PROPHETS], vname, num, [Jerome], under: [A New Translation from the Latin])
  set par(first-line-indent: 0pt, justify: false)
  page(publisher-page(note: [Newly translated from the Latin of Migne’s _Patrologia Latina_, volume 25 (Paris, 1865).]))
  page(align(center + horizon, text(size: 9.5pt)[
    Jerome often gives a verse twice. \ *In bold: his own version, from the Hebrew.* \ _In italics: the old Latin version, from the Greek of the LXX._ \ \
    A small raised plus, “you#pl,” \ marks “you” said to more than one person. \ The notes are ours.]))
  pagebreak(weak: true, to: "odd")
  contents(top: 0.3in, above: 1.9em, below: 1.05em, row: 0.8em, columns: (1.5fr, 1fr, 1fr, 1fr), column-gutter: 0.25in)
  pagebreak(weak: true, to: "odd")
}

#let scripture-index = scripture-index.with(note: [The places Jerome quotes or has in mind, as the notes give them, \ in the verse numbers of English Bibles.])
