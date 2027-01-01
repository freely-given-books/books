# Proofread report: Theses Sabbaticae (Shepard, 1650), Classic

Stage 3 (PROCESS.md), 2026-12-08/09.

## Recipe

- **A full read by Claude readers instead of the GPU pass.** This was the editor's choice on card #250
  (option 2, 2026-12-08: "Resume Shepard on Claude"). The GPU was down (NVML mismatch), and the
  book, at about 129,000 words in the reading text, is well over the 15k-word line for a Claude read.
  So every sentence was read once by a Claude reader. The sample reads of EDITION-RULES §5
  (top 15% and random 5%) do not apply to a full read.
- **Readers:** 15 Sonnet readers (claude-sonnet-5-5) worked in parallel. Each read one slice of
  `chapters/typ` in order, every sentence: the preface, Part I in 9 slices, Part II in 2, Part III
  in 2 and Part IV in 1, about 9k words each, cut on paragraph boundaries
  (`work/theses-sabbaticae/proof/slices.tsv`). They worked from one shared brief (`proof/BRIEF.md`)
  and checked suspicions against the TCP (`tcp-flat.txt`), `fgb find` and the 1853 *Works*.
  Their flags are in `proof/flags-01.tsv` .. `flags-15.tsv`.
- **Settling:** Opus (claude-opus-5-5) settled every flag in five settler agents, by one brief
  (`proof/SETTLE.md`). The evidence was weighed cheapest first:
  - the TCP;
  - the two independent OCRs of the 1650 film (Kraken, Tesseract);
  - the 1649 first printing's text layer, which decides a 1650 slip (EDITION-RULES §2);
  - the 1853 *Works* for sense;
  - the page images (`tools/look.py`) where these disagreed. The settlers opened 7 image
    places: 1650 film images 77, 104, 107, 204, 228, 285, 286 and 1649 image 51.
  
  The verdicts are in `proof/verdicts-01.tsv` .. `verdicts-15.tsv`, one per flag.
- **One class settled as a whole:** the readers found the machine's capital after a reference's
  stop where the print runs the sentence on in lowercase ("the first day of the week, Mark 16:9. Is
  the secondary cause"). So every word the machine capitalized where the print has lowercase was
  listed from the TEI: 776 words, 407 of them after a reference (`proof/stage3/caps.py`,
  `caps-n.tsv`). One Opus agent read each in its sentence (`caps-verdicts.tsv`):
  - 427 run on: lowercased, with the stop made a comma, or dropped before "and"/"with" joining
    further references;
  - 332 real new sentences kept;
  - 17 not in the edition (title pages, printed contents).
  
  The coordinator reviewed the doubtful rows.
- **Whole-book sweeps of the classes found in slices** (`stage2/stage3_sweep.py`):
  - "its" for "it's" by the word after it (e.g. "its evident" becomes "it's evident"; the
    possessives "its proper place" and "its going back" stay);
  - bare "tis" becomes "'tis";
  - "seventh days Sabbath" becomes "seventh-day Sabbath";
  - "week day(s)" becomes "weekday(s)", and "day light" becomes "daylight";
  - "Moses' time";
  - eight references left in the print's form, among them "Ezek 43. Ult." (now Ezek 43:27),
    "Acts 3 ult." (Acts 3:26) and "Exod 14, ult." (Exod 14:31).
- **Where the edits live:**
  - `work/theses-sabbaticae/stage2/stage3_edits.py`: the verdicts, written by
    `proof/stage3/gather.py`;
  - `stage3_caps.py`: the capitals, by `caps3.py` and `capsman.py`, made on the text after the
    verdicts;
  - `stage3_sweep.py`;
  - `source/spelling_book.py`: 73 entries, a stage-3 section;
  - `source/A59693.supplied.xml`: 11 TCP keying slips.
  
  `edits.py --late` applies the first three in order, and `stage2/rebuild.sh` rebuilds everything.
  One reference fix (Matt 28:1 for the print's "Mat. 18.1.") is made in `edits.py` EARLY, before
  refstyle. Made after refstyle, the number change split the word in the alignment ("Mat thew").

## Counts

763 flags (236 high, 265 medium, 262 low confidence). Verdicts:

| verdict | flags |
| --- | --- |
| fixed | 528 |
| capital after a reference's stop (to the caps pass) | 170 |
| kept | 60 |
| duplicate of another flag | 6 |
| to the editor (card) | 0 |

Fixes by kind, with examples:

| kind | fixes | examples |
| --- | --- | --- |
| printer's slip in the 1650 (print kept in the as-printed layer) | 117 | preface "the had of it by the holy menn" → "the head of it by the holy men"; "littele" → "little"; "spritualized"; "sell out" → "fell out"; "ben said" → "been said"; "scars" → "scarce" |
| old spelling left (most go to the whole-book table) | 97 | tels → tells, publick → public, soveraign → sovereign, noyse → noise, dye → die, leaudnesse → lewdness, wals → walls ("church walls"); "arrand hypocrite" → "arrant" (the table had errand) |
| reference | 78 | "Job 1:16" → John 1:16; "Matthew 18:1" → Matt 28:1; "Acts 10:7" → Acts 20:7; "Acts 2:43" → 2:42; "Deut 23:7, 10" → Deut 33:8, 10 (Levi's blessing); "Rom 3:5" → Rom 4:5; unrestyled "Hos. 9.5, 6, 7.", "6.19, 20", "#emph[Iam.] 2.10." |
| possessive | 60 | "the churches custom" → "the church's custom" (Part II; preface "the churches' custom", after "observed in the Christian churches"); "Ebionites' superstitious"; "Queen Mary's time"; "magistrate's work"; "patriarchs' example"; "Sabbath's ordinances" |
| apostrophe | 52 | "Its true indeed" → "It's true indeed"; "it's proper place" → "its proper place" |
| punctuation | 37 | closing parentheses restored; "God also, It being" → "it being"; "therein," → "therein." before point 3 (1649) |
| machine | 26 | then → than where the sense is comparison, and back to "then" where it means at that time ("had no types then to shadow out Christ"); "led ((as it were)"; "Peter martyr" → "Peter Martyr"; Latin endings the shared table cut ("sub ration entis" → "sub ratione entis", placere, petere, animae, parte) |
| other | 20 | "&" → "and"; "by the By revelations" → "by the by" |
| compound | 14 | "a seventh days Sabbath" → "a seventh-day Sabbath"; "What ever" → "Whatever" |
| Latin | 14 | "prepter" → "propter", "steri" → "fieri", "quo que" → "quoque" |
| TCP keying slip (supplement: the as-printed layer corrected too) | 11 | Part III Thesis 94 "was it not left the Sabbath should be profaned" → **lest** (1650 img 286: the long-s+t ligature; Kraken "lest"), the same at p. 71 and Part II p. 7; "liſt" (I list not to mention); "vers. 27" → 77 (Ps 119:77); "affectiions"; "I with" → "I wish"; "Perable" → Pemble; "slagellum" → flagellum; "yeelde" → "yeelds"; "saîd" |
| Typst / wording | 2 | "15:29.2. Upon" → "15:29. 2. Upon"; "doth Christ loose" → "lose" |

The caps pass made 427 more changes, and the sweeps 91.

**The items STATE.md carried into this stage:**
- the ambiguous possessives, settled by sense (above);
- "seventh days Sabbath" ×9: now "seventh-day Sabbath" throughout;
- "church wals" → "church walls" (spelling);
- "commmit": the print has three m's (Kraken and Tesseract both read "commmit", 1650 img 171),
  so the as-printed layer is right and the reading's "commit" stands;
- Thesis 94 "left" → "lest" (supplement).

## Checks after

- `./fgb check theses-sabbaticae`: [1]-[6] all True, OK.
- `refs.py --quotes`: 584 references, 0 missing, 0 weak quote matches
  (`work/theses-sabbaticae/proof/refs-quotes.txt`).
- Every word new to the reading text was matched against the edits that made it: none
  unexplained.
- The colophon v→u bug (card #253; loueth etc.): no hits in this book. The one "lieu" is "in lieu of".

## Cost

| | tokens |
| --- | --- |
| 15 Sonnet readers | about 1.65M |
| caps agent (Opus) | about 0.17M |
| 5 Opus settlers | about 0.77M |
| **all subagents** | **about 2.6M** |
| coordinator (Opus) | about 120 tool calls |

The editor approved about 1.5M, so this ran about 1.1M over. The settling was the overrun:
the readers flagged about 760 places, far more than a GPU pass gives, and each had to be settled.
