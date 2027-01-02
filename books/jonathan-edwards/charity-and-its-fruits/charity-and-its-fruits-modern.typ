#import "@local/fgbooks:0.16.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as charity-and-its-fruits.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#show: book.with(
  title: [Charity and Its~Fruits],
  subtitle: [Christian Love as Manifested in the Heart and Life \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [
    Set from the first printing (New York: Robert Carter & Brothers, 1852), in modern English.
  ]),
  preface: [
    #align(center + horizon)[
      #block(width: 85%)[
        #text(size: 9pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]
      ]
    ]
  ],
  // 6x9 at 10.5pt, as Religious Affections
  page-width: 6in,
  page-height: 9in,
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks
// the titles are the 1852 printing's own, some of them long
#show heading.where(level: 2): it => { show text: set text(hyphenate: false); it }

// "1 Cor", "2 Tim" and the like are not parted at the end of a line
#show regex("\b[123] (Sam|Kgs|Chr|Cor|Thess|Tim|Pet|John|Peter|Corinthians|Thessalonians|Timothy)\b"): it => it.text.replace(" ", "\u{a0}")

#metadata[Introduction to the 1852 Edition] <short>
#include "chapters/modern/introduction.typ"
#metadata[I. Love, the Sum of All Virtue] <short>
// page fit: word spacing a little open, so that the lecture does not end on a few lines
#[
  #set text(spacing: 105%)
  #include "chapters/modern/lecture-01.typ"
]
#metadata[II. More Excellent than Extraordinary Gifts] <short>
#include "chapters/modern/lecture-02.typ"
#metadata[III. All in Vain Without Love] <short>
#include "chapters/modern/lecture-03.typ"
#metadata[IV. Love Meekly Bears Wrongs] <short>
#include "chapters/modern/lecture-04.typ"
#metadata[V. Love Disposes Us to Do Good] <short>
#include "chapters/modern/lecture-05.typ"
#metadata[VI. Love Inconsistent with an Envious Spirit] <short>
#include "chapters/modern/lecture-06.typ"
#metadata[VII. The Spirit of Love Is a Humble Spirit] <short>
#include "chapters/modern/lecture-07.typ"
#metadata[VIII. The Opposite of a Selfish Spirit] <short>
#include "chapters/modern/lecture-08.typ"
#metadata[IX. The Opposite of an Angry Spirit] <short>
// page fit: word spacing a little open, so that the lecture does not end on a few lines
#[
  #set text(spacing: 103%)
  #include "chapters/modern/lecture-09.typ"
]
#metadata[X. The Opposite of a Censorious Spirit] <short>
#include "chapters/modern/lecture-10.typ"
#metadata[XI. True Grace Tends to Holy Practice] <short>
#include "chapters/modern/lecture-11.typ"
#metadata[XII. Willing to Undergo All Sufferings] <short>
#include "chapters/modern/lecture-12.typ"
#metadata[XIII. All the Graces of Christianity Connected] <short>
#include "chapters/modern/lecture-13.typ"
#metadata[XIV. Love Not to Be Overthrown] <short>
#include "chapters/modern/lecture-14.typ"
#metadata[XV. The Spirit Forever Imparted] <short>
#include "chapters/modern/lecture-15.typ"
#metadata[XVI. Heaven, a World of Love] <short>
// page fit: word spacing a little open, so that the lecture does not end on a few lines
#[
  #set text(spacing: 108%)
  #include "chapters/modern/lecture-16.typ"
]
