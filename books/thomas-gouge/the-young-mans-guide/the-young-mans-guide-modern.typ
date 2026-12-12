// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as the-young-mans-guide.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.15.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

#show: book.with(
  title: [The Young Man’s Guide],
  subtitle: [Through the Wilderness of This World to the Heavenly Canaan \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Thomas Gouge",
  // the Common Weal Press publisher's page, from the template
  publishing-info: publisher-page(note: [
    Set from the London printing of 1676 (EEBO-TCP A41668), in modern English.
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _Remember now your Creator in the days of your youth, before the evil days come and the years approach of which you will say, “I find no pleasure in them.”_

        — Ecclesiastes 12:1
      ]
      #v(2em)
      #text(size: 9pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]
    ]
  ],
  page-margin: (top: 0.9in, bottom: 0.6in, outside: 0.6in, inside: 1in),   // Lulu: 151-400 pages
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks
// run-in lists the print numbers itself ("1. In the abusing of your Liberty; or, 2. ...", set out as
// "- 1\\." items): its numbers only, no bullet, set in past a paragraph's first-line indent (as Domestical Duties)
#set list(marker: [], indent: 2em)

#include "chapters/modern/epistle.typ"
#include "chapters/modern/chapter-01.typ"
#include "chapters/modern/chapter-02.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: 0.015em)
  #include "chapters/modern/chapter-03.typ"
]
#include "chapters/modern/chapter-04.typ"
#include "chapters/modern/chapter-05.typ"
#include "chapters/modern/chapter-06.typ"
#include "chapters/modern/chapter-07.typ"
#include "chapters/modern/chapter-08.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/chapter-09.typ"
]
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/chapter-10.typ"
]
#include "chapters/modern/chapter-11.typ"
#include "chapters/modern/chapter-12.typ"
#include "chapters/modern/chapter-13.typ"
#include "chapters/modern/chapter-14.typ"
#include "chapters/modern/chapter-15.typ"
#include "chapters/modern/chapter-16.typ"
#include "chapters/modern/chapter-17.typ"
#include "chapters/modern/chapter-18.typ"
#include "chapters/modern/chapter-19.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/chapter-20.typ"
]
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/chapter-21.typ"
]
#include "chapters/modern/chapter-22.typ"
#include "chapters/modern/chapter-23.typ"
#include "chapters/modern/chapter-24.typ"
#include "chapters/modern/chapter-25.typ"
#include "chapters/modern/chapter-26.typ"
#include "chapters/modern/chapter-27.typ"
#include "chapters/modern/chapter-28.typ"
#include "chapters/modern/chapter-29.typ"
#include "chapters/modern/chapter-30.typ"
