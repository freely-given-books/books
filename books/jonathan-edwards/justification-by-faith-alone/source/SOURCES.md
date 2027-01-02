# Sources: Discourses on Various Important Subjects (Edwards, 1738)

| Role | Source | File |
| --- | --- | --- |
| **Base text** | Evans-TCP N03467: *Discourses on Various Important Subjects, Nearly concerning the great Affair of the Soul's Eternal Salvation* (Boston: printed and sold by S. Kneeland and T. Green, 1738; Evans 4239), the first printing. CC0. | `N03467.tcp.xml` (untouched) |
| Corrections to the transcription | 640 words and points it misread, left out or doubled. The whole text was compared with an independent machine reading of the same printing (another copy), and the differences judged on the page. Where that copy only failed to print a letter, the transcription stands. | `N03467.supplied.xml` |
| The illegible places | Every gap of the title page, preface and five discourses (437), each looked for on the 1738 page: 402 confirmed, 15 corrected, 9 settled that had been open, 10 not legible there either (the later printings stand), 1 open (p. 48, "those" or "these"). | `gap_fixes.py` |
| Scan of the base printing | Google Books `RdthAAAAcAAJ` (British Library copy), 600 dpi, black and white. A second copy, not the one behind the transcription. Title page PDF p. 6, preface from p. 8, errata p. 13, discourses at printed page + 13 (to p. 299). All pages there, no text lost in the gutter; letters that did not print on some pages (most on pp. 63-69, 103, 164-166), the other side showing through on pp. 233 and 281-286. | work folder, `scan-1738-google/source/1738.pdf` |
| W, later printing, I, III-V | *Works*, vol. 7 (Worcester, 1808), archive.org `worksofpresident07edwa`. Keeps the wording of 1738, with its errata applied. | `scan-1808-worcester-07/` |
| S, later printing, all five | *Sermons on Various Important Subjects* (London, 1795), archive.org `sermonsonvarious00edwa`. Keeps the wording of 1738. | `scan-1795-london/` |
| J, J97, discourse IV | *The Justice of God in the Damnation of Sinners*, 1773, archive.org `bim_eighteenth-century_the-justice-of-god-in-th_edwards-jonathan_1773` (OCR text); and 1797, Evans-TCP N37435. Both keep the wording of 1738. | `scan-1773-justice/`, `sources/N37435.xml` |
| R67, discourse III | *Ruth's Resolution*, 1767, Evans-TCP N06770. Keeps the wording of 1738. | `sources/N06770.xml` |
| L, later printing, all five | *Works*, ed. Williams and Parsons, vol. 6 (Leeds, 1806), archive.org `worksofpresident61edwa` (OCR text). A revised text. | `scan-1806-leeds-06/` |
| D, later printing, all five | *Works*, ed. Dwight, vol. 5 (New York, 1830), archive.org `worksofpresidents05edwa`. The same revised text as Leeds. | `scan-1830-dwight-05/` |
| Modern copies | sermonindex.net has each discourse as a sermon page (Justification only in part). Mostly the wording of D; not a separate witness. Nothing of the book was found on Monergism by search; its pages could not be opened. | `sources/modern/` |

The work folder is `/data/fgbooks/work/five-discourses/`; each scan folder has a README.

**What is not part of this book.** The same transcription goes on, as a second text, with *A Faithful Narrative
of the Surprising Work of God* (its own title page and prefaces, gaps 437-598). The press has published it from
its 1738 printing in *A Surprising Work of God*.

**Why D and L are weak witnesses.** Leeds and Dwight leave out clauses and change words ("who" for "that", "are not"
for "be not"). Where they differ from W, S, J, J97 or R67, the second group is followed.

**The errata.** The print has an errata list (29 corrections, p. vi) and a note moving two paragraphs of p. 81 to follow
one on p. 78. The scanned copy has the text as first printed: in 28 of the 29 places the wrong word stands. Only
p. 34 l. 18 already reads "Administration" (with specks after the n). On p. 225 somebody wrote "was" in the margin by hand.
The transcription, at ten of these places, has the corrected word (pp. 21, 34, 46, 63, 68, 91, 98, 133, 216, 262), and at
six more a gap where the scanned copy plainly shows the word the list deletes or changes (pp. 105, 115, 119, 132, 205, 253).
So the copy behind the transcription was very probably corrected by hand from the list; that copy itself was not seen.
For the as-printed layer the first readings are, from the scanned copy: p. 20 "that Persons should" (transcription: "that
Person"), p. 21 "in-/nite", p. 46 "preceeding", p. 63 "acted in them", p. 68 "Natures", p. 91 "other Grace", p. 98 "this
second Part", p. 133 no "&" before "actually", p. 216 "when God calls", p. 262 "at this same Time".
The two paragraphs stand at the foot of p. 81 and run on to p. 82 ("... the Thing that was to be proved."); the paragraph
on David they belong after is the second of p. 78 ("And that it is so ... as depending on it.").

**Titles of God and of Christ:** the print gives every noun a capital. The edition lowers the common nouns and keeps the capital where a title
names God or Christ himself, as in *Some Thoughts*. "Spirit" has a capital only for the Holy Spirit ("a forgiving spirit", "the body without
the spirit"). The print's capital He, Him and Thou inside a sentence stay.

**Corrections** of the print, its own list and the others: `errata.md`.

The second copy is scanned in pure black and white, and faint stops drop out of it. Where the transcription has a stop that this
scan does not show, or only half shows (a semicolon as a comma), the transcription stands, unless the stop is plainly wrong there
(2027-01-01; the list is SKIP in work/five-discourses/mkfix.py).
