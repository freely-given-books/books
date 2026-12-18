// The Classic of a translated book (EDITION-RULES.md section 8): Hus's Czech, from Václav Novotný's
// edition (1907). Not printed for sale: the site and a PDF download only. Each chapter's headings are
// Novotný's section letters.
#import "@local/fgbooks:0.14.0": *

#show: book.with(
  title: [O svatokupectví],
  subtitle: [On Simony \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[CZECH ORIGINAL]],
  author: "Jan Hus",
  publishing-info: publisher-page(note: [
    The Czech text is that of Václav Novotný’s edition, _Mistr Jan Hus, O svatokupectví_ (Prague, 1907), pp. 3–156, transcribed from the printed page; the letters in each chapter are his sections, and the words in square brackets his. His notes are given in the English translation, published as a companion volume.
  ]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),
)

#set text(lang: "cs")
#show heading.where(level: 3): it => block(above: 1.1em, below: 0.5em, sticky: true,
  text(size: 8.5pt, weight: "regular", it.body))

// page fit: the chapter would end on 2 lines alone; loosening (word spacing to 115%) could not fill the page, so its letter spacing is set a hair tighter (page-fit skill)
#[
  #set text(tracking: -0.005em)
  #include "chapters/typ/chapter-1.typ"
]
#include "chapters/typ/chapter-2.typ"
#include "chapters/typ/chapter-3.typ"
#include "chapters/typ/chapter-4.typ"
#include "chapters/typ/chapter-5.typ"
#include "chapters/typ/chapter-6.typ"
#include "chapters/typ/chapter-7.typ"
#include "chapters/typ/chapter-8.typ"
#include "chapters/typ/chapter-9.typ"
#include "chapters/typ/chapter-10.typ"
