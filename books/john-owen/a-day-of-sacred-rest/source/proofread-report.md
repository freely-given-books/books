# Proofread report: A Day of Sacred Rest (Owen, 1671), Classic, stage 3

2026-12-09. A **full close read by Claude readers** instead of the GPU pass (the editor,
2026-12-08: "load some of the extra GPU work onto your own self for Owen"). The method follows
Shepard's *Theses Sabbaticae* (`work/theses-sabbaticae/proof/`). Work files are in
`work/day-of-sacred-rest/proof/`.

## Recipe

1. **Slices** (`proof/slice.py`, written to `slices.tsv`): the reading text `chapters/typ` was cut on
   paragraph boundaries into 12 slices of about 6-12k words. To the Reader went with Exercitation I;
   Exercitation II has 2 slices, III has 4, IV has 1, V has 2 and VI has 2.
2. **Readers**: 12 Sonnet readers worked from one brief (`proof/BRIEF.md`). Each read every sentence
   of its slice against the TCP (`tcp-flat.txt`), `./fgb find` and Goold vol. 19 (1854), and flagged
   only real errors (no style suggestions). Greek and Hebrew were not read, because card #254 is
   open. Output: `flags-NN.tsv`.
3. **Settlers**: 3 Opus settlers took four flag files each (`proof/SETTLE.md`). They used the TCP, the
   two OCRs of the 1671 film (Tesseract and Kraken), the second edition (1671) and Goold first. They
   opened page images only where those disagreed: 15 film images and 1 Goold page. Output:
   `verdicts-NN.tsv`, with a verdict for every flag.
4. **Capitals pass**: one Opus settler went through every word the machine had capitalized over a
   lowercase print after a stop (213 of them, from the TEI: `proof/caps/caps-n.tsv` and
   `caps-verdicts.tsv`). It found 188 run-ons, 14 real sentence starts kept and 11 not in the
   reading text. The readers' 48 flags of this kind ("Exod 16. Where" → "Exod 16, where") were left
   to this pass.
5. **Applying the verdicts**:
   - `proof/gather.py` writes the verdicts into `stage2/stage3_edits.py`, which holds three lists:
     EARLY3 (reference numbers, set before refstyle so the restyle follows them), LATE3 and CAPS3.
   - The coordinator's own edits are in `stage2/stage3_hand.py`.
   - Fixes to the TCP's keying are in `A53694.supplied.xml` (14 new).
   - Whole-book sweeps are in `stage2/stage3_sweep.py`.
   - `stage2/edits.py` applies all of these, and `stage2/rebuild.sh` rebuilds from the sources.
   - `proof/skip.txt` lists the verdict lines that were replaced by hand, with the reason for each.

## Models and cost

| Pass | Model | Agents | Tokens |
|---|---|---|---|
| Readers | Sonnet | 12 | 1.29M (101-124k each) |
| Flag settlers | Opus | 3 | 0.36M (116-122k each) |
| Capitals pass | Opus | 1 | 0.10M |
| Coordinator | Opus | 1 | ~150k context, ~105 tool calls |

Subagents used **about 1.75M tokens**, against an estimate of ~2M. Shepard's read cost 2.6M.

## Counts

**183 flags** (high 71, medium 60, low 51, 1 unmarked), 189 verdict lines (a few flags need two
actions):

| Verdict | Lines |
|---|---|
| fix | 127 (88 late edits, 4 early reference edits, 19 spellings, 14 TCP supplement fixes, 2 handled by the coordinator) |
| caps (to the capitals pass) | 48 |
| keep | 13 |
| card | 1 (settled without a card: see below) |

**The fixes, by kind:**

| Kind | Count | Examples |
|---|---|---|
| Printer's slip | 35 | *Attentive redder* → *reader*; *Toke* → *Yoke*; "as be was" → "as he was"; Saorifices, sussiceth, "the the", "he he", Natitions; "unto-them" |
| TCP keying (supplement) | 14 | sixeth → fixeth (p. 68); scptimi → septimi; resined → refined (p. 419); west → Rest (p. 376); our → over (p. 358); "Relation and" (the catchword keyed into the text, p. 217); "Heb. 12. 28, 2. 9" → 29 (p. 442) |
| Spelling (old forms left) | 22 | whereever, stedfast, vertually, offendor, digg, tyeth, *Chaldaeáns* → *Chaldeans*, "turned of" → "turned off" |
| Reference | 13 | Josh 2:7 → 23:7; Ps 91 → 95; Rom 8:5 → 8:3; 1 Cor 3:3, 6 → 2 Cor; the print's "Chap. 51. 15, 16" restyled |
| Punctuation | 12 | stray "▪" (2); "Abarbinel. Both" → "Abarbinel, both"; missing stops at the end of a point |
| Capital | 12 | 8 argument items in Exercitation III printed with a capital; "from Labor" |
| Latin | 8 | guam → quam; nunne → nonne; clocata → elocata; Moralc → Morale; viterra → vi terra |
| Possessive | 7 | adversaries' principles; the land's resting; *Gentiles'* practice; Jews' Passover |
| Machine | 3 | "than that" → "then that" (meaning at that time); "Just and unjust"; *Coloss* → *Colosse* |
| Compound | 1 | "re enforcement" → reinforcement |

**Capitals pass**: 149 edits cover the 188 run-ons. Examples: "Gen 29:27, a week"; "Exod 20, which I
desire"; *Emendat. Tempor.* "lib. 3"; *Hom.* "in Matth."; "*p.* 64, who will". A real sentence start
keeps its capital, for example after "?" or after a verse set as a block.

**Whole-book sweeps** (`stage3_sweep.py`; 40 word sweeps and 58 other edits):
- Old spellings the readers found, carried through the whole book:
  - humane → human (11; every one means human);
  - lye/lyeth → lie/lieth;
  - dye → die;
  - whilest → whilst;
  - "questioneth whither" → whether (the other three "whither" mean to where, so they stay);
  - Obedidience → obedience (twice: the print's "Obedi-|dience" over a line break).
  This follows the spelling tables of Bunyan and Sibbes.
- Refstyle skips the italic "#emph[Chap.] N. M" after a reference, so about 17 were left in the
  print's form. They are now set as refstyle sets the plain ones: "Chapter 35:2" after a stop,
  "ch. 13:15" elsewhere.
- Nouns whose spelling the spelling pass had changed kept the print's capital: Judgment(s) 31,
  Labor 7, Favor, Endeavors, Neighbor. They are lowercased in mid-sentence, as nouns.py does for
  every other noun. Savior stays capitalized.

**Kept by rule**: "oeconomy" (13; colophon keeps it on purpose), "Catholic" (the Classic keeps the
author's capitals), the author's own grammar ("any whoever", "Trees, of Life"), and the Greek and
Hebrew on card #254.

## Items carried from stage 2

- **Exercitation III §58**: the print runs on, "I shall here only briefly speak unto it. And (1.) It
  is known". Stage 2's split had left "… speak unto it. And" hanging at the end of a paragraph. The
  split is withdrawn, so (1.) is run in as printed, and the (2.) and (3.) paragraphs follow it, as
  in the print. The outline override moved from (1.) to (2.); `./fgb outline` has 0 open questions.
- **Exercitation VI §15**: the run-in series is printed "(1)(1)(2)(3)(2ly,)" (TCP and film), with an
  inner (1). Kept as printed.
- **The reference to Hebrews in Exercitation II** (1671 "Hebrews, Chap. 4, 5, 6."): settler A
  proposed a card. It was settled without one, because the early prints decide: the second edition
  prints "Chap. 4. 5, 6", so the reading text is "Hebrews, ch. 4:5, 6". Goold's "iv. 3, 4" is an
  editor's correction and is not followed.

## Checks after applying

- `./fgb check a-day-of-sacred-rest`: all six steps pass.
- `./fgb outline`: 99 numbered paragraphs, 0 open questions. `stage2/numbering.py`: sections and
  arguments unbroken in every Exercitation.
- `refs.py --quotes`: 234 references, 0 missing, 0 weak quote matches.
- `./fgb build`: 285 pages, epubcheck 0/0/0. The line `lulu: WARNING a footnote is broken over to
  page 179` is the known false alarm: Exercitation IV's inset argument runs over a page, and the
  book has no footnotes.
