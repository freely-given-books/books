// The English translation of a translated book (EDITION-RULES.md section 8; MODERN-ENGLISH-RULES.md):
// our translation of Hus's Czech (on-simony.typ), chapter for chapter and section for section.
#import "@local/fgbooks:0.14.0": *

#show: book.with(
  title: [On Simony],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[TRANSLATED FROM THE CZECH]],
  author: "Jan Hus",
  publishing-info: publisher-page(note: [
    Translated for this edition from the Old Czech of Václav Novotný’s edition, _Mistr Jan Hus, O svatokupectví_ (Prague, 1907). The letters in each chapter are his sections; notes ending “(Novotný)” give his, the others are ours. Our Czech text began from the transcription of the Simony Reading Room (simony.sellingjesus.org), whose English translation was also consulted.
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _Freely you#super[+] have received; freely give._

        — Matthew 10:8
      ]
      #v(2em)
      #text(size: 9pt)[Scripture is quoted from the Berean Standard Bible, kept closer to Hus’s own wording where his argument rests on it, with the BSB in a note. “You#super[+]” marks every plural “you”; a plain “you” is singular or general.]
    ]
  ],
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)

#show heading.where(level: 3): it => block(above: 1.1em, below: 0.5em, sticky: true,
  text(size: 8.5pt, weight: "regular", it.body))

#include "chapters/modern/chapter-1.typ"
#include "chapters/modern/chapter-2.typ"
// page fit: a footnote broke over a page or a chapter ended short; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.005em)
  #include "chapters/modern/chapter-3.typ"
]
// page fit: a footnote broke over a page or a chapter ended short; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 105%, tracking: 0em)
  #include "chapters/modern/chapter-4.typ"
]
#include "chapters/modern/chapter-5.typ"
// page fit: a footnote broke over a page or a chapter ended short; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 105%, tracking: 0em)
  #include "chapters/modern/chapter-6.typ"
]
// page fit: a footnote broke over a page or a chapter ended short; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 105%, tracking: 0em)
  #include "chapters/modern/chapter-7.typ"
]
// page fit: a footnote broke over a page or a chapter ended short; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 105%, tracking: 0em)
  #include "chapters/modern/chapter-8.typ"
]
// page fit: a footnote broke over a page or a chapter ended short; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 100%, tracking: 0.005em)
  #include "chapters/modern/chapter-9.typ"
]
// page fit: a footnote broke over a page or a chapter ended short; its spacing set so it falls well (page-fit skill)
#[
  #set text(spacing: 105%, tracking: 0em)
  #include "chapters/modern/chapter-10.typ"
]
