#import "@local/fgbooks:0.16.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as some-thoughts-concerning-the-revival.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#show: book.with(
  title: [Some Thoughts Concerning the Present Revival of Religion in New~England],
  subtitle: [And the Way in Which It Ought to Be Acknowledged and~Promoted \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [
    Set from the first printing (Boston: S. Kneeland and T. Green, 1742; Evans-TCP N04004), in modern English.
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
// a note is kept whole on its marker's page
#set text(costs: (orphan: 0%))
#show footnote.entry: it => block(breakable: false, it)
// the part titles are the 1742 printing's own, whole sentences: set smaller than a short title
#show heading.where(level: 2): it => { show text: set text(size: 15pt, hyphenate: false); it }

// "1 Cor", "v. 12", "i. e." and the like are not parted at the end of a line
#show regex("\b[123] (Sam|Kgs|Chr|Cor|Thess|Tim|Pet|John|Peter|Samuel|Kings|Chronicles|Corinthians|Thessalonians|Timothy)\b"): it => it.text.replace(" ", "\u{a0}")
#show regex("\b(v|vv|ch|chap|p|Mr|Mrs|Dr)\. [\dA-Z]"): it => it.text.replace(" ", "\u{a0}")
#show regex("\b(i\. e|e\. g)\."): it => it.text.replace(" ", "\u{a0}")

#metadata[The Preface] <short>
#include "chapters/modern/preface.typ"
#metadata[I. A Glorious Work of God] <short>
#include "chapters/modern/part-1.typ"
#metadata[II. The Obligation to Promote This Work] <short>
#include "chapters/modern/part-2.typ"
#metadata[III. Its Promoters Wrongly Blamed] <short>
#include "chapters/modern/part-3.typ"
#metadata[IV. What Is to Be Corrected or Avoided] <short>
#include "chapters/modern/part-4.typ"
#metadata[V. What Ought to Be Done to Promote It] <short>
#include "chapters/modern/part-5.typ"
