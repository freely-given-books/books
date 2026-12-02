# The 1635 transcription: scripts and decisions

How `../bruised-reed-1635.tcp.xml` was made (see `../transcription-report.md`). Copies of the
work files in `~/Projects/fgbooks/work/the-bruised-reed/` (scripts/, t1635/), where they run:
`rebuild.sh` remakes the transcription from the 1630 TCP, the OCR of the 1635 scan and these
decisions.

| File | What |
| --- | --- |
| `prep.py` … `finalize.py`, `rebuild.sh` | the steps, in order (prep, align, decide, apply, polish, finalize) |
| `word-decisions.txt` | words read by eye on the 1635 page: TCP token → K/T/S or the printed form |
| `region-decisions.txt` | the places read by eye where the alignment could not pair words |
| `additions/aNN.txt`, `specs.json` | the passages 1635 adds, transcribed from the page |
| `margins/fNNN.json` | every 1635 margin note, page by page, with the line it stands beside |
| `toc-1635.xml`, `title-1632.xml` | the 1635 contents; the 1632 title page (the 1635 film lacks one) |
| `fixups.txt`, `token-fixes.txt` | the last hand corrections, each read on the page |
| `skip-frames.json` | film frames left out (repeated shots, the end tables) |
