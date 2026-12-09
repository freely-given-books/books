# Proofread report: The Sabbath's Sanctification (Gouge, 1641), Classic

Stage 3 (PROCESS.md), 2026-12-08.

## Recipe

- Under 15k words (about 12,300 in the reading text), so one full read by Claude, no GPU pass
  (EDITION-RULES 5; memory "short texts: Claude proofread").
- Reader: Sonnet (claude-sonnet-5-5) read every sentence of `chapters/typ` in order (83 questions,
  six files) and wrote 30 flags (`work/sabbaths-sanctification/proof/sonnet-flags.tsv`, coverage
  note `sonnet-read.md`), besides `fgb find`, the TCP, `refs.py --quotes`, a one-time-word list and a
  doubled-word scan.
- Settling: Opus (claude-opus-5-5) checked each flag against the TCP (`A41671.tcp.xml`), the OCR of
  both filmings (`ocr-1641a/`, `ocr-1641b/`) and, where they could not settle it, the page images
  (`scan-1641/`, crops in `work/sabbaths-sanctification/proof/look/`). The six items already on the
  editor's wording card (#245) were not reopened.
- Edits: `work/sabbaths-sanctification/stage2/edits.py` ("STAGE 3" sections), `source/spelling_book.py`,
  `source/A41671.supplied.xml`; `stage2/rebuild.sh`, then `./fgb sync`.

## Counts

30 flags: **27 fixed, 3 kept, 0 to the card.** Two more fixes by rule seen while settling them
("ones self" → oneself; "Matt 22:29. & Jas 5:19" → "Matt 22:29 and Jas 5:19"). One of the fixes is
a TCP keying slip (now in the supplement, so the as-printed layer is right too).

## Every flag

| # | Where | Flag | Verdict | Evidence |
|---|---|---|---|---|
| 1 | Q. 11 | "which the souls soon pick up, Matt 13:4" | **Fixed**: TCP slip ſoules → foules (supplement), reading text "fowls" (`SPELLING` foules → fowls) | Scan 9, both filmings, filming b at 600 dpi: the first letter is heavily inked, a bar at x-height running into the o (an f; the long s of "seed" on the same line has none). Matt 13:4 "the fowls came and devoured them". Same kind of slip as stage 2's five. |
| 2 | Q. 49 | "begineth" | **Fixed**: beginneth | TCP and print "beginneth"; the machine's spelling pass dropped an n. |
| 3 | Q. 44 | "Rev 1:10. Can be applied" | **Fixed**: "Rev 1:10, can be applied" | TCP "Rev. 1. 10. can be applied": the print runs on; the capital is the machine's sentence case. |
| 4 | Q. 49 | "1 Sam 17:16. And 30. 17." | **Fixed**: "1 Sam 17:16 and 30:17." | TCP "1. Sam. 17. 16. and 30. 17."; lowercase in the print; second chapter in house style. |
| 5 | Q. 80 | "Isa 56:2, 4, 6. And 58. 13, 14." | **Fixed**: "Isa 56:2, 4, 6 and 58:13, 14." | TCP "Isa. 56. 2, 4, 6. and 58. 13, 14." |
| 6 | Q. 82 | "Read Daniel 9:7. And Neh 9:32, 33." | **Fixed**: "Read Daniel 9:7 and Nehemiah 9:32, 33." | TCP "Read Dan. 9. 7. and Neh. 9. 32, 33."; refstyle spells out both, as the sentence reads them. |
| 7 | Q. 82 | "Numbers 15:32. And 2 Chr 36:21." | **Fixed**: "Numbers 15:32 and 2 Chronicles 36:21." | TCP "Numb. 15. 32. and 2 Chron. 36. 21." |
| 8 | Q. 23 | "(Matt 9:13 And 12. 7.)" | **Fixed**: "(Matt 9:13 and 12:7)" | TCP "(Mat. 9. 13 and 12. 7.)" |
| 9 | Q. 8, 10, 18 | "& 14. 19, 28", "9:5. 6", "& 14. 1." | **Fixed**: "1 Cor 4:17; 11:20, 22; 14:19, 28", "Neh 8:6; 9:5, 6", "John 11:31; 14:1" | TCP "&amp; 14. 19, 28", "9. 5. 6." (a printer's stop for the comma), "&amp; 14. 1."; & between references as refstyle sets the first one (;). |
| 10 | Q. 48 | "(namely) on the next day, which was the Lord's day)" | **Fixed**: "(namely on the next day, which was the Lord's day)" | TCP and print "(name-ly) on the next day, which was the Lords day)": a printer's slip, the smallest mend (one ")" out). |
| 11 | Q. 44 note | "(Matt 17:1. & (Mark 9:2)" and "Luke (9. 28.)" | **Fixed**: "(Matt 17:1 and Mark 9:2)", "Luke (9:28)"; also "Matthew & Mark" → "Matthew and Mark" | TCP "(Mat. 17 1. &amp; (Mar. 9. 2.)": the print opens two and closes one. Italic run "six days after, Luke" kept (print italics). |
| 12 | Q. 46 | "what can hinder our full redemption and justification." | **Fixed**: "?" | A real question; print stop. Punctuation updated (EDITION-RULES 3). |
| 13 | Q. 39 | "taken for grant" | **Kept** | TCP and both filmings' OCR "for grant"; "take for grant" is good 17th-century idiom. |
| 14 | Q. 61, 63 | "barre" | **Fixed**: bar (`SPELLING` barre → bar) | Spelling. |
| 15 | Q. 63 | "trades-man" | **Fixed**: tradesman | Compounds; stage 2's entry was "Trades-man", which missed once nouns.py lowercased it. |
| 16 | Q. 52 | "Yea what is this but ... cords from them." | **Fixed**: "?" | Real question; print stop. |
| 17 | Q. 73 | "And who would not, who should not do ... to the honor of God." | **Fixed**: "?" | Real question; print stop. |
| 18 | Q. 76 | "Do not they ... deal worse ... which he had. 2 Sam 12:4." | **Fixed**: "which he had? 2 Sam 12:4." | Real question; print stop. |
| 19 | Q. 21, 22 | "lyeth" beside "lieth" | **Fixed**: lieth (`SPELLING` lyeth → lieth) | y/i spelling; the -eth kept. |
| 20 | Q. 24 | "church-Wardens" | **Fixed**: churchwardens | Stage 2's entry "Church-Wardens" missed after nouns.py lowercased the C. |
| 21 | Q. 9 | "By Whom are they performed?" | **Fixed**: "By whom" | Print capital mid-sentence (TCP "By Whom"); capitals rule. |
| 22 | Q. 11 | "#emph[Q.] What duties ..." | **Fixed**: the whole question italic | The print italicizes only "Q" here; every other question is italic whole, the edition's setting of the print's convention. |
| 23 | Q. 56 | "nor thy Son, nor thy daughter ... stranger Which is" | **Fixed**: "son", "which" | TCP "Sonne ... Daughter ... Which is With-": the print's capitals in the commandment; nouns.py lowercased only some. |
| 24 | Q. 57 | "borne after the flesh" and the italic run | **Fixed** in part: "born" (Gal 4:29); the italics kept | Spelling; the italic run as printed (keep print italics). |
| 25 | Q. 51 | "Fie on such ... conceits?" | **Fixed**: "!" | The 17th-century "?" for an exclamation; punctuation updated. |
| 26 | Q. 74 | "to be imitated; must needs be acceptable" | **Fixed**: comma | A stop between subject and verb; the smallest modern mark that keeps the pause after the long subject. |
| 27 | Q. 74 | "How much more to imitate God." | **Fixed**: "!" | Exclamation (as 25). |
| 28 | Q. 72 | "showeth that, they deny" | **Fixed**: comma out | Stray comma (TCP has it; punctuation updated). |
| 29 | Q. 72 | "a MEMENTO" | **Kept** | The print's capitals, its way of marking the word inside an italic question (elsewhere it sets it italic in roman text): typographic emphasis, kept as printed. |
| 30 | Q. 79 | "gripulous" | **Kept** | TCP and the OCR of both filmings read "gripulous" (Tesseract a: "anbigripulous", b: "asdgripulous"); a real 17th-century word of the gripple / griping family (covetous, grasping), left as printed as stage 2 already decided (`spelling_book.py` header). No word invented. |

## Checks after the edits

- `./fgb check the-sabbaths-sanctification`: [1]-[6] True, OK (1115 review decisions, 0 unresolved).
- `refs.py --quotes`: 220 references, 0 missing, 0 weak quote matches. `refstyle.py` (no write): nothing left to style.
- `./fgb build`: 46 pages, inside 0.5in; no `page:` or `lulu: WARNING` lines; cover built; epubcheck 0/0/0/0.
