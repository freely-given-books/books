#import "@local/fgbooks:0.16.0": *
#import "../../../scripts/outline_marks.typ": outline-marks
#import "../../../scripts/part_running_heads.typ": part-running-heads
#import "../../../scripts/part_page_notes.typ": part-page-notes

// A Divine and Supernatural Light, and Other Sermons in Modern English: the same print volume as the Classic's file: a print volume of four of
// Edwards's printed sermons, in the order they were printed, each after a part page with its own title-page
// lines. Each is its own book, with its own TEI, ebook and sign-off; this file only sets their chapters in
// one paperback.

// the contents: the long part titles a little smaller, so that each keeps its page number on its line
#show outline.entry.where(level: 1): set text(0.8em)

#show: book.with(
  title: [A Divine and Supernatural Light, and Other Sermons],
  subtitle: [Four Sermons, 1731–1753 \ #v(0.6em) #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Jonathan Edwards",
  publishing-info: publisher-page(note: [
    Set from the Boston printings of 1731, 1734 and 1751 and the New York printing of 1753, in modern English.
  ]),
  preface: [
    #align(center + horizon)[
      #text(size: 9pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]
    ]
  ],
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in),   // Lulu: 151-400 pages
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks

// left-hand running head: the sermon; right-hand: in the sermon itself, its text
#show: part-running-heads.with(main: (
  "God Glorified in Man’s Dependence": [1 Corinthians 1:29–31],
  "A Divine and Supernatural Light": [Matthew 16:17],
  "A Farewell Sermon": [2 Corinthians 1:14],
  "True Grace, Distinguished from the Experience of Devils": [James 2:19],
))

// the part pages carry each sermon's own title-page lines
#show: part-page-notes.with((
  "God Glorified in Man’s Dependence": [
    A sermon preached on the public lecture in Boston, July 8, 1731

    #v(0.6em)
    _Lest Israel glorify themselves over Me, saying, ‘My own hand has saved me.’_ \
    — Judges 7:2

  ],
  "A Divine and Supernatural Light": [
    Immediately imparted to the soul by the Spirit of God, shown to be both a scriptural and rational doctrine

    A sermon preached at Northampton, 1734

    #v(0.6em)
    _Until the day dawns and the morning star rises in your#super[+] hearts._ \
    — 2 Peter 1:19

  ],
  "A Farewell Sermon": [
    Preached at the First Precinct in Northampton, June 22, 1750, after the people’s public rejection of their minister

    #v(0.6em)
    _Therefore I testify to you#super[+] this day that I am innocent of the blood of all men. For I did not shrink back from declaring to you#super[+] the whole counsel of God._ \
    — Acts 20:26, 27

    #v(0.6em)
    _Have I now become your#super[+] enemy by telling you#super[+] the truth?_ \
    — Galatians 4:16

  ],
  "True Grace, Distinguished from the Experience of Devils": [
    A sermon preached before the Synod of New York, convened at Newark, in New Jersey, September 28, 1752

    _Printed by the desire of the Synod_

    #v(0.6em)
    _I am afraid, however, that just as Eve was deceived by the serpent’s cunning, your#super[+] minds may be led astray from your#super[+] simple and pure devotion to Christ._ \
    — 2 Corinthians 11:3

    #v(0.6em)
    _For Satan himself masquerades as an angel of light._ \
    — 2 Corinthians 11:14

  ],
))

= God Glorified in Man’s Dependence

#include "../god-glorified-in-mans-dependence/chapters/modern/to-the-reader.typ"
#include "../god-glorified-in-mans-dependence/chapters/modern/sermon.typ"

= A Divine and Supernatural Light

#include "../a-divine-and-supernatural-light/chapters/modern/preface.typ"
#include "../a-divine-and-supernatural-light/chapters/modern/sermon.typ"

= A Farewell Sermon

#include "../a-farewell-sermon/chapters/modern/preface.typ"
#include "../a-farewell-sermon/chapters/modern/sermon.typ"

= True Grace, Distinguished from the Experience of Devils

#include "../true-grace-distinguished/chapters/modern/sermon.typ"
