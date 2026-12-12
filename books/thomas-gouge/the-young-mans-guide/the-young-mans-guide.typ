#import "@local/fgbooks:0.15.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

#show: book.with(
  title: [The Young Man’s Guide],
  subtitle: [Through the Wilderness of This World to the Heavenly Canaan],
  author: "Thomas Gouge",
  // the Common Weal Press publisher's page, from the template
  publishing-info: publisher-page(note: [
    Set from the London printing of 1676 (EEBO-TCP A41668), with the spelling modernized.
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _Remember now thy Creator in the days of thy youth, while the evil days come not, nor the years draw nigh, when thou shalt say, I have no pleasure in them._

        — Ecclesiastes 12:1
      ]
    ]
  ],
  page-margin: (top: 0.9in, bottom: 0.6in, outside: 0.6in, inside: 1in),   // Lulu: 151-400 pages
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks
// run-in lists the print numbers itself ("1. In the abusing of your Liberty; or, 2. ...", set out as
// "- 1\\." items): its numbers only, no bullet, set in past a paragraph's first-line indent (as Domestical Duties)
#set list(marker: [], indent: 2em)

#include "chapters/typ/epistle.typ"
#include "chapters/typ/chapter-01.typ"
#include "chapters/typ/chapter-02.typ"
// page fit: chapter 3 (under three pages) ends on two lines at any tracking within ±0.015em; its word
// spacing closed a little as well (page-fit skill)
#[
  #set text(tracking: 0.015em, spacing: 115%)
  #include "chapters/typ/chapter-03.typ"
]
#include "chapters/typ/chapter-04.typ"
#include "chapters/typ/chapter-05.typ"
#include "chapters/typ/chapter-06.typ"
#include "chapters/typ/chapter-07.typ"
#include "chapters/typ/chapter-08.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: 0.01em)
  #include "chapters/typ/chapter-09.typ"
]
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/typ/chapter-10.typ"
]
#include "chapters/typ/chapter-11.typ"
#include "chapters/typ/chapter-12.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/typ/chapter-13.typ"
]
#include "chapters/typ/chapter-14.typ"
#include "chapters/typ/chapter-15.typ"
#include "chapters/typ/chapter-16.typ"
#include "chapters/typ/chapter-17.typ"
#include "chapters/typ/chapter-18.typ"
#include "chapters/typ/chapter-19.typ"
#include "chapters/typ/chapter-20.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: 0.01em)
  #include "chapters/typ/chapter-21.typ"
]
#include "chapters/typ/chapter-22.typ"
#include "chapters/typ/chapter-23.typ"
#include "chapters/typ/chapter-24.typ"
#include "chapters/typ/chapter-25.typ"
#include "chapters/typ/chapter-26.typ"
#include "chapters/typ/chapter-27.typ"
#include "chapters/typ/chapter-28.typ"
#include "chapters/typ/chapter-29.typ"
#include "chapters/typ/chapter-30.typ"
