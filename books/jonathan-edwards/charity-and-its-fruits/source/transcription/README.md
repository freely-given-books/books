# The machine text

Made on 2027-01-01 from cached readings of the 1852 Carter scan: Kraken, PaddleOCR (PP-OCRv6) and PaddleOCR-VL. Nobody has read it
against the pages. The scripts ran in `work/charity-and-its-fruits/scripts/` (`rebuild.sh`); scans and readings are not in git.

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
