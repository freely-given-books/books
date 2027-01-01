# Brief for the page readers of the Boston 1738 Faithful Narrative

Text: Jonathan Edwards, A Faithful Narrative of the Surprising Work of God ... In a Letter to the Rev. Dr. Benjamin Colman of Boston ... Published with a large Preface by Dr. Watts and Dr. Guyse of London: to which a shorter is added by some of the Reverend Ministers of Boston. Together with an Attestation from some of the Reverend Ministers of Hampshire. The Third Edition. Boston, N.E. Printed and sold by S. Kneeland and T. Green, over against the Prison in Queen-street, 1738.

You are reading the printed page itself and writing the text down as printed. This becomes the as-printed base text of a book; every letter, word and mark of punctuation must be what the page prints. Quality matters more than speed. Nobody reads behind you except a later OCR collation, which will catch slips, so do not guess: mark what you cannot read.

## The scan
/home/courtney/Projects/fgbooks/work/surprising-work/faithful-narrative/boston-1738/source/boston-1738.pdf (97 pages; each PDF page is one printed page with a strip of the neighbouring page at the right edge from the gutter: ignore that strip). Render one page like this (one plain command per Bash call, absolute paths):
  pdftoppm -f N -l N -r 150 -png /home/courtney/Projects/fgbooks/work/surprising-work/faithful-narrative/boston-1738/source/boston-1738.pdf /home/courtney/Projects/fgbooks/work/surprising-work/faithful-narrative/read/img/b
(creates img/b-NN.png; 150 dpi is about 1000 px wide, enough for most lines). For a hard word, render that page at higher dpi and crop: pdftoppm -r 300 -x X -y Y -W W -H H ... then Read the crop. Delete nothing in img/ (it is scratch; keep it small by not rendering twice).
The bundle's 300 dpi renders may exist in /home/courtney/Projects/fgbooks/work/surprising-work/faithful-narrative/boston-1738/pages/NNNNNN.png (one per PDF page, NNNNNN = page number, being built up; use if present) and Tesseract's rough draft in boston-1738/tesseract/pages/NNNNNN.txt (when present). A draft is only a help to speed you up; the image decides. Another, independent witness, a different printing (London 1737, with a different wording in places), is NOT to be used by you.

## How to write (as printed)
- Spelling, capitals, punctuation, abbreviations ("tho'", "'em", "&c.", "Revd") exactly as printed. Long s is plain s. Ligatures are plain letters. The print's capitalised nouns stay. "ct" ligature = ct. A drop capital and the small capitals after it: write them as capitals as printed (e.g. "THE friendly Correspondence").
- Italics: wrap italic words or runs in *asterisks*, e.g. *Spirit* of the *Lord*. Roman words inside an italic passage get no asterisks (the print reverses). Look at every line for slanted type: this print italicises many words (names, emphasised words, scripture, doctrine terms). Capitals/small capitals as printed.
- Line-end hyphens: join the word ("con-version" at a line end = "conversion"); real hyphens stay ("New-England", "Hamp-shire" is a line-end break, so "Hampshire").
- Paragraphs: a blank line between paragraphs (a new paragraph has an indented first line). Never break at line ends. The first line of text after a heading follows the heading.
- Page breaks: put `[[pb N]]` at the start of each page's text where N is the printed page number in the Roman or Arabic form the page carries (e.g. `[[pb iii]]`, `[[pb 12]]`); if the page has no number but is in a sequence, write the number the sequence implies in round brackets, e.g. `[[pb (iv)]]`. Also write the PDF page: `[[pb 12 | pdf 31]]`. Put it before the first word, even when the page starts mid-paragraph or mid-word (join a word broken across pages: put the pb after the whole word, say so in the notes).
- Headings: write each as its own line starting `## ` (e.g. `## THE PREFACE.`, `## A Faithful Narrative ...`). Keep what is printed, with its capitals. Title-page lines: transcribe all, each on its own line, inside `[[titlepage]] ... [[/titlepage]]`.
- Left out: running heads (e.g. "4 A Narrative of late surprizing"), page numbers, catchwords at the foot, signature marks ("B", "B 2", "a 2"). But list for each page its running head and catchword (as printed) in the page's notes line (see below), so they can be checked.
- Marginal notes, side references or footnotes: write them as `[[note: ...]]` right after the word they belong to, as printed.
- Numbered lists and numbered points: keep the labels as printed ("1.", "First,") at the start of the paragraph they open.
- Inverted commas: where a quoted passage has an inverted comma on every line, write it once at the start; write quotation marks as plain " and ' as printed.
- Signatures at the foot of letters and prefaces (names, dates, places) keep their line structure: each name on its own line, prefixed with `>>` .
- Unclear letters: write `[[?word]]` with your best reading; text lost (torn page, black gutter, mutilated, faded): write `[[gap: about N words or letters]]` and say where in the notes. Never silently guess or silently repair. Things that look like a printer's error: write what is printed and add `[[sic]]` after it.
- Do not modernise anything and do not correct anything. Do not read or consult any other edition.

## Where to write (resumable)
Per page: /home/courtney/Projects/fgbooks/work/surprising-work/faithful-narrative/read/b-NN.txt (NN = the PDF page, two digits) with the page's transcription, and as its last line `{{head: running head as printed | catchword: as printed | sig: mark if any}}`.
Keep /home/courtney/Projects/fgbooks/work/surprising-work/faithful-narrative/read/PROGRESS-b.md : one line per page done: PDF page, printed page, how many [[?]] and [[gap]] it has.
Keep /home/courtney/Projects/fgbooks/work/surprising-work/faithful-narrative/read/NOTES-b-<your slice>.md : every [[?]], [[gap]], [[sic]] and anything odd (page, line), layout features (blocks, brackets, notes in margins) and things the editor must decide.
At the start of a run, read PROGRESS-b.md to see which pages are done and skip them. Do not edit any other file.

When your slice is done, end with a short report (under 200 words): pages done, counts of uncertain and gap places, anything the next reader or the coordinator must know.
