#import "@local/fgbooks:0.16.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

// Edwards's sixteen lectures on 1 Corinthians 13, as first printed in 1852.
#show: book.with(
  title: [Charity and Its~Fruits],
  subtitle: [Christian Love as Manifested in the Heart and Life],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [
    Set from the first printing (New York: Robert Carter & Brothers, 1852), with the spelling modernized.
  ]),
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

// "1 Cor", "v. 12", "i. e." and the like are not parted at the end of a line
#show regex("\b[123] (Sam|Kgs|Chr|Cor|Thess|Tim|Pet|John|Peter|Corinthians|Thessalonians|Timothy)\b"): it => it.text.replace(" ", "\u{a0}")
#show regex("\b(i\. e|e\. g)\."): it => it.text.replace(" ", "\u{a0}")

#metadata[Introduction to the 1852 Edition] <short>
#include "chapters/typ/introduction.typ"
#metadata[I. Charity, or Love, the Sum of All Virtue] <short>
#include "chapters/typ/lecture-01.typ"
#metadata[II. More Excellent than Extraordinary Gifts] <short>
#include "chapters/typ/lecture-02.typ"
#metadata[III. All in Vain Without Charity] <short>
#include "chapters/typ/lecture-03.typ"
#metadata[IV. Charity Meekly Bears Injuries] <short>
#include "chapters/typ/lecture-04.typ"
#metadata[V. Charity Disposes Us to Do Good] <short>
#include "chapters/typ/lecture-05.typ"
#metadata[VI. Charity Inconsistent with an Envious Spirit] <short>
#include "chapters/typ/lecture-06.typ"
#metadata[VII. The Spirit of Charity Is an Humble Spirit] <short>
#include "chapters/typ/lecture-07.typ"
#metadata[VIII. The Opposite of a Selfish Spirit] <short>
#include "chapters/typ/lecture-08.typ"
#metadata[IX. The Opposite of an Angry Spirit] <short>
#include "chapters/typ/lecture-09.typ"
#metadata[X. The Opposite of a Censorious Spirit] <short>
#include "chapters/typ/lecture-10.typ"
#metadata[XI. True Grace Tends to Holy Practice] <short>
#include "chapters/typ/lecture-11.typ"
#metadata[XII. Willing to Undergo All Sufferings] <short>
#include "chapters/typ/lecture-12.typ"
#metadata[XIII. All the Graces of Christianity Connected] <short>
#include "chapters/typ/lecture-13.typ"
#metadata[XIV. Charity Not to Be Overthrown] <short>
#include "chapters/typ/lecture-14.typ"
#metadata[XV. The Spirit Forever Communicated] <short>
#include "chapters/typ/lecture-15.typ"
#metadata[XVI. Heaven, a World of Charity, or Love] <short>
// its last lines would stand alone on the last page: its spacing opened a little (page-fit skill)
#[
  #set text(spacing: 106%)
  #include "chapters/typ/lecture-16.typ"
]
