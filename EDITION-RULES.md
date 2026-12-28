# Edition rules

> **Every rule here has an entry in [`books/decisions.toml`](books/decisions.toml)** (its id, date,
> source, and which released books still owe it). A new editor decision goes into this file and
> the register in the same PR; the register says how it reaches the books already out.

The press's standing editorial decisions, in one place, so a book can be made from start to
finish without asking about anything settled here. Each rule names where it came from. When a
book needs something these rules do not cover, ask the editor once, then add the answer here.

**The Classic is the critical edition** (the editor, 2026-11-16): the text the press stands
behind, the author's own words with updated spelling.

Three layers, never mixed (the editor, 2026-11-05):

| Layer | What it is | Example |
| --- | --- | --- |
| **as printed** (`orig`) | the base printing, letter for letter | approueth |
| **spelling** (`reg[@type=spelling]`) | the same words in modern letters | approveth |
| **modernized** (`reg[@type=grammar\|emendation]`) | a different word or form | approves |

The reading edition is spelling-modernized; grammar and wording change only where a rule below
says so. A spelling table stops at the spelling layer: it never maps a word to a grammar change
(approueth → approves was such a slip in Christian Economy, 2026-11-05; `rules.spelling_archaisms`
checks it).

The Modern English edition, a second edition beside the reading edition, has its own rules:
`MODERN-ENGLISH-RULES.md`.

## 1. Choosing the base

Case by case, with the evidence shown to the editor (2026-11-08):

1. **An EEBO-TCP or Evans text exists → it is the base**, untouched, as `source/<ID>.tcp.xml`.
   TCP is a default, not a guarantee (Simon Magus's TCP had many errors): it still gets a light
   Kraken + Tesseract witness pass.
2. **No TCP →** decide per book: our own Kraken + Tesseract reading of a scanned printing
   (the full pipeline), with CCEL, Gutenberg, Goold and other texts as witnesses. CCEL is a
   witness wherever a scan of the printing exists, not the base (2026-11-04).
3. **Either way, look for a later edition by the author himself** (a lifetime revision). If it
   adds real clarifications, bring the differences to the editor; basing on it is their call
   (Grace Abounding: the 1688 edition, a book Bunyan kept revising; The Bruised Reed: the 1635
   printing, the last in Sibbes's lifetime, 2026-12-01).
4. **The base is one named printing** (edition, year, scan id, reason, in `SOURCES.md`); every
   other printing is a witness. Once made, the base changes only with a recorded reason (page
   breaks above all). A book already approved stays on its base; books move to a new base one at
   a time (2026-11-08).
5. **Keep every source** (2026-11-08, widened 2026-12-06): every scan, OCR run, TCP clone, IIIF
   download and witness file a book uses is cached under `work/<book>/scan-<year>[-source]/` with
   a README naming the item and URL, full page images and not only crops. Look there before
   downloading. Never delete them to free space (archive.org, CCEL or Gutenberg can go down for
   weeks); offer a move to the editor's external server instead. Get scans from archive.org
   `bim_early-english-books-*` first, and run Kraken + Tesseract on them.

## 2. The as-printed layer: verbatim

As close to the printed page as we can get ("what it looks like if you pick up the original book
in the library", the editor's first priority, 2026-10-25). Only real errors change it, each
recorded with its evidence:

- **Gaps:** every illegible letter and word, and every Greek, Hebrew or other non-Latin passage
  the transcription could not key, read from the page images (`GAP_FIXES`, so the as-printed
  layer gets it too). **No "in non-Latin alphabet" placeholder ever reaches a draft** (the
  editor, 2026-11-08, after A Divine Cordial's footnote 157): grep `chapters/typ`,
  `chapters/modern` and the built PDF, EPUB and reader for it before any draft; a second edition
  helps where the first is stained.
- **Keying slips:** where two OCR readings of the same printing agree against the TCP, read on
  the page image, recorded as supplement `<corrections>`.
- **Nothing else:** not the printer's own misprints (those are corrected in the reading text), not
  spelling, not a model's reading. OCR and vision models only flag different-word discrepancies
  (this/his, hands/bands); they lean modern ("incouraged" read as "encouraged") and fail on b/h
  and ſ/f, so the page image decides, read by a person (2026-10-25).

**The early print decides** (the editor, 2026-11-17, The Pilgrim's Progress): before emending a
suspected slip in a later base text (CCEL, a 19th-century reprint), find the early printing
(archive.org EEBO scans), cache it as rule 1.5 says, and follow it. Its reading can refine the
editor's chosen option (Mark 8:34 as printed, not 8:35); say so in the done-note. Where the base
is itself an early printing, its page images win over the TCP that transcribes it (The
Resurrection of the Dead, 1665, 2026-12-01).

**Latin readings are Claude's calls** (the editor, 2026-11-23, Institutes card #339: "I don't know
Latin"): which Latin reading stands, and any fix that rests on the Latin, is decided by Claude by
these rules and recorded with its reason in the book's notes or a done-note, never put to the
editor as a card. English style, tone and policy still go to the editor.

## 3. The reading edition

The editor keeps this deliberately loose rather than a formula (2026-11-08): **updated spelling
and punctuation always; wording only where it is really needed.** Goold (or a book's standard
later editor) is a good frame for wording but not binding; we have overruled him.

What the finished books show (counted from their TEIs, 2026-11-08):

**Always changed**

| | Example | Note |
| --- | --- | --- |
| letter forms | ſ → s, vv → w, u/v, i/j, Ʋ → U | machine |
| spelling | approueth → approveth, shew → show, choyce → choice, weakned → weakened, terrour → terror; American: labour → labor, defence → defense, centre → center, Saviour → Savior | machine + book's `SPELLING`; any old spelling with a plain modern form is modernized by default, in American spelling (2026-11-08; All of Grace and Indwelling Sin; released British-spelled books change at their next revision); KJV phrases like "defenced cities" kept |
| compounds | it self → itself, our selves → ourselves, what ever → whatever, to day → today | "any thing", "every one" kept as printed (Owen's books, 2026-11-09) |
| elided past forms | fill'd → filled, condemn'd → condemned, long-lif'd → long-lived, lay'n → lain, dropt → dropped, blest → blessed | 2026-11-08, A Divine Cordial; search `\w+'d\b` and -t forms in every spelling pass; the as-printed layer keeps them; 'tis and other contractions stay |
| capitals | mid-sentence nouns lowercased (Grace → grace); drop-cap words (HAving → Having) | |
| God | always capitalized when it means God (the name, not the pronouns) | 2026-11-01, All of Grace |
| Holy Ghost / Holy Spirit | capital H where the words name the Spirit ("the holy Ghost" → "the Holy Ghost"); after a possessive, "that" or "and" the adjective follows the print ("his holy Spirit", "that holy Spirit of promise") | 2026-11-14, eight books (books PR #184); `rules.holy_name_capitalized` |
| Scripture references | Heb. xii. 5 → Heb 12:5; spelled out where the sentence reads it ("in Romans 8:28"); v., vv., ch. | 2026-10-27, all books, signed ones included; SBL abbreviations without stops (Gen, Exod, Ps, Prov, Isa, Matt, 1 Cor, 1 Thess, Jas); the as-printed layer keeps the printed form |
| printer's misprints | be → he where the sense needs it, a wrong verse number fixed from the page | with evidence; a reference whose verse is not the one quoted is corrected to it (check every quotation against its verse, italic ones too: Indwelling Sin had 12; genuine mistakes in a Classic are corrected, the editor, 2026-11-14) |
| & | → and | Indwelling Sin, Of Temptation (2026-11-09) |
| &c. | → etc. where the book sets `EXPAND_ETC` | per book |

A spelling review page lists the book's remaining old spellings with these defaults already standing
(modern American form taken; the author's own words, Latin, names and contractions kept); the editor
only overrides. Claude settles the unclear ones; nothing is left waiting on the editor by default.
A spelling proposed from a witness by alignment (Goold) becomes a default only when it is
spelling-shaped (the same letters bar a pattern: our/or, y/i, z/s, ick/ic, -ned, in/en, elided);
every other proposal is read in its passage first (Indwelling Sin, 2026-11-09: about 30 of 312
aligned proposals were different words).

**Kept as printed**

| | Example | Note |
| --- | --- | --- |
| period grammar | hath, doth, thou, thee, ye, unto, -eth, -est | every book but Simon Magus |
| pronouns for God | lowercase or capital as the book prints them; never add or remove a pronoun-capital rule | 2026-11-01 |
| italics | the print's italics (Scripture, emphasis, names, an italic preface's contrasts); a review finding that would drop them is not taken | 2026-11-01, Grace Abounding: "they meant something then" |
| "Catholic Church", "catholic" | as the author capitalizes them (the Modern decides by sense) | the editor, 2026-11-21, Domestical Duties: "keep the classic as Gouge has it" |
| words for people | the author's word, even a dated one | 2026-11-18, All of Grace |
| the author's own slips | as printed in both editions (Watson's "Corinthians" for the Macedonians); only printers' errors and wrong references are corrected | 2026-11-14 (see `MODERN-ENGLISH-RULES.md` §7b) |
| contractions | 'tis, 'twas | |
| Latin and other works' citations | Aug. de Civ. Dei l. 1, Socr. hist. Eccl. l. 1 | 2026-10-27 |
| margin labels | Doct., Answ., Use, Quest., Object., Reason. stay footnotes at their line, never run into the text; labels the print sets in the text (Watson's "Doct.") stay in the text | 2026-11-08, A Divine Cordial |
| Scripture wording | the author's, not forced to the KJV | |

**Wording, only where really needed** (each a decision, listed for the editor in one batch):
a word that now means something else or misleads ("let" = hinder), a construction that reads as a
mistake today, a word lost to the page. Look at Goold's reading first; take whichever reads
better and stays closer to the author. Where the base printing slips in sense and the author's
own earlier edition (or Goold) has the word that makes sense, take it, listed for the editor
(Indwelling Sin: Saviours or *Believers* → *Deliverers*, 2026-11-09). A change must not read as
non-modern ("I was tore"). Of Temptation's looser rule (whichever reads better in modern English,
2026-11-05) and Grace Abounding's (the author's last lifetime edition wins; passages it cut are kept
from the earlier one) stay those books'.

**Grammar modernization** (hath → has, thou → you, -eth → -s) is a per-book decision, off by
default. Simon Magus has it; ask before giving it to another book.

## 4. Typesetting

One house way for every book, so no book needs layout choices. Gathered from the books'
revision history (2026-11-08); colophon makes these the defaults.

**Follow the print's structure.** Its paragraph breaks stay (Gouge's "teacheth us, that" doctrine
paragraphs: the 1622 print sets the italic doctrine as a new paragraph, about 71 of them, kept,
2026-11-07); its numerals stay as printed labels (1., I., First), never regenerated.

**Numbered outlines** (points, sub-points, reasons), the outline marks layout (the editor's
choice, 2026-11-09, over indents, first-line steps, margin rules and styled ordinals):
- every level full width, no set-in columns; each numbered point opens with a mark naming its
  level, `1.` / `(1.)` / `[1.]` / `1st.` as Goold marked Owen, and a little space before it
  (6pt at the top level, 3pt, then 2pt); the top level's ordinal word in small capitals;
- the author's ordinal words ("First,") keep their words and get the mark in grey before them;
  printed figures the same at every depth (Watson's "1.") are restyled to the level's shape;
  a text that already prints distinct marks (Goold's) keeps them and gains the spacing;
- print: `#show: outline-marks` (`scripts/outline_marks.typ`); ebook: `OUTLINE_MARKS = True`;
  chapters/typ and the TEI keep the levels as `./fgb outline` sets them;
- the level comes from the numbering (I. › 1. › (1.) › [1] › a.), settled by sense where the
  numbering is ambiguous; a run-in series ("…: 1. The Word preached. 2. …") is split onto its
  own lines;
- a list sits one step in, under the point it belongs to, never left of it; half a line above and
  below;
- levels are assigned by `./fgb outline` (colophon), with a later edition's distinct marks
  (Goold's 1. (1.) [1.] 1st.) as evidence where one exists; only its "?" places are judged;
- a deep outline (three levels or more) also gets edition headings over its main parts, in the
  author's or the contents page's words (Divine Cordial, mock-up "B").

**Lists right the first time** (the editor, 2026-12-04: "not me having to go check them over and
over"; The Bruised Reed). Before any draft, Classic and Modern:
- every "?" from `./fgb outline` settled;
- each numbered sequence runs unbroken at its level: no gap, no double, no lone (1.); a point the
  print tucks into a margin note counts (in the Modern it comes into the body,
  `MODERN-ENGLISH-RULES.md` §9);
- points set after a `#linebreak` inside a paragraph indent like paragraph points, never flush
  left (PR #280: 163 such points in The Bruised Reed Modern);
- the pages with lists are rendered and looked at in print and EPUB.

**Braces:** with a closing term, read as a sentence; a small two-item brace runs into its
sentence; otherwise its branches are a list, with no bullets when the print has no numbers. A
genealogy or tree is a diagram, drawn in print, EPUB and reader alike.

**Margin matter:** labels (Doct., Answ., Use) and references are footnotes, placed after the
clause or name they gloss, not on a point's number; a note that only repeats the point's number
is dropped. (The Modern moves markers to the end of the sentence: `MODERN-ENGLISH-RULES.md` §9.)

**Chapter summaries** (Owen's arguments): inset, a size smaller, ragged right, a line's space
before the chapter's first paragraph (2026-11-09). A printed chapter
title (Watson): bold, centred under "Chapter N", never doubled with the printed "CHAP. II.".

**Running heads.** Every chapter has its `<short>` label or none does: labels pair with chapters
by position in the contents, so a lone or missing one shifts every head and contents line after
it (The Resurrection of the Dead, 23 heads, and The Bruised Reed, 16, both after signing,
2026-12-05). In a paperback of several works (A Surprising Work of God) the left head names the
work the page is in and the right head the chapter; where the chapter is the work's main text,
the right head says what the work is ("A Letter to Dr. Benjamin Colman"), in words from the
printing. Never a lower section heading in the head, never the same title on both pages of a
spread (the editor, 2026-12-05; `scripts/part_running_heads.typ`).

**Type size (print):** body text in Libertinus Serif at 10.5pt (the editor, 2026-11-23). Books
already set at 11pt stay as they are: Brooks's two, Christian Economy and the 1689 Confession.

**Trim (print):** 5.5x8.5; a large set of volumes 6x9, the Institutes first (the editor,
2026-11-23). Domestical Duties stays 5.5x8.5.

**Pages (print):** every footnote on its marker's page; no heading at a page's foot; no chapter
ending on 1–4 lines alone on its last page (a page holding only "Amen." is the fault: The Bruised
Reed, PR #287, 2026-12-05); no widow lines. `./fgb build` lists the first three as `page:` /
`lulu:` warnings; clear them before a draft goes to the editor (the `page-fit` skill).

**Sign-offs:** each part on its own line set right; a valediction that ends in the name in
capitals ("… Devotion. THOMAS WATSON.") sets the name a line of its own (`SIGNATURE_NAME_LINE`).

**Every output alike:** print, EPUB, reader and the site's Then & Now show every feature before
a book goes to the editor; a feature in print only is a defect, not a follow-up (2026-10-27:
Christian Economy v3 was signed with its genealogy trees drawn only in print, and the tag was
deleted). Every PDF build builds the EPUB with it (2026-10-28).

## 5. Proofread

The house routine for a book over about 15,000 words (`proof/`, measured on Sinners 2026-10-25,
ceiling set by the editor 2026-12-01): on the GPU, Qwen 4 (`qwen4:latest`, think on, its own small-word
prompt, a failed chunk asked again with thinking off; colophon 0.81.0, the editor 2026-12-12, card #269:
on The Young Man's Guide it found 25 real corrections in 55 minutes against qwen3.8:27b's 17 in 101)
flags small-word slips and the gap marker (also Qwen 4 since colophon 0.82.0: 8 of 9 planted slips in its
top 15% against qwen3.8:27b's 7, in 13 minutes against 25) scores every word; Claude settles every
flag against the base printing and its witnesses, then reads the top 15% of sentences by score and
one random 5% of the rest. The paragraphs Qwen cannot answer (long ones) are read in full, and
every reference's quotation is checked against its verse. No full read of the text or of the page
images without the editor's yes to a cost estimate (2026-12-01).

**OPEN: awaiting the editor** (card filed 2026-12-06): this section used to add "a second random 5%
as the confidence check before the editor's reading". The 2026-12-01 ceiling (top 15% + one 5%) is
later, but the 2026-12-04 refinement puts the ceilings on Modern work and lets a Classic's text
recovery spend what quality needs, so whether a Classic's proofread keeps the second 5% is the
editor's to say. Until then, a Classic over about 15,000 words gets the second 5%; a Modern does not.

**Pieces under about 15,000 words** (front matter, appendices, single sermons) get one Sonnet read
instead of the GPU pass; the coordinator settles its flags (the editor, 2026-12-06).

**Text recovery for a Classic** (gaps, collation, page images where the scan or OCR is poor, a
second witness) is not under the ceiling: spend what a quality text needs and report the cost
(the editor, 2026-12-04).

## 6. Front and back matter

- **Publisher page** (print) and **ebook front**: the printed edition (place and year),
  "spelling modernized", and the transcription used (e.g. EEBO-TCP A53712). Nothing more: no
  restored Greek, corrections, footnote placement, supplied pages, volume splits, gutter fills,
  reprints used, issue numbers or a "Modern English throughout" method line (the editor,
  2026-11-02, Gouge: "the rest is fluff"; again 2026-12-05, Edwards: "if people want that detail
  they can check the git repo"). Method lives in `RELEASE.toml`, the README and the TEI.
- The print's title page and contents are not reproduced; the edition makes its own.
- **Site data:** before a book's first release, `books/publishing.toml` gives its `year` (the date
  signed in the book itself, else its first printing: Keach 1681 from the recommendation, Calvin
  1559 from the Epistle) and a reader's `description` (the editor, 2026-11-29; the `site` gate).

**Covers** (method in the `cover-design` skill):
- every new book gets a proposal of one image from the author's own figures, with 2–3 low-resolution
  options in one round; no default verse-on-dark-ground; a short book may take a small framed
  picture (the editor, 2026-11-15); colour by ChatGPT, not Claude's own tint (2026-12-01);
- cover art stays clear of the spine fold, and spine type, rules and seal sit 1/8in inside each
  fold (Lulu's trim tolerance); fading the plate into the ground at the fold was rejected
  (2026-11-03, 2026-11-15);
- no transparency: Lulu flattens it into tiles that show a box. A cut-out plate goes through
  `plate:` (the two-pass opaque ground), `art:` takes only opaque images, colours mix with
  `color.mix`, never alpha; the built cover PDF has no `/SMask`, no `/ca` below 1, no transparency
  group (the editor, 2026-12-01). Simon Magus's released cover is left as it is (2026-11-15);
- the early church fathers share one design, `scripts/fathers_cover.typ`: the band's colour tells the group
  (D-135, 2026-12-28);
- a Modern English cover is the Classic's with the "MODERN ENGLISH" label and spine mark, and its
  back quotes the Modern wording of the same passage (the editor, 2026-11-29, Keach).

## 7. What still goes to the editor

Only these stop a book:

1. The base, when rule 1 leaves a real choice.
2. The batch of wording changes (rule 3).
3. Grammar modernization, if a book seems to want it.
4. The cover: the image (rule 6, one round of options) and its colour. (This stop used to name the
   colour alone; the image proposal is the editor's rule of 2026-11-15 and "colour by ChatGPT" of
   2026-12-01. **OPEN: awaiting the editor** on the exact shape of this stop: card filed 2026-12-06.)
5. Sign-off.

Everything else follows these rules. Latin readings are Claude's (rule 2), never the editor's. A
new question, once answered, becomes a rule here and an entry in `books/decisions.toml`.

## 8. Translated books

A book the author wrote in another language (Latin, Old Czech) and the press translates (the
editor, 2026-12-13, card #273, Wyclif *On Simony*; Hus *On Simony* follows the same pattern):

1. **The original-language text is the Classic**: our transcription of the base printing, checked
   against the scan under rules 1–2 (Latin readings are Claude's). It goes on the site, with a PDF
   download; it is not printed or listed on Lulu. It is signed like a Classic.
2. **Our English translation is the Modern**, under `MODERN-ENGLISH-RULES.md` (you⁺, house reference
   style), with `based_on` = the original-language version. Print, EPUB, reader and audio. Where a
   passage is obscure, the translation stays close and a note explains it. **Level and method (the
   editor, 2026-12-25, D-131):** Jerome on Malachi is the pattern for every new translation from Latin.
   - The English is as natural as the Berean Standard Bible, not as literal as the NASB.
   - Scripture is translated **as the author quotes it**, with the reference in a note; the BSB's
     words are used only where they say what his Latin says. (Wyclif and Hus *On Simony*, signed
     before this rule, quote the BSB and stay so.)
   - A word, tense or image the author builds on is kept, in the verse and in his comment alike.
   - A variant reading or a correction of the printed Latin is never followed without a note; plain
     misprints are corrected and listed.
   - **Which Latin (the editor, 2026-12-28, D-137, D-138):** where the *Monumenta Germaniae Historica*
     (MGH) has edited the work, or the Vienna edition of the Latin fathers (CSEL) has it in a volume in
     the public domain, that text comes before Migne's *Patrologia Latina* (PL). Migne is the text where
     neither has the work, and a witness beside them where one does.

   Method and examples: the `latin-translation` skill.
3. **The editors' notes of the base edition are kept** (the 1898 Wyclif side-notes, Novotný's notes
   to Hus), credited to them. **Our own notes start with `‡`** so the editor can review them apart.
4. **The site shows the original beside the English**, paragraph by paragraph, in place of Then &
   Now. The translation is made paragraph by paragraph, so the two line up. Until the colophon
   view exists, the two editions link to each other.
5. **Labels:** "Latin original" (or "Czech original") and "English translation", in place of
   "Classic" and "Modern English". The cover says "Translated from the Latin" (or Czech) in place
   of the Modern English mark.
6. **Witnesses:** an earlier translation or transcription is a cross-check, never the base. One in
   copyright is not consulted (McVeigh 1992 for Wyclif). The Simony Reading Room (Conley Owens) is
   used freely and credited in RELEASE.toml and the front matter (the editor, 2026-12-13).

**Church fathers and other ancient writers** (the editor, 2026-12-21, D-129) have three texts, because a
good old English translation usually exists and readers want it:

1. **The original** (Greek, Latin) from a critical edition in the public domain, on the site beside the English.
2. **The Classic is the best old translation, in the translator's own words** (Lightfoot 1891 for the
   Apostolic Fathers). It is corrected to its own print like any Classic and is not rebased on the critical text.
3. **The Modern is a new translation from the original**, not a revision of the Classic. Scripture is
   translated as the author quotes it, with the reference in a note.

The Didache is the approved pattern for level of English and for the number and style of notes. Method:
the `church-father` skill.
