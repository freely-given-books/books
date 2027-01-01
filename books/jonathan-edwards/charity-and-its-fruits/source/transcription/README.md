# The machine text

Made on 2027-01-01 from cached readings of the 1852 Carter scan: Kraken, PaddleOCR (PP-OCRv6) and PaddleOCR-VL. It is the first stage only;
the settled text below replaces it. The scripts ran in `work/charity-and-its-fruits/scripts/` (`rebuild.sh`); scans and readings are not in git.

- `machine-text.txt`: pp. iii-vi and 1-530, line for line. `¶` a paragraph (from the indent), `_word_` italic (from the slant of the
  letters), `-|` a line-end hyphen, `{a|b|c}` unsettled (PaddleOCR | Kraken | PaddleOCR-VL), `{~word~}` the three agree but
  archive.org's readings of both copies share another reading. Small capitals stand as full capitals. pp. 302-303 have two
  readings only, of the Google copy, without italics or paragraph marks.
- `open.tsv`: every unsettled place of the other pages, with six readings. `layout.tsv`: every scan image, its printed page, lecture,
  running head (the heads' closing stops are not kept). `headings.tsv`: numbered heads found at paragraph starts.
- Rules: a reading stands where two of the three agree with at least two of three outside readings (archive.org's OCR of the two
  Carter copies, Nisbet's text layer); a dash where PaddleOCR-VL and both archive.org readings have it; small capitals where
  the three differ in case only.
- `sheet.py`, `two.py`: crops for reading places on the image; `nisbet_diff.py`: Carter against Nisbet.

# The settled text and the source

Made on 2027-01-01 from the machine text and readings taken on the page images. `python3 settle.py; python3 emit_charity.py;
python3 check_source.py` rebuilds and checks everything (standard library only, a few seconds, no scans needed).

- `open-readings.tsv` (170 places, pp. 1-530), `line-edits.tsv`, `italics.tsv`, `hyphens.tsv`: every change made on the page image, by page and line.
- `front-pages.txt`: title page, its back, contents and pp. 302-303, typed from the images.
- `settled-text.txt`: the whole book, line for line; the marks are explained at the top of `settle.py`.
- `print-slips.tsv`: the print's own slips. They stand in the source; the reading text corrects them. The list
  comes from a word check, a check of quotation marks, brackets and references, and an independent proofread of the whole text.
- `emit_charity.py` with `cf-header.xml` writes `../CF1852.tcp.xml`; `check_source.py` reads it back and compares it with the settled text.
