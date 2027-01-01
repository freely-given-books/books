# Proofread report: Questions about the Seventh-Day Sabbath (Bunyan, 1685), Classic

Stage 3 (PROCESS.md), 2026-12-08.

## Recipe

- About 23,800 words of reading text, above the ~15k line, so the house routine would be the GPU
  pass (Qwen + gap marker). The editor, 2026-12-08: "do bunyans book yourself, no need to wait on
  the GPU". So **no GPU pass, no seed**: instead two full Sonnet reads, one per half.
- Readers: Sonnet (`claude-sonnet-5-5`, effort high), in parallel, each reading every sentence of
  its files in order and writing its flags to a file:
  - (a) `to-the-reader.typ`, `question-1..4.typ` (~9,200 words): 55 flags,
    `work/seventh-day-sabbath/proof/sonnet-flags-a.tsv`, coverage note `sonnet-read-a.md`;
  - (b) `question-5.typ` (~14,600 words): 43 flags, `sonnet-flags-b.tsv`, `sonnet-read-b.md`.
  Both compared doubtful places with the TCP (`A30197.tcp.xml`) and Offor 1853.
- Settling: Opus (`claude-opus-5-5`) gave every flag a verdict. Suspected print or keying slips
  were read on the 1685 page images (`work/seventh-day-sabbath/scan-1685`, scan = TCP pb ordinal
  − 1 = printed page + 12; crops in `work/seventh-day-sabbath/proof/look/set1-4.png`, made by
  `proof/crops.py`), with Offor (`offor-1853-v2/`) for the sense. The two items already on card
  #248 were not reopened.
- Edits: `work/seventh-day-sabbath/stage2/edits.py` (the "STAGE 3" block in `LATE` and
  `LATE_WORDS`) and `source/A30197.supplied.xml` (4 TCP keying slips). Applied with
  `stage2/rebuild.sh`.
- Then `refs.py --quotes`, `sweep.py`, and the random 5% check read (EDITION-RULES §5; below).

## Counts

98 flags in all (55 + 43): **80 fixed, 15 kept, 3 to card #248** (one of those was already on it).

Fixes by kind, counted in places in the text (a flag may cover several places, so the column adds
up to more than 80):

| Kind | Places | Examples |
|---|---|---|
| Lost line-end hyphens | 13 | "Seventhday-Sabbath", "seventh-daysabbath", heading "Seventh day-Sabbath" → seventh-day-… |
| Capital after a reference stop where the print runs on (machine) | 12 | "Genesis 3:10. Compared with John 1:1. But" → "3:10, compared with John 1:1; but"; "Heb 4:4. Intends" → "intends"; "#emph[viz.] Made" → "made" |
| Sentence start lowercased after "(… .)" and its stop lost (machine + refstyle) | 10 | "(Neh 9:14) the first" → "(Neh 9:14). The first"; "(Lev 25) now" → "(Lev 25). Now" |
| Paragraph ending on a closing reference, stop lost | 7 | "(Gen 4:10)" → "(Gen 4:10)."; one unclosed "(1 Chr 21:26 … 2 Chr 3:1." closed |
| Printer's misprints (print checked on the page) | 11 | "be did also" → "he"; "so properly by called" → "be"; "the meaneth" → "he"; "be rose again" → "he"; "For it the church" → "if"; "manna was was not"; "to. God"; "that at. Rome"; "of-all"; "wonderful thing" → "things" (after "many") |
| TCP keying slips (supplement) | 4 | p. 43 "now he kept" → print "be"; p. 53 "sound" → "found"; p. 74 "it us has" → "as"; p. 142 "worship it not" → "is" |
| Wrong references, to the verse meant (Offor agreeing) | 6 | Matt 3:1 → Mal 3:1; Matt 12:9 → 12:8; Acts 7:31 → 7:38; John 2 → 20; Luke 14:15 → 14:5; "Esth 9:26.—32." → 26–32 |
| Reference runs missing ";" (refstyle regex) | 1 flag | Rev 2:1, 7; ch. 2:8, 11 ch. 2:12 …: the `LATE_WORDS` regex now uses a lookahead, so every break in a run gets its ";" (6 other runs fixed too) |
| Punctuation | 6 | "should: come and put by a better ministration this: out" → Offor's commas; "go beyond us here also." → "?"; "But why for that" → "But why? For that" (the print has a mark after "why") |
| Possessives | 10 | brother's, Israel's, Jews', Christians', Paul's, the Father's / Son's work, day's, world's |
| Capitals, spelling, consistency | 13 | "loueth" → "loveth" (the machine's u/v pass reversed TCP "loveth": a colophon `spelling.py` slip, worth a fix there); "I Would" (drop cap); "QUEST. 1." → "I."; "Judgment" ×2, "Privilege", "Meat-offerings", "Manna-day" lowercased; Turky → Turkey; suteth → suiteth; concreat → concreate; worshiped → worshipped (6 to 1); "Christian-sabbath" → "Christian Sabbath"; "first-day" → "first day" |

Kept (15), each with its reason:
- A9 "strengthening my doubt … and also prepareth": the print's syntax, the author's.
- A36 "Rom 3:7, 19": as printed. The verses exist, and Offor's "3:7-19" is his guess.
- A40 seventh-day-sabbath / -Sabbath: the print sets both (55 / 32 in the edition). That is the
  print's typography, left as printed.
- A42 "vers.": the house refstyle leaves it so in every book.
- A43 "as such!", A44 "Coloss." in the italic run, B31 "Was to be done away" (a capital
  opening the italic quotation), B26 "for" in the LO/IN series, B40 "Second, … Third,": all as printed.
- B12 "as if it bound by a law indeed", B15/B41 "even a been", "and a been": Bunyan's own wording
  ("a" = have, a spoken form of his day).
- B16 "of another day" ("of" = on, period usage). B17 "though its institution was set aside": as printed, Offor the same.
- B19 "Obj." roman before the italic objection: as printed. Setting it italic would join two
  italic runs.

To card #248 (comment of 2026-12-08, the edition as printed until answered): B33 "the service that
hath done for thee" (add "he"?), A16 "the apostles speaks" (apostle?), and, from the check read, the
paragraph ending "… to our God. But" before "Thirdly" (p. 80; the print sets it so). B36 "it will
said" was already item 1.

## Every flag

Flag numbers are the line numbers of `sonnet-flags-a.tsv` (A) and `sonnet-flags-b.tsv` (B). Fixed
places are in `edits.py`'s STAGE 3 block, in the same order as the kinds above.

| Flag | Verdict | Evidence |
|---|---|---|
| A1 | Fixed: he | print "be" (italic), scan 22 |
| A2 | Fixed: loveth | TCP "loveth"; the machine's spelling reading made it "loueth" |
| A3 | Fixed, TCP slip: be | print "now be kept?", scan 55 (supplement) |
| A4 | Fixed, TCP slip: found | print "found", scan 65 (supplement) |
| A5 | Fixed: I would | drop-cap residue |
| A6 | Fixed: Mal 3:1 | "Angel of God's covenant" = Mal 3:1; Offor |
| A7 | Fixed: Matt 12:8 | "Lord even of the sabbath day"; Offor |
| A8 | Fixed: if | the print is unclear at the gutter (scan 55); the sense and Offor |
| A9 | Kept | author's syntax |
| A10 | Fixed | stray colons, print; Offor's commas |
| A11 | Fixed: Acts 7:38 | "a church of God" = Acts 7:38, as Q. IV cites |
| A12-A15 | Fixed | possessives |
| A16 | Card #248 item 4 | |
| A17-A24 | Fixed | TCP lowercase after the reference |
| A25-A26 | Fixed | TCP "(… .) They / The" |
| A27-A30 | Fixed | final stop restored |
| A31 | Fixed: (Rom 2:10) | stray colon |
| A32-A33 | Fixed | heading: QUEST. I.; "of" |
| A34-A35 | Fixed: concreate | one spelling |
| A36 | Kept | above |
| A37-A38 | Fixed | capitals |
| A39 | Fixed: Christian Sabbath | as elsewhere in the book |
| A40 | Kept | above |
| A41 | Fixed: worshipped | |
| A42-A44 | Kept | above |
| A45 | Fixed: [Or of the Sabbath] He | TCP capitals |
| A46-A55 | Fixed | lost hyphens |
| B1-B2 | Fixed | TCP lowercase |
| B3 | Fixed: be called | print "by", scan 86 |
| B4 | Fixed, TCP slip: as | print "as has", scan 86 (supplement) |
| B5 | Fixed: John 20 | print "Joh. 2.", scan 88; Offor |
| B6 | Fixed: of all | print "of-all", scan 88 |
| B7-B8 | Fixed | consistency |
| B9 | Fixed | a speck on the film, scan 100 |
| B10 | Fixed | lost hyphens |
| B11 | Fixed: he meaneth | scan 121: a speck before "he", no t to be seen; Offor |
| B12 | Kept | above |
| B13 | Fixed | refstyle regex (lookahead) |
| B14 | Fixed: Luke 14:5 | the ass in the pit; Offor |
| B15 | Kept | above |
| B16-B17 | Kept | above |
| B18 | Fixed | possessives |
| B19 | Kept | above |
| B20 | Fixed | TCP "(Levit. 25.) Now" |
| B21-B22 | Fixed | Turkey; suiteth |
| B23 | Fixed: ? | a rhetorical question |
| B24-B25 | Fixed | parenthesis closed; stops |
| B26 | Kept | above |
| B27 | Fixed: he rose | print b/h unclear, scan 134; the sense; Offor |
| B28 | Fixed: comma | a stop mid-sentence |
| B29 | Fixed: things | print "thing", scan 135; "many great and wonderful" |
| B30 | Fixed: comma | |
| B31 | Kept | above |
| B32 | Fixed: 9:26–32 | a range |
| B33 | Card #248 item 3 | print, scan 140, lacks "he" |
| B34 | Fixed: But why? For | a mark after "why" in the print, scan 143 |
| B35 | Fixed: was not | doubled in the print, scan 143 |
| B36 | Already card #248 item 1 | |
| B37 | Fixed: to God | print "to.", scan 144 |
| B38-B39 | Fixed | case; stop |
| B40-B41 | Kept | above |
| B42 | Fixed: But | TCP capital |
| B43 | Fixed, TCP slip: is | print "is not?", scan 154 (supplement) |

## Random 5% check read (EDITION-RULES §5)

The readers read 100% of the text, so the GPU recipe's top-15% and first random 5% (both drawn
from the marker's scores) do not apply. The second random 5% (the confidence check before the
editor's reading, kept for a Classic while §5 is open) was read by Opus:
`work/seventh-day-sabbath/proof/sample.py`, seed 20261208, 23 paragraphs, 1,321 of 25,328 words
(5.2%), `proof/sample-5pct.txt`. It found 3 things the readers had missed:
- "#emph[A day! Say some," → "say" (the print's lowercase; the machine capitalized after "!").
- "You know Church-worship" → "church-worship".
- The paragraph ending "… to our God. But" (p. 80), sent to the card as item 5.

So 2 more fixes. About one miss per 450 words in a sample of 1,321 words, all of them small (case,
one paragraph break).

## Checks after the edits

- `./fgb check the-seventh-day-sabbath` (`work/seventh-day-sabbath/proof/check.txt`): [1]-[6]
  True, OK (1030 review decisions, 0 unresolved). Colophon is on the #130 branch locally, as in
  stage 2.
- `refs.py --quotes` (`proof/refs-quotes.txt`): 143 references, 0 missing, 0 weak quote matches.
- `sweep.py`: 2 "doubled" hits, "the first first day" (pp. 76, 86). Both are as printed and
  meant: the very first First day.
- `./fgb outline`: no "?".

## Cost

Two Sonnet readers (about 145k and 147k tokens, 20 and 25 tool calls) and one Opus settling
worker (about 75 tool calls).
