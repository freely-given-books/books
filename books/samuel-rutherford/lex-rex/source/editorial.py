# Editorial settings for Samuel Rutherford, Lex, Rex: The Law and the Prince (London: for John
# Field, 1644; Wing R2386), the first printing. Read by build_tei.py, tei_extract.py,
# tcp_structure.py and ./fgb.
#
# EEBO-TCP A57975 (A57975.tcp.xml, untouched) is our transcription of the 1644 printing. Page
# images: archive.org lexrexlawandpri00maxwgoog (Google/Oxford, 459 images;
# work/lex-rex/scan-1644, Kraken and Tesseract read 2026-12-13/14). Witness: the Edinburgh
# reprint of 1843 (archive.org lexrexorlawprinc00ruth).
#
# The print: title page, the Preface, an analytical table of contents (a summary of each
# Question), then 44 Questions, then the errata. Stage 1 layout: one file per Question, the
# preface and the table each a file of their own; whether the table and the errata stay is the
# editor's (to ask).

import runpy as _runpy
from pathlib import Path

import layout

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"
DROP_CAP_CASE = True
EXPAND_ETC = True
ITALIC_SENTENCE_QUIRK = False
TYPST_ENUM = None

# The title page is the print's, not the edition's (EDITION-RULES 6).
SKIP_DIVISIONS = {"title_page"}

# Every gap read on the page images (work/lex-rex/gapread, 2026-12-14): source/gaps.py, written
# by work/lex-rex/tools/merge_gaps.py. Six stay open (REPORT_NOTES).
GAP_FIXES = _runpy.run_path(str(Path(__file__).parent / "gaps.py"))["GAP_FIXES"]


def _roman(n):
    out = ""
    for v, s in ((40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out += s
            n -= v
    return out


def LAYOUT(root):
    """The preface, the table of contents, one file per Question (its printed head set under
    the file's title; the treatise's printed title over Question I), the errata."""
    divs = layout.top_divs(root)
    by = {d.get("type"): d for d in divs}
    files = [{"file": "preface.typ", "title": "The Preface",
              "parts": layout.sections(by["preface"])},
             {"file": "contents.typ", "title": "The Table of the Contents",
              "parts": layout.sections(by["table_of_contents"])}]
    text = by["text"]
    for k, q in enumerate(d for d in text if layout.local(d) == "div"):
        sub = [q.find(f"{T}head")]
        if k == 0:
            sub = [text.find(f"{T}head")] + sub
        files.append({"file": f"question-{k + 1:02d}.typ", "title": f"Question {_roman(k + 1)}",
                      "subtitle": sub, "parts": layout.sections(q)})
    files.append({"file": "errata.typ", "title": "Errata",
                  "parts": layout.sections(by["errata"])})
    return files


def SKIP_BLOCKS(root):
    """The printed "FINIS." at the end (as Sibbes, Edwards, Bunyan)."""
    return list(root.iter(f"{T}trailer"))


REPORT_NOTES = [
    "Five gaps stay open: 10 (contents, 'p. 430,43?', the digit not printed in this copy), 448 "
    "('Gre?gor.', a blot), 627-629 (a margin note on p. 324 cut off by the scan's edge).",
    "The archive.org upload of the Google/Oxford copy lacks pp. 4, 7, 38-39, 114-117, 166-167, "
    "246-249, 276-279, 420, 428-431: gaps there are read on the Bodleian's own PDF of the same copy "
    "(dbooks 600075115). Pp. 154-155 and 376-377, a leaf missing from that copy, have only the "
    "TCP's text (keyed from the Thomason copy) and the 1843 reprint (medium at most).",
    "The Oxford copy is the variant with 18 lines of errata (the TCP's Thomason copy has 15).",
]
