---
name: latin-translation
description: Translate a Latin work into modern English for the press, at the level and by the method the editor approved on Jerome's Commentary on Malachi. Use this whenever a Latin book, chapter or passage is to be translated by us (a church father, a medieval writer, a Reformer or Puritan who wrote in Latin), whenever such a translation is revised or checked for readability or faithfulness, and whenever the user asks for "the Jerome standard" or English "like the BSB, not the NASB". To correct an old English translation without making a new one, use translation-check; for Greek, see church-father.
---

# Translating from Latin

The editor, 2026-12-25 (D-131), on the second draft of Jerome on Malachi: "this should be the base for how we translate
upcoming works from Latin." **That draft is the pattern.** Before translating, read a chapter of it beside the Latin
(`work/jerome/malachi/en/2.txt`, or the PDF in `work/jerome/malachi/pdf/`).

## The balance

Like the **Berean Standard Bible**, not the more literal NASB: a reader who knows no Latin follows every sentence the first
time, and a reader who knows Latin finds every thought there, in the author's order, nothing added.

Two rules pull against each other. This is where the line falls:

| In his own prose: natural English | Where he builds on a word: keep the word |
|---|---|
| Latin idiom, word order and noun piles become plain sentences | in the verse he explains, and again in his comment on it |
| long sentences are divided | the tense, number, image or odd word that his argument needs |
| "sweat for you⁺ at a labor outside my course" → "toil for you⁺ at a task outside my plan" | "Will a man **nail** God?" stays strange; "rob" would ruin his explanation |
| "By the sons of Levi understand every priestly rank" → "The sons of Levi stand for every priestly rank" | "the man who **shall** do this": he then says the curse looks to the future |
| "He does not cut the error off from pardon" → "He leaves the sin room for pardon" | "strain them like gold" in the verse, so "cleansed and **strained**" in the comment, not "refined" |

**Read his explanation before settling the verse.** Most serious faults in the Jerome drafts came from not doing so.

### Signs of Latin showing through
- "according to what is written" → "as it is written"; "it is understood of" → "it refers to", "it applies to".
- "in the person of the Father" (*ex persona*) → "spoken by the Father".
- "This is so that…", "of whom it is said", "the lack of all things", a sentence that opens "And" for every *et*.
- Abstract nouns where English has a verb: "for dread of slavery" → "the dread … should have turned you⁺".

### What smoothing destroys (each happened in Jerome, each was caught by the second check)
- the order of events: *mari terrisque circuitis … genuere* is "after traveling over sea and land, fathered", not "traveled … to father";
- a purpose (*ut*) turned into a prediction; a reason (*ne*, *quia*) cut loose from what it explains;
- small words the argument rests on: *etiam* (also), *merito* (rightly), *nunc* (now), *et* joining two things;
- a word he repeats on purpose ("our labor … we labored … the labor of the road");
- a plural "you" lost when the sentence is turned round; two quoted versions of a verse mixed ("at once" / "suddenly");
- an explanation of ours slipped into his sentence. Put it in a note;
- a pronoun left without its noun when a sentence is divided ("cleansing as if **it** were silver");
- an English phrase whose everyday sense is another one: *simul vixisse* is "lived at the same time", not "lived together".

## Scripture

- Translate the verse **as he quotes it**, never the English Bible we remember. Paul in Jerome's Latin has "by one act of union
  with our father Isaac", not "by one man". Use the BSB's words where they say what his Latin says.
- Where he sets two or three versions side by side, keep every difference between them. If his comment later tells two words apart
  (*pubertatis* "early youth", *adolescentiæ* "youth"), the verse above must show the same two words.
- Reference in a note: `Rom 9:10–13`; `Compare …` for an echo. Modern English verse and psalm numbers; if he names a number that
  differs, say so once in the note.

## Text and notes

- The base is a public-domain edition, typed from its images (`foreign-text-transcription`). Plain misprints are corrected and listed.
- **Never follow a variant or a conjecture silently**, in the verse or in the comment. Say what the print has, what we read, and why.
  Keep a guess apart from a reading that some print or manuscript has: for the second give the work, volume and page; do not write that the author
  "may have written" something without a witness.
  A grammatical oddity that a familiar verse seems to explain away is still flagged.
- A translation in copyright is not opened, nor a machine translation on the web.
- Our notes start with `‡`: one to three short sentences, only where the reader would be lost or misled. They do not defend, correct or
  preach at the author. His views stay his, those we disagree with too.
- Greek and Hebrew words in plain letters without long marks (*diatheke*), with the meaning in the text or a note.
- Latin readings are Claude's to decide; English level, tone and policy are the editor's.

## Steps

1. **Latin** typed from the images and compared with a second reading.
2. **Translate** section by section, one Latin paragraph to one English paragraph; list the key terms as you go, one English word for each where the sense allows.
3. **Check against the Latin**: a fresh reader, `references/check-brief.md`. Every place where we depart from the print gets its note now, even one the checker marked "taste": in Jerome two were let pass, and an outside reader found both.
4. **English pass**, reading only the English: apply "The balance" above. Expect to touch well over half of the paragraphs.
5. **Check the changed paragraphs against the Latin again** (same brief, part B). Not optional: in Jerome this second check gave about 40 good corrections to 154 reworded paragraphs.
6. **Notes**: a sourced check of every `‡` note, and every reference read against the words beside it.
7. **Phrase matches**, if the page lights up partners: **only now**, when the English is settled. Matching before step 4 meant repairing about 800 matches in Jerome.
   `references/align-brief.md`; `scripts/align_check.py <folder> <chapter>` must end "problems: 0".
8. **Build** the preview and the PDF from the same files. If notes were added, correct the count the site expects. Look at the pages, and see that every
   footnote stands on its marker's page.
9. **The editor and one other reader** read it. An outside review is judged point by point against the Latin and the page image before anything is
   changed: in Jerome most of its points were right, and two corrections it proposed were declined with reasons.

A first book by a new author: translate one chapter, let the editor judge the level, then do the rest.
