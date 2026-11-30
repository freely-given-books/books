// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as the-gospel-ministers-maintenance-vindicated.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.14.0": *

#show: book.with(
  title: [The Gospel Minister’s Maintenance Vindicated],
  subtitle: [Wherein a Regular Ministry in the Churches Is First Asserted, and the Objections Against a Gospel Maintenance for Ministers Answered \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Benjamin Keach",
  // the Common Weal Press publisher's page, from the template
  publishing-info: publisher-page(),
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _In the same way, the Lord has ordained that those who preach the gospel should live from the gospel._

        — 1 Corinthians 9:14
      ]
      #v(2em)
      #text(size: 9pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]
    ]
  ],
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),   // Lulu: 61-150 pages
)

#metadata[Recommendation] <short>
// The recommendation on one page (the editor, 2026-11-29): a size smaller, and its eleven
// signatories in two columns, five and six, as the 1689 print sets them. The names are read
// from the chapter file itself (each a right-aligned line there, as the TEI gives them), set
// as one block in place of the first and the rest left out; the ebook keeps them one a line.
#[
  #let src = "chapters/modern/recommendation.typ"
  #let names = read(src).matches(regex("#align\\(right\\)\\[(.*?)\\]")).map(m => eval(m.captures.at(0), mode: "markup"))
  #let signed = state("recommendation-signed", false)
  // 10pt (the body is 11pt): full size, -0.015em tracking and 10.5pt all left 2-3 lines over
  #set text(size: 10pt)
  // (align.where(alignment: right) never matches in Typst 0.15: test the alignment inside)
  #show align: it => if it.alignment != right { it } else { context {
    if not signed.get() {
      signed.update(true)
      align(center, grid(columns: 2, column-gutter: 2.4em, align: left,
        names.slice(0, 5).join(linebreak()), names.slice(5).join(linebreak())))
    }
  } }
  #include "chapters/modern/recommendation.typ"
]

#metadata[A Regular Ministry in the Church Asserted] <short>
#include "chapters/modern/chapter-01.typ"

#metadata[The Minister’s Maintenance Vindicated] <short>
#include "chapters/modern/chapter-02.typ"

#metadata[Motives to Press the Duty] <short>
#include "chapters/modern/chapter-03.typ"

#metadata[The Work of a Gospel Minister] <short>
#include "chapters/modern/chapter-04.typ"
