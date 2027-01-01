#import "@local/fgbooks:0.15.0": *
#import "../../../scripts/outline_marks.typ": outline-marks
#import "../../../scripts/part_running_heads.typ": part-running-heads
#import "../../../scripts/part_page_notes.typ": part-page-notes

// A Surprising Work of God in Modern English: the same print volume as a-surprising-work-of-god.typ (same order, same part pages), its text the three books' Modern English editions (chapters/modern), unchanged here (MODERN-ENGLISH-RULES.md).
// A Surprising Work of God: a print volume of three of the books, in the order Edwards wrote them: A
// Faithful Narrative (1736), The Distinguishing Marks (1741) and An Account of the Revival at
// Northampton (1743). Each is its own book, with its own TEI, ebook and sign-off; this file only sets
// their chapters in one paperback, each after a part page.
#show: book.with(
  title: [A Surprising Work of God],
  subtitle: [Three Writings on the Revival \ in New England, 1737–1743 \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [Part 1 is the third edition of _A Faithful Narrative_ (Boston, 1738). Part 2 is _The Distinguishing Marks_ (Boston, 1741). Part 3 first appeared in Thomas Prince’s _The Christian History_ (Boston, 1744).]),
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)

// the outline of The Distinguishing Marks: every level full width, each numbered point marked by its level
#show: outline-marks

// running heads (the editor, 2026-12-05): the left-hand page names the work it is in, the right-hand one
// the chapter; in each work's main text, what the work is (no section headings)
#show: part-running-heads.with(main: (
  "A Faithful Narrative of the Surprising Work of God": [A Letter to Dr. Benjamin Colman],
  "The Distinguishing Marks of a Work of the Spirit of God": [A Sermon Preached at New Haven],
  "An Account of the Revival at Northampton, 1740–1742": [A Letter to the Rev. Thomas Prince],
))

// the part pages carry each work's own title-page lines (the editor, 2026-12-05, card #410); the same
// lines are in volume.toml for the ebook
#show: part-page-notes.with((
  "A Faithful Narrative of the Surprising Work of God": [
    In the conversion of many hundred souls in Northampton, and the neighbouring towns and villages of the county of Hampshire, in the province of the Massachusetts-Bay in New England

    In a letter to the Rev. Dr. Benjamin Colman of Boston, written by the Rev. Mr. Edwards, minister of Northampton, November 6, 1736

    Published with a large preface by the Rev. Dr. Watts and Dr. Guyse of London, a shorter by some of the ministers of Boston, and an attestation from some of the ministers of Hampshire
  ],
  "The Distinguishing Marks of a Work of the Spirit of God": [
    Applied to that uncommon operation that has lately appeared on the minds of many of the people of this land, with a particular consideration of the extraordinary circumstances with which this work is attended

    A discourse delivered at New Haven, September 10, 1741, the day after the commencement

    With a preface by the Rev. Mr. Cooper of Boston

    #v(0.6em)
    _Beloved, do not believe every Spirit, but test the spirits to see whether they are from God._ \
    — 1 John 4:1
  ],
  "An Account of the Revival at Northampton, 1740–1742": [
    Written at Northampton, December 12, 1743, to the Rev. Thomas Prince
  ],
))

= A Faithful Narrative of the Surprising Work of God

// the preface's centred one-line datelines get room above and below (layout only: the chapter file stays as the TEI gives it)
#[#show align: it => if it.alignment == center { v(0.6em); it; v(0.6em) } else { it }
#include "../a-faithful-narrative-of-the-surprising-work-of-god/chapters/modern/preface-watts-guyse.typ"]
#include "../a-faithful-narrative-of-the-surprising-work-of-god/chapters/modern/preface-boston-ministers.typ"
#include "../a-faithful-narrative-of-the-surprising-work-of-god/chapters/modern/attestation.typ"
#include "../a-faithful-narrative-of-the-surprising-work-of-god/chapters/modern/narrative.typ"

= The Distinguishing Marks of a Work of the Spirit of God

#include "../the-distinguishing-marks-of-a-work-of-the-spirit-of-god/chapters/modern/preface.typ"
#include "../the-distinguishing-marks-of-a-work-of-the-spirit-of-god/chapters/modern/sermon.typ"

= An Account of the Revival at Northampton, 1740–1742

// the closing dateline gets room above it (layout only: the chapter file stays as the TEI gives it)
#[#show "Northampton, December 12, 1743.": it => { v(0.6em); it }
#include "../an-account-of-the-revival-at-northampton/chapters/modern/letter.typ"]
