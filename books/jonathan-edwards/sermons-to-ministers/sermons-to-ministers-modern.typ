// The Modern English edition (MODERN-ENGLISH-RULES.md): the same volume as sermons-to-ministers.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.16.0": *
#import "../../../scripts/outline_marks.typ": outline-marks
#import "../../../scripts/part_running_heads.typ": part-running-heads
#import "../../../scripts/part_page_notes.typ": part-page-notes

// the contents: the long part titles a little smaller, so that each keeps its page number on its line
#show outline.entry.where(level: 1): set text(0.8em)

// The volume's title and subtitle are a working title until the editor decides them: taken from the Classic's
// print file, so that they are changed there only.
#let classic = read("sermons-to-ministers.typ")
#let classic-line(key) = classic.match(regex("\n  " + key + ": \[(.+)\],\n")).captures.first()

#show: book.with(
  title: [#classic-line("title")],
  subtitle: [#classic-line("subtitle") \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [
    Set from the Boston printings of 1743, 1744, 1746 and 1750 (Evans-TCP N04195, N04354, N04634 and N05154), in modern English.
  ]),
  preface: [
    #align(center + horizon)[
      #block(width: 85%)[
        #text(size: 9pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]
      ]
    ]
  ],
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 0.625in),   // Lulu: 61-150 pages
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks

// left-hand running head: the sermon; right-hand: in the sermon itself, what it was preached for
#show: part-running-heads.with(main: (
  "The Great Concern of a Watchman for Souls": [Northampton, 1743],
  "The True Excellency of a Minister of the Gospel": [Pelham, 1744],
  "The Church’s Marriage to Her Sons, and to Her God": [East Hampton, 1746],
  "Christ the Great Example of Gospel Ministers": [Portsmouth, 1749],
))

// the part pages carry each sermon's own title-page lines
#show: part-page-notes.with((
  "The Great Concern of a Watchman for Souls": [
    Preached at the ordination of the Rev. Mr. Jonathan Judd to the pastoral office over the church of Christ in the new precinct at Northampton, June 8, 1743

    #v(0.6em)
    _Watch and keep them until you#super[+] weigh them out in the chambers of the house of the #smallcaps[Lord] in Jerusalem before the leading priests, Levites, and heads of the Israelite families._ \
    — Ezra 8:29
  ],
  "The True Excellency of a Minister of the Gospel": [
    Preached at Pelham, August 30, 1744, the day of the ordination of the Rev. Mr. Robert Abercrombie to the work of the gospel ministry in that place

    #v(0.6em)
    _Concerning Levi he said: “Let Your Thummim and Your Urim be with Your godly one.”_ \
    — Deuteronomy 33:8
  ],
  "The Church’s Marriage to Her Sons, and to Her God": [
    Preached at the installation of the Rev. Mr. Samuel Buel as pastor of the church and congregation at East Hampton on Long Island, September 19, 1746
  ],
  "Christ the Great Example of Gospel Ministers": [
    Preached at Portsmouth, at the ordination of the Rev. Mr. Job Strong to the pastoral office over the South Church in that place, June 28, 1749
  ],
))

// the announced heads of the first sermon carry their own numerals: no bullets
#set list(marker: [], indent: 1em)

= The Great Concern of a Watchman for Souls

#metadata[The Watchman’s Duty and Account] <short>
// page fit: word spacing a little open, so that the sermon does not end on two lines
#[
  #set text(spacing: 105%)
  #include "chapters/modern/watchman.typ"
]
#metadata[The Charge Given by Mr. Hopkins] <short>
#include "chapters/modern/charge.typ"

= The True Excellency of a Minister of the Gospel

#metadata[The True Excellency of a Gospel Minister] <short>
#include "chapters/modern/excellency.typ"

= The Church’s Marriage to Her Sons, and to Her God

#metadata[The Church’s Marriage to Her Sons, and to Her God] <short>
#include "chapters/modern/marriage.typ"

= Christ the Great Example of Gospel Ministers

#metadata[Christ the Example of Ministers] <short>
#include "chapters/modern/example.typ"
