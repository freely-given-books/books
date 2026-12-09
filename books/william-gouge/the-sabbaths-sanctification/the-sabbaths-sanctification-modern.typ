// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as the-sabbaths-sanctification.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.15.0": *

#show: book.with(
  title: [The Sabbath’s Sanctification],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "William Gouge",
  // the Common Weal Press publisher's page, from the template (EDITION-RULES 6: the printing,
  // the transcription, the spelling modernized; nothing more)
  // sized to the small trim's text area (6.875in less 1.5in of margins)
  publishing-info: publisher-page(height: 5.35in, note: [
    Set from the London printing of 1641 (EEBO-TCP A41671), with the spelling modernized.
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _Remember the Sabbath day, to keep it holy._

        — Exodus 20:8

      #v(2em)
      #text(size: 8pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own \ Bible where his argument rests on its wording; capitals for God in quotations \ (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]
      ]
    ]
  ],
  // the small trim of Sinners and God Glorified: a household catechism as a pocket book
  page-height: 6.875in,
  page-width: 4.25in,
  page-margin: (top: 0.9in, bottom: 0.6in, outside: 0.6in, inside: 0.625in),   // Lulu: 61-150 pages
)

// lists set as the print sets them: indented lines with their printed numbers, no bullet (the
// brace branches, the rules for mercy, the scheme of aberrations), as Domestical Duties
#set list(marker: [], indent: 2em)
// page fit: a short list is never split over a page, and an answer that is only its label ("A."
// before Q. 6's two heads) is kept on the page of the list it opens
#show list: set block(breakable: false)
#let plain-text(c) = if c.func() == h { " " } else if c.has("text") { c.text } else if c.has("children") {
  c.children.map(plain-text).join(default: "")
} else if c.has("body") { plain-text(c.body) } else { "" }
#show par: it => if plain-text(it.body) == "A." {
  // the paragraph indent restored by hand, as a block's first paragraph has none
  block(sticky: true, above: 0.78em, below: 0.78em, { h(12pt); it.body })
} else { it }

// contents and running-head labels, one per chapter in order (the template pairs them with the
// chapters by index): part 1 without its "The", as the other four parts are titled, so its
// contents entry keeps its page number on its line
#metadata[To the Reader] <short>
#include "chapters/modern/to-the-reader.typ"
#metadata[Grounds of the Morality of the Sabbath] <short>
#include "chapters/modern/part-1-grounds.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #metadata[Directions for Sanctifying the Sabbath] <short>
  #include "chapters/modern/part-2-directions.typ"
]
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #metadata[Proofs That the Lord’s Day Is the Christian’s Sabbath] <short>
  #include "chapters/modern/part-3-proofs.typ"
]
#metadata[Aberrations about the Sabbath] <short>
// a short chapter ending pulled back (print_check's page warning): letter spacing a little tighter
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/part-4-aberrations.typ"
]
#metadata[Motives to Sanctify the Sabbath] <short>
#include "chapters/modern/part-5-motives.typ"
