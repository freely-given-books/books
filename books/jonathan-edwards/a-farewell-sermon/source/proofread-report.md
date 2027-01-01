# Proofread: A Farewell Sermon

2027-01-01. Base: Evans-TCP N05272 (Boston, 1751), with a scan of the same printing.

## How it was read

No GPU pass (the card was in use) and no separate Sonnet reader: the worker that made the edition
(Claude Opus 5.6) read it itself, so **this is not an independent read**. What was done:

- the TCP text read through once, whole;
- the sermon read again in the reading edition from its opening to the start of the closing advice
  (pp. 2-31); the closing advice (pp. 31-36) and the preface were read in the TCP or the machine
  pass only, then checked by pattern (stray capitals, unknown words, `&`);
- the TCP collated with two OCR readings of the 1751 scan: words (148 places, 28 near misses: all OCR
  noise) and punctuation (11 places where both readings agree against the TCP, 77 weaker ones);
- the doubtful places read on the page image (below); the pages were not read whole against the image;
- `refs.py --quotes`: 19 references, none missing, no weak quotation; `sweep.py`: 0 candidates.

## Corrected to the print (as-printed layer)

| p. | TCP | print |
| --- | --- | --- |
| 5 | People 'Tis | People. 'Tis |
| 21 | careful. Regard | careful Regard |
| 24 | 1 Cor. iv. 1• | 1 Cor. iv. 15. |

## Printer's slips corrected in the reading text (kept in the as-printed layer)

Seen on the page image: p. 21 "the Dispositions, we have exercised" (comma dropped); p. 23 "you have
have heard"; p. 26 "whither I have or no" (whether); p. 31 "earnesty" (earnestly); p. 32 "Let the
Contentions which has lately been ... the greatest of your Contention" (the s of the one belongs to the
other: contention ... contentions; the first half seen on the page); p. 14 "faithful Ministers. To those
who have been successful. Dan." (pointed as one sentence).
First taken from the transcription, since checked on the page: p. 21 "exceding", "Admision"; p. 22 "partiticularly"
(the OCR of the page reads the same); p. 27 and p. 34 "least" (lest); p. 28 "grevious".

## Kept as printed

"How often have I spoke"; "an happy people", "such an one"; "'em", "ben't", "mayn't"; "betrustment",
"slighty"; "GOD called me" (p. 19); "to-you-wards".

## Independent proofread (Sonnet 5.6, 2027-01-01)

The whole reading text was read; print pp. i-vii, 1-2 and 31-36 were compared word for word with the
page images, and every correction listed above was checked on its page and matches. No wrong word,
spelling or reference was found. Two faults, both corrected:

- He / Him for God and Christ, which the print capitalizes, had been lowered by the shared noun list
  (22 places). Two stay lowercase: the title page's "their relation to him" (Edwards) and "had
  acknowledged him as their spiritual father" (Paul).
- Preface, print p. v: the letter's date line stands on its own line, as printed.

Kept as printed: "vindicate and honor as such" (p. 21); "the sinners of Sodom" (p. 14).
