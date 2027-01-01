// The Modern English edition (MODERN-ENGLISH-RULES.md): the same book as true-grace-distinguished.typ,
// its text from chapters/modern, paragraph for paragraph with chapters/typ.
#import "@local/fgbooks:0.15.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

#show: book.with(
  title: [True Grace, Distinguished from the Experience of Devils],
  subtitle: [#text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]],
  author: "Jonathan Edwards",
  // the Common Weal Press publisher's page, from the template, sized to this
  // small trim's text area (6.875in less 1.5in of margins)
  publishing-info: publisher-page(height: 5.35in),
  preface: [
    #align(center)[
      #text()[
        A sermon preached before

        the Synod of New York,

        convened at Newark,

        in New Jersey,

        September 28, 1752

        #v(0.6em)
        #text(size: 0.9em, style: "italic")[Printed by the desire of the Synod]
      ]
    ]

    #align(center + horizon)[
      #text(size: 11pt)[_I am afraid, however, that just as Eve was deceived by the serpent’s cunning, your#super[+] minds may be led astray from your#super[+] simple and pure devotion to Christ._

      — 2 Corinthians 11:3

      #v(0.8em)
      _For Satan himself masquerades as an angel of light._

      — 2 Corinthians 11:14

      #v(1.5em)
      #text(size: 8pt)[Scripture is quoted from the Berean Standard Bible, kept closer to the author’s own Bible where his argument rests on its wording; capitals for God in quotations (He, His) follow the BSB. “You#super[+]” marks every plural “you” (the older “ye”); a plain “you” is singular or general.]]
    ]
  ],
  // the trim of Sinners: Edwards's sermons as small books
  page-height: 6.875in,
  page-width: 4.25in,
  page-margin: (top: 0.9in, bottom: 0.6in, outside: 0.6in, inside: 0.625in),   // Lulu: 61-150 pages
  show-outline: false
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks

#metadata[True Grace] <short>
// page fit: the chapter would end on a few lines alone; its word spacing opened a little so it falls well (page-fit skill)
#[
  #set text(spacing: 104%)
  #include "chapters/modern/sermon.typ"
]
