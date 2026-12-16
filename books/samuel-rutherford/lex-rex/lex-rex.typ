#import "@local/fgbooks:0.15.0": *
#import "../../../scripts/outline_marks.typ": outline-marks

#show: book.with(
  title: [Lex, Rex],
  subtitle: [The Law and the Prince],
  author: "Samuel Rutherford",
  // the Common Weal Press publisher's page, from the template (EDITION-RULES 6: the printing,
  // the transcription, the spelling modernized; nothing more)
  publishing-info: publisher-page(note: [
    Set from the London printing of 1644 (EEBO-TCP A57975), with the spelling modernized.
  ]),
  // 6x9 for now (the format card, one 6x9 volume or two, is open): change the trim here
  page-width: 6in,
  page-height: 9in,
  font-size: 10.5pt,
  page-margin: (bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1.125in),   // Lulu: 401-600 pages
)

// the outline: every level full width, each numbered point marked by its level
#show: outline-marks

// a note kept whole on its page (as Gouge and Religious Affections)
#show footnote.entry: it => block(breakable: false, it)

// contents and running-head labels, one per chapter in order (the template pairs them with the
// chapters by index)
#metadata[The Preface] <short>
#include "chapters/typ/preface.typ"
#metadata[Question I: In What Sense Is Government from God?] <short>
#include "chapters/typ/question-01.typ"
#metadata[Question II: Is Government from the Law of Nature?] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(tracking: 0.02em)
  #include "chapters/typ/question-02.typ"
]
#metadata[Question III: Are Royal Power and Its Forms from God?] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.01em)
  #include "chapters/typ/question-03.typ"
]
#metadata[Question IV: Is the King from God Alone?] <short>
#include "chapters/typ/question-04.typ"
#metadata[Question V: Is God the Immediate Author of Sovereignty?] <short>
#include "chapters/typ/question-05.typ"
#metadata[Question VI: Is the King Designated by God Alone?] <short>
#include "chapters/typ/question-06.typ"
#metadata[Question VII: Is the King of the People’s Making?] <short>
#include "chapters/typ/question-07.typ"
#metadata[Question VIII: Can the People Hold Power of Government?] <short>
#include "chapters/typ/question-08.typ"
#metadata[Question IX: Does Sovereignty Remain in the People?] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-09.typ"
]
#metadata[Question X: Is Royal Birth Equal to Divine Anointing?] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.01em)
  #include "chapters/typ/question-10.typ"
]
#metadata[Question XI: King by Birth or King by Election?] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 110%)
  #set text(tracking: 0.01em)
  #include "chapters/typ/question-11.typ"
]
#metadata[Question XII: May a Kingdom Be Won by Conquest Alone?] <short>
#include "chapters/typ/question-12.typ"
#metadata[Question XIII: Is Royal Dignity from Nature?] <short>
#include "chapters/typ/question-13.typ"
#metadata[Question XIV: The King Made Conditionally, by Covenant] <short>
#include "chapters/typ/question-14.typ"
#metadata[Question XV: Is the King a Father?] <short>
#include "chapters/typ/question-15.typ"
#metadata[Question XVI: Is the King Lord of Men and Things?] <short>
#include "chapters/typ/question-16.typ"
#metadata[Question XVII: Is the King’s Power a Trust?] <short>
#include "chapters/typ/question-17.typ"
#metadata[Question XVIII: The Manner of the King (1 Sam 8:11)] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 100%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-18.typ"
]
#metadata[Question XIX: Is the King above the People?] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-19.typ"
]
#metadata[Question XX: Inferior Judges: God’s or the King’s?] <short>
#include "chapters/typ/question-20.typ"
#metadata[Question XXI: The Power of the People and Parliament] <short>
#include "chapters/typ/question-21.typ"
#metadata[Question XXII: Is the King’s Power Absolute or Limited?] <short>
#include "chapters/typ/question-22.typ"
#metadata[Question XXIII: May the King Dispense with Laws?] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.01em)
  #include "chapters/typ/question-23.typ"
]
#metadata[Question XXIV: A King and a Tyrant] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-24.typ"
]
#metadata[Question XXV: The People’s Safety, the Supreme Law] <short>
#include "chapters/typ/question-25.typ"
#metadata[Question XXVI: Is the King above the Law?] <short>
#include "chapters/typ/question-26.typ"
#metadata[Question XXVII: The King as Interpreter of the Law] <short>
#include "chapters/typ/question-27.typ"
#metadata[Question XXVIII: Are Defensive Wars Lawful?] <short>
#include "chapters/typ/question-28.typ"
#metadata[Question XXIX: The King’s Person and the King’s Office] <short>
#include "chapters/typ/question-29.typ"
#metadata[Question XXX: Passive Obedience, Resistance and Flight] <short>
#include "chapters/typ/question-30.typ"
#metadata[Question XXXI: Is Self-Defense Lawful?] <short>
#include "chapters/typ/question-31.typ"
#metadata[Question XXXII: Defensive Wars in Scripture] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 100%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-32.typ"
]
#metadata[Question XXXIII: Does Romans 13 Forbid All Resistance?] <short>
#include "chapters/typ/question-33.typ"
#metadata[Question XXXIV: The Royalists against Defensive Wars] <short>
#include "chapters/typ/question-34.typ"
#metadata[Question XXXV: The Early Martyrs and Defensive Wars] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-35.typ"
]
#metadata[Question XXXVI: Is the Power of War in the King Alone?] <short>
#include "chapters/typ/question-36.typ"
#metadata[Question XXXVII: May Scotland Help England?] <short>
#include "chapters/typ/question-37.typ"
#metadata[Question XXXVIII: Is Monarchy the Best Government?] <short>
#include "chapters/typ/question-38.typ"
#metadata[Question XXXIX: A Prerogative above the Law?] <short>
#include "chapters/typ/question-39.typ"
#metadata[Question XL: Have the People Any Power over the King?] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 100%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-40.typ"
]
#metadata[Question XLI: Do We Teach the Doctrine of the Jesuits?] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.005em)
  #include "chapters/typ/question-41.typ"
]
#metadata[Question XLII: Are Christian Kings Christ’s Vicegerents?] <short>
#include "chapters/typ/question-42.typ"
#metadata[Question XLIII: Is Scotland’s King an Absolute Prince?] <short>
// page fit: chapter would end on a few lines alone; loosened so the last page is fuller
#[
  #set text(spacing: 105%)
  #set text(tracking: 0.01em)
  #include "chapters/typ/question-43.typ"
]
#metadata[Question XLIV: General Results, in Some Few Corollaries] <short>
#include "chapters/typ/question-44.typ"
