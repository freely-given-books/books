#import "@local/fgbooks:0.15.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

#show: book.with(
  title: [Lex, Rex],
  subtitle: [The Law and the Prince],
  author: "Samuel Rutherford",
  // the Common Weal Press publisher's page, from the template (EDITION-RULES 6: the printing,
  // the transcription, the spelling modernized; nothing more)
  publishing-info: publisher-page(note: [
    Set from the London printing of 1644 (EEBO-TCP A57975), with the spelling modernized.
  ]),
  // 6x9 for now (the format card, one 6x9 volume or two, is open): change the trim here
  page-width: 6in,
  page-height: 9in,
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1.125in),   // Lulu: 401-600 pages
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks

// a note kept whole on its page (as Gouge and Religious Affections)
#show footnote.entry: it => block(breakable: false, it)

// contents and running-head labels, one per chapter in order (the template pairs them with the
// chapters by index)
#metadata[The Preface] <short>
#include "chapters/typ/preface.typ"
#metadata[Question I] <short>
#include "chapters/typ/question-01.typ"
#metadata[Question II] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(tracking: 0.02em)
  #include "chapters/typ/question-02.typ"
]
#metadata[Question III] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.01em)
  #include "chapters/typ/question-03.typ"
]
#metadata[Question IV] <short>
#include "chapters/typ/question-04.typ"
#metadata[Question V] <short>
#include "chapters/typ/question-05.typ"
#metadata[Question VI] <short>
#include "chapters/typ/question-06.typ"
#metadata[Question VII] <short>
#include "chapters/typ/question-07.typ"
#metadata[Question VIII] <short>
#include "chapters/typ/question-08.typ"
#metadata[Question IX] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-09.typ"
]
#metadata[Question X] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.01em)
  #include "chapters/typ/question-10.typ"
]
#metadata[Question XI] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 110%)
  #set text(tracking: 0.01em)
  #include "chapters/typ/question-11.typ"
]
#metadata[Question XII] <short>
#include "chapters/typ/question-12.typ"
#metadata[Question XIII] <short>
#include "chapters/typ/question-13.typ"
#metadata[Question XIV] <short>
#include "chapters/typ/question-14.typ"
#metadata[Question XV] <short>
#include "chapters/typ/question-15.typ"
#metadata[Question XVI] <short>
#include "chapters/typ/question-16.typ"
#metadata[Question XVII] <short>
#include "chapters/typ/question-17.typ"
#metadata[Question XVIII] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 100%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-18.typ"
]
#metadata[Question XIX] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-19.typ"
]
#metadata[Question XX] <short>
#include "chapters/typ/question-20.typ"
#metadata[Question XXI] <short>
#include "chapters/typ/question-21.typ"
#metadata[Question XXII] <short>
#include "chapters/typ/question-22.typ"
#metadata[Question XXIII] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.01em)
  #include "chapters/typ/question-23.typ"
]
#metadata[Question XXIV] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-24.typ"
]
#metadata[Question XXV] <short>
#include "chapters/typ/question-25.typ"
#metadata[Question XXVI] <short>
#include "chapters/typ/question-26.typ"
#metadata[Question XXVII] <short>
#include "chapters/typ/question-27.typ"
#metadata[Question XXVIII] <short>
#include "chapters/typ/question-28.typ"
#metadata[Question XXIX] <short>
#include "chapters/typ/question-29.typ"
#metadata[Question XXX] <short>
#include "chapters/typ/question-30.typ"
#metadata[Question XXXI] <short>
#include "chapters/typ/question-31.typ"
#metadata[Question XXXII] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 100%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-32.typ"
]
#metadata[Question XXXIII] <short>
#include "chapters/typ/question-33.typ"
#metadata[Question XXXIV] <short>
#include "chapters/typ/question-34.typ"
#metadata[Question XXXV] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-35.typ"
]
#metadata[Question XXXVI] <short>
#include "chapters/typ/question-36.typ"
#metadata[Question XXXVII] <short>
#include "chapters/typ/question-37.typ"
#metadata[Question XXXVIII] <short>
#include "chapters/typ/question-38.typ"
#metadata[Question XXXIX] <short>
#include "chapters/typ/question-39.typ"
#metadata[Question XL] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 100%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-40.typ"
]
#metadata[Question XLI] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-41.typ"
]
#metadata[Question XLII] <short>
#include "chapters/typ/question-42.typ"
#metadata[Question XLIII] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.01em)
  #include "chapters/typ/question-43.typ"
]
#metadata[Question XLIV] <short>
#include "chapters/typ/question-44.typ"
