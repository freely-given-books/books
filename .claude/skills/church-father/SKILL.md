---
name: church-father
description: Make an edition of an early church father (Apostolic Fathers, Athanasius, Justin, Augustine…) in three texts: the Greek or Latin of a public-domain critical edition, the best old English translation in its own words (the Classic), and our new translation into modern English made from the original (the Modern). Use this whenever a book by a church father or another ancient Christian writer is started, translated, checked, or drafted for the editor to read. For a Reformation author whose own Latin is the Classic (Wyclif, Hus) see EDITION-RULES.md §8 instead; for correcting an old translation without a new one, see translation-check.
---

# A church father: original, old translation, new translation

Settled by the editor on 2026-12-21 (D-129) and proved on the Didache, which the editor read and
approved the same day: "a good level", "footnotes are good". **The Didache is the pattern.** Read
`work/church-fathers/didache/modern.tsv` in full before writing a line of a new one.

| Text | What it is | Never |
|---|---|---|
| **Original** (Greek, Latin) | the text of a critical edition in the public domain, letter for letter | a modern critical text (Holmes, SC, later GCS): facts may be looked up there, wording not taken |
| **Classic** | the best old English translation, as its print has it | reworded, or "rebased" on the critical text: it stays the translator's own |
| **Modern** | our new translation, from the original | a revision of the Classic, or an echo of a translation in copyright |

## What is ready (work/church-fathers/)

- `SURVEY.md`: what exists for which father, and §8 where the sources are stored (S3; restore with `work/s3-log/fetch.sh`).
- `apostolic/MAP.tsv`: the seven books in order, with their pages in both prints and what to settle first.
- `apostolic/<book>/classic.draft.tsv`: made by `tools/prep.py`. **A draft, not a text**: see step 2. (`greek.draft.tsv` beside it is under a share-alike licence: do not open it.)
- `tools/build.py <folder>`: the three texts + `book.json` give the three-column page and the book page; it lists any section missing from one of the three.
- `tools/to_books.py`, `tools/fit.py`: how the finished volume went into this repository (`books/apostolic-fathers/the-apostolic-fathers`, the pattern), and its page fit.
- `references/check-brief.md` (in this skill): the independent checker's brief.

Format: one section a line, `chapter:section<TAB>text`; `0` = title or greeting. In `modern.tsv`, `#n<TAB>heading` starts a chapter, `{…}` is a note,
`@…@` a word of the original in italics, `⁺` marks a plural "you".

## Steps, one book at a time, shortest first

1. **Original.** Render the print's pages (Bihlmeyer 1924 for the Apostolic Fathers) and type every line afresh from the image: letters, accents, breathings, stops,
   the editor's brackets `[ ]` and `⟨ ⟩`, his section numbers. Keep what the print has, even odd accents, seen enlarged. No typed text as a start (licence, below).
2. **Classic.** Correct the draft to the print (Lightfoot 1891). CCEL's text has American spelling, no italics and some slips; the print's spelling, capitals, stops and italics come back
   (`*…*`). A pencil mark on one copy is not print: check a second copy.
3. **Modern.** Translate from the original, section by section, with the apparatus open. Rules below.
4. **Compare** with the Classic and one more public-domain translation (Lake) for sense only. Where they differ from ours in meaning, decide from the original, and say why in STATE.md.
5. **Independent check**: a fresh Opus reader with `references/check-brief.md`, at most 5 images a step. Apply every "sure" finding and each "likely" one you agree with; record those you refuse.
6. **Build**, look at the page at phone and desk width and at the PDF, copy both to Nextcloud `drafts/<book>/`, refresh STATE.md.
7. **Before release** (not before the editor reads): the sourced fact check of every `‡` note (OK / FIX / TRIM / CUT), as for all our notes.

Cost measured: about 330,000 tokens for 2,200 words of Greek, half of it the independent check. Agree a ceiling with the editor before a run; stop at it.

**No introductions or other prose of our own** (the editor, 2026-12-27: "For historical works I'd rather not write beyond what is written"): the translation, short chapter
headings and footnotes only. A good public-domain introduction may be offered to the editor and is printed under its author's name (Lightfoot's, 1891, in the Apostolic Fathers).

## The new translation

**From Latin** (Jerome, Augustine, Tertullian…): the `latin-translation` skill is the standard, and Jerome on Malachi the pattern (D-131). From Greek: the Didache,
with the rules below. The level is the same for both: natural English like the Berean Standard Bible, not the more literal NASB.

- **Level** (approved): plain, warm, modern American English that a church member reads aloud without stumbling, with the author's force and order of thought kept. Sentences may be
  divided, never thinned. "Whatever happens to you, accept it as good, knowing that nothing takes place apart from God."
- `MODERN-ENGLISH-RULES.md` applies (you⁺ on every plural, modern references, capitals), **except the wording of Scripture**: these writers quote the Greek Old Testament, or from memory. Translate *their* words;
  put the reference in a note (`Matt 5:44–47`; `Compare …` when it is an echo). Do not put the BSB in their mouths.
- **One word of theirs, one word of ours** where the sense allows (into the name / in the name; Gentiles / nations). Keep a short word list in STATE.md and use it across the volume.
- Small words carry the argument: `γάρ`, `οὖν`, `δέ` are not dropped. In the trial a lost "for" was one of two sure faults; the other was an adjective tied to the wrong noun.
- Hold the author's own terms where the church later narrowed them ("thanksgiving", "bishops and deacons"), and explain in a note. Do not settle a later dispute in the translation:
  if the Greek allows two readings (`παῖς` servant / child; "a son of God" / "the Son of God"), choose one, and give the other in a note.
- **Headings** are ours: one short plain phrase a chapter.

## Notes (approved amount: 65 in the Didache, 38 of them references only)

- Our own start with `‡`. One to three short sentences, plain words, no names of scholars unless it matters.
- Write one where: the Greek is truly unclear; the manuscripts differ in a way that changes the English; a word is literal and lost in ours ("living water"); a reader would misread a custom.
- Say which witness has what ("The Greek manuscript has … The old Latin has …"), from the apparatus on the page. Claims from memory (dates, authorship, "the ending is lost") stay out until they have a source.
- Do not preach, defend or correct the author in a note.

## Before publishing (open, for the editor)

- **Licence of the original** (decided by the editor, 2026-12-27): our texts are CC0, so the Greek or Latin is typed afresh from the page images of a public-domain print. Never start from, open or correct a typed text under a share-alike or CC BY licence (First1KGreek). If only such a text exists, the book is put aside.
- Where the three texts stand on the site: the view Calvin's *Institutes* has (English with the original columns).
