# Of Communion with God (1657): proofreading report

2026-12-29; all 25 files of `chapters/typ` (about 139,000 words with the notes). Outputs: `work/communion-with-god/proof/`.
The passes ran on the text as it stood before the word comparison with Goold was finished, so many flags were already
corrected when they were settled; every flag and every sentence read was held against the text as it stands now.

| step | result |
| --- | --- |
| Word slips: Qwen 4 (`proof`), 1,498 passages; 16 asked again with thinking off, none unanswered | 129 flags: 54 already corrected, 10 corrected now, 65 left (Owen's own words, or already right) |
| Gap marker: Qwen 4 (`gapmark`), 63 files; the top 15% of sentences read (363, 20,917 words; seed 1657) | with the samples below: 14 further places corrected |
| Random 5% of the rest (454 sentences, seed 1657) and a second 5% (seed 1700), read | counted above |
| References | compared one by one with Goold's before the proofread (`refcmp2.py`); the wrong or garbled ones below were found in the reading. The check of quotations against their verses (`refs.py --quotes`) finds nothing to test: Owen's quotations are in italics, not in quotation marks |

Doubtful words were looked at on the 1657 page images (printed page n = image n + 4), with the TCP and Goold beside.

## Corrected

Misread by the transcription (recorded in `A53713.supplied.xml`): p. 283 "That *is* be part" → "it"; p. 301 "how *wo* hold" → "we".

The rest are slips of the 1657 print, corrected in the reading text only (the as-printed layer keeps them), except the
"Isa." of p. 29, which is the margin's reference taken into the line by the transcription:

| place | was | now |
| --- | --- | --- |
| Part I ch. 2 | acts 7. 59, 60 | Acts 7:59, 60 |
| Part I ch. 3 | he hides Isa. His face | he hides his face |
| Part I ch. 3 | do at clearly proceed | do as clearly proceed |
| Part I ch. 4 | whether be loves me | whether he loves me |
| Part II ch. 2 | Rom 1:3, 9, 5 | Rom 1:3; 9:5 |
| Part II ch. 3, digression 2 | enlightened John 15 | John 1:9 (so Goold) |
| Part II ch. 3, digression 2 | lopping off the top, flowers | the top flowers |
| Part II ch. 4 | the latin | the Latin |
| Part II ch. 5 | was he made a flesh | made flesh |
| Part II ch. 5 | any thing all things | any thing, all things |
| Part II ch. 5 | startled by it & lead | & led |
| Part II ch. 6 | the 'types | the types |
| Part II ch. 6 | 1 Pet 1:18, F 19 | 1 Pet 1:18, 19 |
| Part II ch. 10 | acts 15. 10; acts 17. 26 | Acts 15:10; Acts 17:26 |
| Part III ch. 1 | the first thing considerable is our communion | in our communion |
| Part III ch. 1 | come to us visit us | come to us, visit us |
| Part III ch. 3 | how it may, be said | how it may be said |
| Part III ch. 3 | John 2:22, and 27 | 1 John 2:20, and 27 (so Goold) |
| Part III ch. 4 | acts 9, 31 | Acts 9:31 |
| Part III ch. 6 | poor, souls | poor souls |
| Part III ch. 8 | worships, him serves him | worships him, serves him |

## Flagged, and left as Owen has them

Goold has the same words in most of these.

| place | words | why |
| --- | --- | --- |
| Part I ch. 3 | Aversation | a word of the time |
| Part II ch. 1 | raised by a sense of Christ's prayeth for | "Christ's" is Christ's love; the soul "prayeth for" two things |
| Part II ch. 3, digression 1 | towards his; the hearts of his (and often) | "his" = his people |
| Part II ch. 3, digression 1 | assumens que | one word in Goold; the transcription's markup divides it |
| Part II ch. 3, digression 2 | make his justice not a property | Goold "makes"; the sense is plain |
| Part II ch. 3, digression 2 | that fountain threat | the threat that is the fountain of the others |
| Part II ch. 3, digression 2 | whereby we are come short | the guilt is what we come short by |
| Part II ch. 5 | when they can want them, they shall not want relief | when they can do without it |
| Part II ch. 5 | that sin unto temptations whereunto | so Goold |
| Part II ch. 8 | are not all fruits of holiness | the question begun again |
| Part II ch. 8 | he … is not able to contain itself | the soul; Goold "himself" |
| Part II ch. 9 | take them much soap | Jer 2:22, turned to the third person |
| Part II ch. 10 | calls a being heir | so Goold |
| Part III ch. 5 | to pray for of the Father | to pray for, from the Father |
| Part III ch. 8 | the work of his delegation | the Spirit's, beside the Son's mediation |
| To the Reader | my first debt, it come at length | Goold "is come" |

The other flags ask for a modern article, relative or auxiliary ("there is none despise", "have I chose"), or are of the same kind.
