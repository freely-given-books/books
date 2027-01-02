// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as the-end-for-which-god-created-the-world.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.16.0": *
#import "../../../scripts/outline_marks.typ": outline-marks
#import "../../../scripts/part_running_heads.typ": part-running-heads
#import "../../../scripts/part_page_notes.typ": part-page-notes

// The first of Edwards's Two Dissertations (1765), published alone.
#show: book.with(
  title: [The End for Which God Created the~World],
  subtitle: [A Dissertation \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [
    Set from the first printing (Boston: S. Kneeland, 1765; Evans-TCP N07809), in modern English.
  ]),
  preface: [
    #align(center + horizon)[
      #block(width: 85%)[
        #text(size: 9pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general. A note that begins with ‡ is ours.]
      ]
    ]
  ],
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),   // Lulu: 61-150 pages
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks
// left-hand running head: the chapter (before Chapter I, the book); right-hand: the section
#show: part-running-heads.with(names: ("Chapters": [The End for Which God Created the World]))
// the chapter pages carry each chapter's own title
#show: part-page-notes.with((
  "Chapter I": [In which it is considered what reason teaches concerning this matter],
  "Chapter II": [In which it is asked what is to be learned from the holy scriptures concerning God’s last end in the creation of the world],
))
// a note is kept whole on its marker's page
#set text(costs: (orphan: 0%))
#show footnote.entry: it => block(breakable: false, it)
// the section titles are the 1765 printing's own, whole sentences: set smaller than a short title
#show heading.where(level: 2): it => { show text: set text(size: 14pt, hyphenate: false); it }

// "1 Kgs", "v. 12", "i. e." and the like are not parted at the end of a line
#show regex("\b[123] (Sam|Kgs|Chr|Cor|Thess|Tim|Pet|John|Peter|Corinthians)\b"): it => it.text.replace(" ", "\u{a0}")
#show regex("\b(v|vv|ch|chap|pos|sect|obj|verse|verses|chapter|Position)\.? \d"): it => it.text.replace(" ", "\u{a0}")
#show regex("\b(i\. e|e\. g)\."): it => it.text.replace(" ", "\u{a0}")
// an italic closing quotation mark or question mark leans into the word after it: a hair of space
#show emph: it => {
  it
  let last = if it.body.has("children") { it.body.children.last() } else { it.body }
  if last.func() == smartquote or last.at("text", default: "").ends-with("?") { h(0.08em) }
}

#metadata[The Preface of 1765] <short>
// page fit: spacing set a little differently, so that it does not end on a few lines alone
#[
  #set text(tracking: -0.02em)
  #include "chapters/modern/preface.typ"
]
#metadata[Introduction] <short>
// the line under its title stands a little nearer the title than the text
#[
  #show align: it => v(-0.6em) + it + v(0.6em)
  // page fit: spacing set a little differently, so that it does not end on a few lines alone
#[
  #set text(tracking: -0.005em)
  #include "chapters/modern/introduction.typ"
]
]

= Chapter I

#metadata[I. What Reason Dictates in General] <short>
#include "chapters/modern/chapter-1/section-1.typ"
#metadata[II. What Reason Supposes God Aimed At] <short>
#include "chapters/modern/chapter-1/section-2.typ"
#metadata[III. God’s Supreme Regard for Himself] <short>
#include "chapters/modern/chapter-1/section-3.typ"
#metadata[IV. Some Objections Considered] <short>
// page fit: spacing set a little differently, so that it does not end on a few lines alone
#[
  #set text(spacing: 104%)
  #include "chapters/modern/chapter-1/section-4.typ"
]

= Chapter II

#metadata[I. God Makes Himself His Own Last End] <short>
#include "chapters/modern/chapter-2/section-1.typ"
#metadata[II. A Right Method of Arguing] <short>
#include "chapters/modern/chapter-2/section-2.typ"
#metadata[III. God’s Glory an Ultimate End] <short>
#include "chapters/modern/chapter-2/section-3.typ"
#metadata[IV. For His Name and for His Praise] <short>
#include "chapters/modern/chapter-2/section-4.typ"
#metadata[V. Communication of Good to the Creature] <short>
// page fit: spacing set a little differently, so that it does not end on a few lines alone
#[
  #set text(spacing: 105%)
  #include "chapters/modern/chapter-2/section-5.typ"
]
#metadata[VI. The Glory and the Name of God] <short>
#include "chapters/modern/chapter-2/section-6.typ"
#metadata[VII. The Ultimate End Is But One] <short>
// page fit: spacing set a little differently, so that it does not end on a few lines alone
#[
  #set text(tracking: -0.005em)
  #include "chapters/modern/chapter-2/section-7.typ"
]
