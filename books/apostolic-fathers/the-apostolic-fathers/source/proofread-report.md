# The Apostolic Fathers, Lightfoot's text: proofreading report

2026-12-27; all 22 files of `chapters/typ` (57,449 words, the introductions included). Outputs: `work/church-fathers/apostolic/proof/`.

| step | result |
| --- | --- |
| Word slips: Qwen 4 (`./fgb proof`), 519 passages; 15 asked again with thinking off, none unanswered | 16 flags: 1 corrected, 15 are Lightfoot's own words |
| Gap marker: Qwen 4 (`./fgb gapmark`); the top 15% of sentences read (154; seed 1227) | nothing to correct |
| Random 5% of the rest (seed 1227) and a second 5% (seed 4242), read | nothing to correct |
| Bible references with a quotation (`refs.py --quotes`): 5 | none missing, none weak |
| Spacing and stops (`sweep.py`) | 0 |

Every flag was settled on the scan of the 1891 edition (archive.org `apostolicfathers00lighuoft`), by its machine reading.

## Corrected

- Barnabas 19: "Thou *shall* not hesitate to give" → "shalt". 1891 has "shall", and so has the 1907 reprint: a printer's
  slip, for he writes "shalt" throughout, and in the same sentence in the Didache (4). The as-printed layer keeps "shall".

## Flagged, and right as they stand

| place | words | why |
| --- | --- | --- |
| 1 Clement 4 | If thou hast offered aright and hast not divided aright | 1891; Genesis 4:7 as the Greek Bible has it |
| 1 Clement 21 | if we walk not worthily of Him, and do those things | 1891; "not" governs both |
| 1 Clement 26 | and I will praise Thee; and; I went to rest | 1891; "and" joins two quotations |
| 1 Clement 31 | was led a willing sacrifice | 1891 |
| 1 Clement 44 | and for long time have borne | 1891 |
| 2 Clement 10 | For for this cause | 1891 |
| 2 Clement 15 | more ready to give than he that asketh to ask | 1891 |
| 2 Clement 17 | And Their worm shall not die | 1891; the capital opens the quotation |
| Ephesians 18 | of the seed of David but also of the Holy Ghost | 1891 |
| Trallians 5 | in bonds and can comprehend heavenly things | 1891 |
| To Polycarp 8 | her whole household and her children's | 1891 |
| Polycarp 11 | neither have heard thereof | 1891 |
| Martyrdom 12 | not only did it not drop in dismay | 1891; "it" is his countenance |
| Barnabas 4 | that we may be loved for that which is to come | 1891 |
| Barnabas 5 | who that He might show that He came not to call | 1891 |
