#import "@local/fgbooks:0.15.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

#show: book.with(
  title: [The Bruised Reed and Smoking Flax],
  subtitle: [Some Sermons Contracted out of Matthew 12:20, at the Desire and for the Good of Weaker Christians],
  author: "Richard Sibbes",
  // the Common Weal Press publisher's page, from the template
  publishing-info: publisher-page(),
  // the title page's text (Zech 4:10)
  preface: [
    #align(center + horizon)[
      #text(size: 12pt)[
        _Who hath despised the day of small things?_

        — Zechariah 4:10
      ]
    ]
  ],
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)

// Footnotes (the print's margin notes) kept whole on their page.
#show footnote.entry: it => block(breakable: false, it)

// the outline: every level full width, each numbered point marked by its level (EDITION-RULES 4)
#show: outline-marks

#metadata[The Epistle Dedicatory] <short>
#include "chapters/typ/epistle-dedicatory.typ"
#metadata[To the Christian Reader] <short>
#include "chapters/typ/to-the-reader.typ"


#heading(level: 1)[Part I: Christ Will Not Break the Bruised Reed]

#metadata[Those Christ Deals With Are Bruised] <short>
// page fit: a footnote broke over a page; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: 0.01em)
  #include "chapters/typ/ch01-those-christ-hath-to-deal-withal-are-bruised.typ"
]
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: 0.01em)
  #metadata[Christ Will Not Break the Bruised Reed] <short>
  #include "chapters/typ/ch02-christ-will-not-break-the-bruised-reed.typ"
]

#heading(level: 1)[Part II: Nor Quench the Smoking Flax]

#metadata[Grace Is Little at the First] <short>
#include "chapters/typ/ch03-grace-is-little-at-the-first.typ"
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.015em)
  #metadata[Grace Is Mingled with Corruption] <short>
  #include "chapters/typ/ch04-grace-is-mingled-with-corruption.typ"
]
#metadata[Christ Will Not Quench Small Beginnings] <short>
// page fit: a footnote broke over a page; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.005em)
  #include "chapters/typ/ch05-christ-will-not-quench-small-beginnings.typ"
]
#metadata[Examine Whether We Be Such] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/typ/ch06-examine-whether-we-be-such.typ"
]
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #metadata[Some Scruples of Heart Answered] <short>
  #include "chapters/typ/ch07-some-scruples-of-heart-answered.typ"
]
#metadata[Encouraged to Set upon Duties] <short>
#include "chapters/typ/ch08-encouraged-to-set-upon-duties.typ"
#metadata[A Case About Indisposition to Duty] <short>
#include "chapters/typ/ch09-a-case-about-indisposition-to-duty.typ"
#metadata[Satan’s Representations of Christ] <short>
#include "chapters/typ/ch10-not-believe-satans-representations.typ"
#metadata[Reproof of Such as Sin Against His Mercy] <short>
#include "chapters/typ/ch11-reproof-of-such-as-sin-against-this-mercy.typ"

#heading(level: 1)[Part III: Until He Send Forth Judgment unto Victory]

#metadata[The Matter Drawn Out into Six Conclusions] <short>
#include "chapters/typ/ch12-the-matter-drawn-out-into-six-conclusions.typ"
#metadata[Christ So Mild Yet He Will Rule] <short>
#include "chapters/typ/ch13-christ-is-so-mild-that-yet-he-will-rule.typ"
#metadata[Government Joined with Judgment and Wisdom] <short>
// page fit: the chapter would end on a few lines alone; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: 0.015em)
  #include "chapters/typ/ch14-government-joined-with-judgment-and-wisdom.typ"
]
// page fit: a footnote broke over a page; its letter spacing set so it falls well (page-fit skill)
#[
  #set text(tracking: 0.005em)
  #metadata[Christ’s Government Is Victorious] <short>
  #include "chapters/typ/ch15-christs-government-is-victorious.typ"
]
#metadata[It Shall Openly Appear] <short>
#include "chapters/typ/ch16-it-shall-openly-appear.typ"
#metadata[Set Up by Christ Alone] <short>
#include "chapters/typ/ch17-set-up-by-christ-alone.typ"
#metadata[Not Without Fighting] <short>
#include "chapters/typ/ch18-not-without-fighting.typ"
#metadata[Conclusion and General Application] <short>
#include "chapters/typ/ch19-conclusion-and-general-application.typ"
