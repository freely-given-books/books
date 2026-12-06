// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as the-bruised-reed.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.15.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

#show: book.with(
  title: [The Bruised Reed and Smoking Flax],
  subtitle: [
    Some Sermons Drawn from Matthew 12:20, at the Request and for the Good of Weaker Christians

    #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]
  ],
  author: "Richard Sibbes",
  // the Common Weal Press publisher's page, from the template
  publishing-info: publisher-page(),
  // the title page's text (Zech 4:10)
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _Who has despised the day of small things?_

        — Zechariah 4:10
      ]
      #v(2em)
      #text(size: 8pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]
    ]
  ],
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)

// Footnotes (the print's margin notes) kept whole on their page.
#show footnote.entry: it => block(breakable: false, it)

// the outline: every level full width, each numbered point marked by its level (EDITION-RULES 4)
#show: outline-marks

// A point the Modern sets on its own line inside a paragraph (after #linebreak(), so the
// paragraph still pairs with the Classic's) is indented like a paragraph of its own.
#show linebreak: it => it + h(12pt)

#metadata[The Dedicatory Letter] <short>
#include "chapters/modern/epistle-dedicatory.typ"
#metadata[To the Christian Reader] <short>
#include "chapters/modern/to-the-reader.typ"


#heading(level: 1)[Part I: Christ Will Not Break the Bruised Reed]

#metadata[Those Christ Deals With Are Bruised] <short>
#include "chapters/modern/ch01-those-christ-hath-to-deal-withal-are-bruised.typ"
#metadata[Christ Will Not Break the Bruised Reed] <short>
#include "chapters/modern/ch02-christ-will-not-break-the-bruised-reed.typ"

#heading(level: 1)[Part II: Nor Quench the Smoking Flax]

#metadata[Grace Is Small at First] <short>
#include "chapters/modern/ch03-grace-is-little-at-the-first.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.02em)
  #metadata[Grace Is Mixed with Corruption] <short>
  #include "chapters/modern/ch04-grace-is-mingled-with-corruption.typ"
]
#metadata[Christ Will Not Quench Small Beginnings] <short>
// page fit: a footnote broke over a page; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.005em)
  #include "chapters/modern/ch05-christ-will-not-quench-small-beginnings.typ"
]
#metadata[Examine Whether We Are Such] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/ch06-examine-whether-we-be-such.typ"
]
#metadata[Some Misgivings of the Heart Answered] <short>
#include "chapters/modern/ch07-some-scruples-of-heart-answered.typ"
#metadata[Encouragement to Do Our Duties] <short>
#include "chapters/modern/ch08-encouraged-to-set-upon-duties.typ"
#metadata[A Question About Reluctance to Do Our Duty] <short>
#include "chapters/modern/ch09-a-case-about-indisposition-to-duty.typ"
#metadata[Satan’s Representations of Christ] <short>
#include "chapters/modern/ch10-not-believe-satans-representations.typ"
#metadata[Reproof of Such as Sin Against His Mercy] <short>
#include "chapters/modern/ch11-reproof-of-such-as-sin-against-this-mercy.typ"

#heading(level: 1)[Part III: Until He Brings Forth Judgment to Victory]

#metadata[Six Conclusions Drawn from the Passage] <short>
#include "chapters/modern/ch12-the-matter-drawn-out-into-six-conclusions.typ"
#metadata[Christ So Mild Yet He Will Rule] <short>
#include "chapters/modern/ch13-christ-is-so-mild-that-yet-he-will-rule.typ"
#metadata[Government Joined with Judgment and Wisdom] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/ch14-government-joined-with-judgment-and-wisdom.typ"
]
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.005em)
  #metadata[Christ’s Government Is Victorious] <short>
  #include "chapters/modern/ch15-christs-government-is-victorious.typ"
]
#metadata[It Shall Openly Appear] <short>
#include "chapters/modern/ch16-it-shall-openly-appear.typ"
#metadata[Set Up by Christ Alone] <short>
#include "chapters/modern/ch17-set-up-by-christ-alone.typ"
#metadata[Not Without Fighting] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/modern/ch18-not-without-fighting.typ"
]
#metadata[Conclusion and General Application] <short>
#include "chapters/modern/ch19-conclusion-and-general-application.typ"
