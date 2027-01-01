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

#metadata[The Epistle Dedicatory] <short>
#include "chapters/typ/epistle.typ"
#metadata[Chapter I: The Words Explained] <short>
#include "chapters/typ/chapter-01.typ"
#metadata[Chapter II: The Proposition and Its Reasons] <short>
#include "chapters/typ/chapter-02.typ"
// page fit: chapter 3 (under three pages) ends on two lines at any tracking within ±0.015em; its word
// spacing closed a little as well (page-fit skill)
#[
  #set text(tracking: 0.015em, spacing: 115%)
  #metadata[Chapter III: A Reproof] <short>
  #include "chapters/typ/chapter-03.typ"
]
#metadata[Chapter IV: An Exhortation] <short>
#include "chapters/typ/chapter-04.typ"
#metadata[Chapter V: Objections Answered] <short>
#include "chapters/typ/chapter-05.typ"
#metadata[Chapter VI: Directions for Young Men] <short>
#include "chapters/typ/chapter-06.typ"
#metadata[Chapter VII: Two Arguments to Conversion] <short>
#include "chapters/typ/chapter-07.typ"
#metadata[Chapter VIII: A Stock of Grace] <short>
#include "chapters/typ/chapter-08.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: 0.01em)
  #metadata[Chapter IX: A Godly Life] <short>
  #include "chapters/typ/chapter-09.typ"
]
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #metadata[Chapter X: Following Thy Calling] <short>
  #include "chapters/typ/chapter-10.typ"
]
#metadata[Chapter XI: Frauds in Trading] <short>
#include "chapters/typ/chapter-11.typ"
#metadata[Chapter XII: Rash Anger] <short>
#include "chapters/typ/chapter-12.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #metadata[Chapter XIII: Drunkenness] <short>
  #include "chapters/typ/chapter-13.typ"
]
#metadata[Chapter XIV: Wantonness and Uncleanness] <short>
#include "chapters/typ/chapter-14.typ"
#metadata[Chapter XV: Swearing] <short>
#include "chapters/typ/chapter-15.typ"
#metadata[Chapter XVI: Lying] <short>
#include "chapters/typ/chapter-16.typ"
#metadata[Chapter XVII: Back-biting] <short>
#include "chapters/typ/chapter-17.typ"
#metadata[Chapter XVIII: Ordering Our Thoughts] <short>
#include "chapters/typ/chapter-18.typ"
#metadata[Chapter XIX: Governing Our Words] <short>
#include "chapters/typ/chapter-19.typ"
#metadata[Chapter XX: Ordering Our Actions] <short>
#include "chapters/typ/chapter-20.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: 0.01em)
  #metadata[Chapter XXI: Ordering Our Lives] <short>
  #include "chapters/typ/chapter-21.typ"
]
#metadata[Chapter XXII: Meat and Drink] <short>
#include "chapters/typ/chapter-22.typ"
#metadata[Chapter XXIII: Sports and Recreations] <short>
#include "chapters/typ/chapter-23.typ"
#metadata[Chapter XXIV: Seeking after Riches] <short>
#include "chapters/typ/chapter-24.typ"
#metadata[Chapter XXV: Bad Company and Good] <short>
#include "chapters/typ/chapter-25.typ"
#metadata[Chapter XXVI: A Peaceable Disposition] <short>
#include "chapters/typ/chapter-26.typ"
#metadata[Chapter XXVII: Carriage towards Others] <short>
#include "chapters/typ/chapter-27.typ"
#metadata[Chapter XXVIII: Mercy to the Miserable] <short>
#include "chapters/typ/chapter-28.typ"
#metadata[Chapter XXIX: Restoring Ill-gotten Goods] <short>
#include "chapters/typ/chapter-29.typ"
#metadata[Chapter XXX: Relative Duties] <short>
#include "chapters/typ/chapter-30.typ"
