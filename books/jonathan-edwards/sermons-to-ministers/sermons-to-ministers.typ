#import "@local/fgbooks:0.16.0": *
#import "../../../scripts/outline_marks.typ": outline-marks
#import "../../../scripts/part_running_heads.typ": part-running-heads
#import "../../../scripts/part_page_notes.typ": part-page-notes

// the contents: the long part titles a little smaller, so that each keeps its page number on its line
#show outline.entry.where(level: 1): set text(0.8em)

// Edwards's four printed sermons to and about ministers, in the order he preached them, each after a part
// page with its own title-page lines. The volume's title is a working title until the editor decides it.
#show: book.with(
  title: [Sermons to Ministers],
  subtitle: [Four Sermons, 1743–1749],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [
    Set from the Boston printings of 1743, 1744, 1746 and 1750 (Evans-TCP N04195, N04354, N04634 and N05154), with the spelling modernized.
  ]),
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
    _Watch ye, and keep them, until ye weigh them before the chief of the priests, and the Levites, and chief of the fathers of Israel, at Jerusalem, in the chambers of the house of the Lord._ \
    — Ezra 8:29
  ],
  "The True Excellency of a Minister of the Gospel": [
    Preached at Pelham, August 30, 1744, being the day of the ordination of the Rev. Mr. Robert Abercrombie to the work of the gospel ministry in that place

    #v(0.6em)
    _And of Levi he said, Let thy Thummim and thy Urim be with thy Holy One._ \
    — Deuteronomy 33:8
  ],
  "The Church’s Marriage to Her Sons, and to Her God": [
    Preached at the instalment of the Rev. Mr. Samuel Buel as pastor of the church and congregation at East Hampton on Long Island, September 19, 1746
  ],
  "Christ the Great Example of Gospel Ministers": [
    Preached at Portsmouth, at the ordination of the Rev. Mr. Job Strong to the pastoral office over the South Church in that place, June 28, 1749
  ],
))

// the announced heads of the first sermon carry their own numerals: no bullets
#set list(marker: [], indent: 1em)

= The Great Concern of a Watchman for Souls

#metadata[The Watchman’s Duty and Account] <short>
#include "chapters/typ/watchman.typ"
#metadata[The Charge Given by Mr. Hopkins] <short>
#include "chapters/typ/charge.typ"

= The True Excellency of a Minister of the Gospel

#metadata[The True Excellency of a Gospel Minister] <short>
#include "chapters/typ/excellency.typ"

= The Church’s Marriage to Her Sons, and to Her God

#metadata[The Church’s Marriage to Her Sons, and to Her God] <short>
#include "chapters/typ/marriage.typ"

= Christ the Great Example of Gospel Ministers

#metadata[Christ the Example of Ministers] <short>
#include "chapters/typ/example.typ"
