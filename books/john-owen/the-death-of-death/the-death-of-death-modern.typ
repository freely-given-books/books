// The Modern English edition, Books I-IV (MODERN-ENGLISH-RULES.md): the same book as the-death-of-death.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.14.0": *

#show: book.with(
  title: [The Death of Death in the Death of Christ],
  subtitle: [
    Books I-IV: The End of the Death of Christ, Its Proper Effect, the Arguments Against Universal Redemption, and the Objections Answered

    #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]
  ],
  author: "John Owen",
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _This is Books I to IV of the Modern English edition; the front matter (dedication, To the Reader, attestations) and the appendices are to come._
      ]
      #v(2em)
      #text(size: 8pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]
    ]
  ],
  // the Common Weal Press publisher's page, from the template
  publishing-info: publisher-page(),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)

#set text(font: "Libertinus Serif", size: 10.5pt)

// Owen's title for each chapter, the line under "Chapter I" (the TEI's
// <argument>, the book's only inset paragraph): set as the chapter's title,
// centred and larger, not as a paragraph. The running head and the contents
// take the short name in the <short> metadata before each chapter.
#show block: it => if it.inset == (left: 1em, right: 1em) {
  set par(justify: false, first-line-indent: 0pt)
  align(center, block(width: 88%, above: 0pt, below: 2.2em,
    text(13pt, style: "italic", hyphenate: false, it.body)))
} else { it }

// Footnotes (the print's margin notes) kept whole on their page.
#show footnote.entry: it => block(breakable: false, it)

= Book I

#metadata[The End of the Death of Christ] <short>
// a short chapter ending pulled back (print_check's page warning): letter spacing a little tighter
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/book-1/chapter-01.typ"
]

#metadata[The Nature of an End] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/book-1/chapter-02.typ"
]

#metadata[The Work of the Father] <short>
#include "chapters/modern/book-1/chapter-03.typ"

#metadata[The Work of the Son] <short>
#include "chapters/modern/book-1/chapter-04.typ"

#metadata[The Work of the Holy Spirit] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/book-1/chapter-05.typ"
]

#metadata[The Means of This Work] <short>
#include "chapters/modern/book-1/chapter-06.typ"

#metadata[Oblation and Intercession One] <short>
#include "chapters/modern/book-1/chapter-07.typ"

#metadata[Objections Answered] <short>
#include "chapters/modern/book-1/chapter-08.typ"

= Book II

#metadata[Previous Considerations] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/book-2/chapter-01.typ"
]

#metadata[False Ends Removed] <short>
#include "chapters/modern/book-2/chapter-02.typ"

#metadata[The Immediate End of Christ’s Death] <short>
// page fit: a footnote broke over a page; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.005em)
  #include "chapters/modern/book-2/chapter-03.typ"
]

#metadata[Impetration and Application Distinguished] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: 0.01em)
  #include "chapters/modern/book-2/chapter-04.typ"
]

#metadata[Application and Impetration] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: 0.01em)
  #include "chapters/modern/book-2/chapter-05.typ"
]


= Book III

#metadata[Arguments from the New Covenant] <short>
#include "chapters/modern/book-3/chapter-01.typ"

#metadata[Three Other Arguments] <short>
#include "chapters/modern/book-3/chapter-02.typ"

#metadata[From the Role Christ Took On] <short>
#include "chapters/modern/book-3/chapter-03.typ"

#metadata[Sanctification and Faith] <short>
#include "chapters/modern/book-3/chapter-04.typ"

#metadata[Redemption] <short>
#include "chapters/modern/book-3/chapter-05.typ"

#metadata[Reconciliation] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/book-3/chapter-06.typ"
]

#metadata[The Satisfaction of Christ] <short>
#include "chapters/modern/book-3/chapter-07.typ"

#metadata[A Digression on Satisfaction] <short>
#include "chapters/modern/book-3/chapter-08.typ"

#metadata[Arguments for Christ’s Satisfaction] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/book-3/chapter-09.typ"
]

#metadata[The Merit of Christ] <short>
#include "chapters/modern/book-3/chapter-10.typ"

#metadata[The Last General Argument] <short>
#include "chapters/modern/book-3/chapter-11.typ"

= Book IV

#metadata[Things to Be Considered First] <short>
#include "chapters/modern/book-4/chapter-01.typ"

#metadata[Particular Arguments Entered Upon] <short>
#include "chapters/modern/book-4/chapter-02.typ"

#metadata[The Remaining Texts Unfolded] <short>
#include "chapters/modern/book-4/chapter-03.typ"

#metadata[The Second General Argument Answered] <short>
// page fit: a footnote broke over a page; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.02em)
  #include "chapters/modern/book-4/chapter-04.typ"
]

#metadata[The Last Argument from Scripture] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/book-4/chapter-05.typ"
]

#metadata[“The Universality of God’s Free Grace”] <short>
#include "chapters/modern/book-4/chapter-06.typ"

#metadata[Remaining Objections Removed] <short>
#include "chapters/modern/book-4/chapter-07.typ"
