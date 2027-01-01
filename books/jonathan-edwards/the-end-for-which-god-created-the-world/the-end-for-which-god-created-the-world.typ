#import "@local/fgbooks:0.16.0": *
#import "../../../scripts/outline_marks.typ": outline-marks
#import "../../../scripts/part_running_heads.typ": part-running-heads
#import "../../../scripts/part_page_notes.typ": part-page-notes

// The first of Edwards's Two Dissertations (1765), published alone.
#show: book.with(
  title: [The End for Which God Created the~World],
  subtitle: [A Dissertation],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [
    Set from the first printing (Boston: S. Kneeland, 1765; Evans-TCP N07809), with the spelling modernized.
  ]),
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),   // Lulu: 61-150 pages
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks
// left-hand running head: the chapter (before Chapter I, the book); right-hand: the section
#show: part-running-heads.with(names: ("Chapters": [The End for Which God Created the World]))
// the chapter pages carry each chapter's own title
#show: part-page-notes.with((
  "Chapter I": [Wherein is considered, what reason teaches concerning this affair],
  "Chapter II": [Wherein it is inquired, what is to be learned from holy scriptures, concerning God’s last end in the creation of the world],
))
// a note is kept whole on its marker's page
#set text(costs: (orphan: 0%))
#show footnote.entry: it => block(breakable: false, it)
// the section titles are the 1765 printing's own, whole sentences: set smaller than a short title
#show heading.where(level: 2): it => { show text: set text(size: 14pt, hyphenate: false); it }

// "1 Kgs", "v. 12", "i. e." and the like are not parted at the end of a line
#show regex("\b[123] (Sam|Kgs|Chr|Cor|Thess|Tim|Pet|John|Peter|Corinthians)\b"): it => it.text.replace(" ", "\u{a0}")
#show regex("\b(v|vv|ch|chap|pos|sect|obj)\. \d"): it => it.text.replace(" ", "\u{a0}")
#show regex("\b(i\. e|e\. g)\."): it => it.text.replace(" ", "\u{a0}")
// an italic closing quotation mark or question mark leans into the word after it: a hair of space
#show emph: it => {
  it
  let last = if it.body.has("children") { it.body.children.last() } else { it.body }
  if last.func() == smartquote or last.at("text", default: "").ends-with("?") { h(0.08em) }
}

#metadata[The Preface of 1765] <short>
// its last lines would stand alone on the next page: its spacing set a little closer (page-fit skill)
#[
  #set text(tracking: -0.02em)
  #include "chapters/typ/preface.typ"
]
#metadata[Introduction] <short>
// the line under its title stands a little nearer the title than the text
#[
  #show align: it => v(-0.6em) + it + v(0.6em)
  #include "chapters/typ/introduction.typ"
]

= Chapter I

#metadata[I. What Reason Dictates in General] <short>
#include "chapters/typ/chapter-1/section-1.typ"
#metadata[II. What Reason Supposes God Aimed At] <short>
#include "chapters/typ/chapter-1/section-2.typ"
#metadata[III. God’s Supreme Regard to Himself] <short>
#include "chapters/typ/chapter-1/section-3.typ"
#metadata[IV. Some Objections Considered] <short>
#include "chapters/typ/chapter-1/section-4.typ"

= Chapter II

#metadata[I. God Makes Himself His Own Last End] <short>
#include "chapters/typ/chapter-2/section-1.typ"
#metadata[II. A Just Method of Arguing] <short>
#include "chapters/typ/chapter-2/section-2.typ"
#metadata[III. God’s Glory an Ultimate End] <short>
#include "chapters/typ/chapter-2/section-3.typ"
#metadata[IV. For His Name and for His Praise] <short>
#include "chapters/typ/chapter-2/section-4.typ"
#metadata[V. Communication of Good to the Creature] <short>
// its last lines would stand alone on the next page: its spacing set a little closer (page-fit skill)
#[
  #set text(tracking: -0.01em)
  #include "chapters/typ/chapter-2/section-5.typ"
]
#metadata[VI. The Glory and the Name of God] <short>
#include "chapters/typ/chapter-2/section-6.typ"
#metadata[VII. The Ultimate End Is But One] <short>
#include "chapters/typ/chapter-2/section-7.typ"
