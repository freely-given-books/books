# Editorial settings for Samuel Rutherford, Joshua Redivivus, or Mr. Rutherfoord's Letters (1664;
# Wing R2381), the first printing, Parts I and II. Read by build_tei.py, tei_extract.py,
# tcp_structure.py and ./fgb.
#
# EEBO-TCP A57970 (A57970.tcp.xml, untouched) is our transcription of the 1664 printing. Page
# images: archive.org bim_early-english-books-1641-1700_joshua-redivivus_rutherford-samuel_1664
# (work/rutherford-letters/scan-1664, 627 frames). Witnesses: the 1671 reprint, the 1675 third
# edition, Bonar's 1891 text (SOURCES.md).
#
# The print: title page, "To the Christian Reader" (the preface of Robert M'Ward), the Latin poem
# Ad Lectorem in Epistolas, the errata leaf, then Part I (214 letters, numbered 1-215: no. 74 is
# not in the print) and Part II (70 letters, numbered 1-71: no. 13 is not in the print). A third
# part may be added (the 1675 Third Part, card #285): it would be a "part-3/" run of files after
# Part II, built the same way.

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
VERSE_LINEBREAKS = True   # the Latin poem, line by line
LATIN_RUNS = True         # Latin passages are left as printed

# The title page and the errata leaf are the print's, not the edition's (EDITION-RULES 6); they
# stay in the TEI as printed. The errata are applied in the reading text (work/rutherford-letters/
# errata.md).
SKIP_DIVISIONS = {"title_page", "errata"}

# Each letter is a division under its file's title, one heading level down.
DIV_LEVELS = {"LETTER": 3}

# Every gap read on the page images (work/rutherford-letters/gapread, 2026-12-18): source/gaps.py,
# written by work/rutherford-letters/tools/merge_gaps.py. One stays open (REPORT_NOTES).
GAP_FIXES = _runpy.run_path(str(Path(__file__).parent / "gaps.py"))["GAP_FIXES"]

# A file holds a run of whole letters, cut at about this many words: long enough that a file is
# a chapter and not a page or two (many letters are 200-500 words), short enough to read and to
# page-fit (the longest letter is 3,300 words).
FILE_WORDS = 12000


def _words(el):
    return len("".join(el.itertext()).split())


def _runs(letters):
    """Cut a part's letters into runs of about FILE_WORDS, at a letter boundary: the part is
    divided into the nearest whole number of equal-sized files, so no file is a stub."""
    total = sum(_words(l) for l in letters)
    n = max(1, round(total / FILE_WORDS))
    goal = total / n
    runs, cur, w = [], [], 0
    for l in letters:
        lw = _words(l)
        if cur and len(runs) < n - 1 and w + lw / 2 > goal:
            runs.append(cur)
            cur, w = [], 0
        cur.append(l)
        w += lw
    runs.append(cur)
    return runs


def _num(l):
    return int(l.get("n"))


def LAYOUT(root):
    """The preface, the Latin poem, and each Part's letters in runs of whole letters, each file
    titled by the printed numbers it holds ("Letters 1-14"); every letter keeps its printed head
    ("To Mr. DAVID DICKSON. (21)") as a heading in the file. The PART ONE / PART TWO headings
    belong to letters.typ; "part" gives the ebook the same two."""
    divs = layout.top_divs(root)
    readers = [d for d in divs if d.get("type") == "to_the_reader"]
    files = [{"file": "preface.typ", "title": "To the Christian Reader", "parts": layout.sections(readers[0])},
             {"file": "ad-lectorem.typ", "title": "Ad Lectorem in Epistolas",
              "parts": layout.sections(readers[1])}]
    for part in (d for d in divs if d.get("type") == "part"):
        pn = int(part.get("n"))
        letters = [d for d in part if d.get("type") == "LETTER"]
        # the print's own head of Part II ("THE SECOND PART. Containing ...") is set by letters.typ
        for k, run in enumerate(_runs(letters), 1):
            a, b = _num(run[0]), _num(run[-1])
            title = f"Letter {a}" if a == b else f"Letters {a}–{b}"
            files.append({"file": f"part-{pn}/letters-{k:02d}.typ", "title": title,
                          "short": f"Part {'I' * pn}: {title}",
                          "parts": layout.sections(part, letters.index(run[0]) + 1,
                                                   letters.index(run[-1]) + 1),
                          "part": ("PART ONE" if pn == 1 else "PART TWO") if k == 1 else None})
    return files


def SKIP_BLOCKS(root):
    """The printed "FINIS." (as Lex, Rex)."""
    return list(root.iter(f"{T}trailer"))


REPORT_NOTES = [
    "Letter numbers: Part I has 214 letters, numbered 1-215 (no. 74 is not in the print); Part II "
    "has 70, numbered 1-71 (no. 13 is not in the print). See README.md.",
    "One gap stays open: 0027 ('of a •ly', the preface): the 1664 page leaves a blank there and the 1675 "
    "lacks the preface, so no witness shows the letter.",
]

# ./fgb epub / pdf / page (paths from the book folder)
EPUB = {"title": "Letters", "author": "Samuel Rutherford",
        "file": "letters.epub", "front": "ebook-front.html", "cover": "cover.typ",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"], "toc_short": True}
PRINT = ["letters.typ"]
