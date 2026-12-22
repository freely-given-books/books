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
# not in the print) and Part II (70 letters, numbered 1-71: no. 13 is not in the print). The
# supplement (A57970.supplied.xml) adds the 1675 Third Part (R1675-part3.xml) and the letters first
# printed by Bonar (B1863-later.xml); the edition sets all 365 in Bonar's order (LAYOUT, README.md).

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

# The book's old spellings the shared table leaves (EDITION-RULES 3; stage 2, 2026-12-19):
# source/spelling_book.py, made by work/rutherford-letters/stage2/make_spelling.py.
SPELLING = _runpy.run_path(str(Path(__file__).parent / "spelling_book.py"))["SPELLING"]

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


def _num(l):
    return int(l.get("n"))


def roman(n):
    r = ""
    for v, s in ((100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"),
                 (4, "IV"), (1, "I")):
        while n >= v:
            r += s
            n -= v
    return r


# Bonar's order and numbers (card #286, 2026-12-18): bonar-order.tsv gives, for each of his 365
# numbers, where the letter's text is (part 1 or 2 = the 1664 TCP, 3 = the 1675 Third Part, later =
# Bonar's finds; n = the number the old printing gives it) and the note set under it.
ORDER = [dict(zip(("bonar", "part", "n", "note"), ln.split("\t")))
         for ln in (Path(__file__).parent / "bonar-order.tsv").read_text(encoding="utf-8").splitlines()[1:]]


def _letters_in_order(divs):
    """The 365 letters in Bonar's order, as (bonar, [div, ...]): one div, or for XLIX the 1675
    Third Part's letter 12 and its letter 7, which Bonar prints as XLIX's postscript."""
    by = {}
    for d in divs:
        if d.get("type") == "part":
            for l in d:
                if l.get("type") == "LETTER":
                    by[(d.get("n"), l.get("n"))] = l
        elif d.get("type") == "later":
            for l in d:
                if l.get("type") == "LETTER":
                    by[("later", l.get("n"))] = l
    out = []
    for r in ORDER:
        ns = r["n"].split("+")
        out.append((int(r["bonar"]), [by[(r["part"], k)] for k in ns]))
    assert len({id(x) for _, ls in out for x in ls}) == len(by) == 366, len(by)
    return out


# The first letter of each file, fixed (cut once, 2026-12-19, at about FILE_WORDS words of the
# machine text, at letter boundaries): a cut computed from the TEI's word count would move as the
# review adds words, and a letter would change files under the editor.
# 185 (not 186): Volume I of the print ends at Letter CLXXXIV (D-127), so CLXXXV opens letters-12
# (work/rutherford-letters/stage2/split_step.py moved it, 2026-12-19).
FILE_STARTS = {1, 16, 29, 48, 69, 85, 101, 121, 148, 166, 178, 185, 199, 214, 227, 240, 258, 276,
               286, 293, 308, 326, 343}


def _closer_salutes(root):
    """Two closers print a second "MADAM." between the dateline and the signature (Part I letter 40
    = CCXLV, Part II letter 52 = CCCXXI). A closer holding a salute is set as its signature only, so
    their datelines were lost in the assembly (Modern stage 4, S715). The edition leaves that second
    salute out (as before) and sets the closer as the others, signature then dateline: the salute is
    taken out of the tree the layout reads (in memory only: the TEI is written from the source's
    tokens and keeps it, as printed, in the orig layer)."""
    for c in list(root.iter(f"{T}closer")):
        kids = [k for k in c if isinstance(k.tag, str)]
        tags = [k.tag for k in kids]
        if f"{T}salute" in tags and f"{T}dateline" in tags and f"{T}signed" in tags:
            for s in [k for k in kids if k.tag == f"{T}salute"]:
                if s.tail and s.getprevious() is not None:
                    s.getprevious().tail = (s.getprevious().tail or "") + s.tail
                c.remove(s)


def LAYOUT(root):
    """The preface, the Latin poem, and the 365 letters in Bonar's order, in runs of whole letters
    of about FILE_WORDS, each file titled by the Bonar numbers it holds ("Letters I–XIV"); every
    letter keeps its printed head as a heading in the file, with Bonar's number before it (set in
    chapters/typ) and the note of its old place under it."""
    _closer_salutes(root)
    divs = layout.top_divs(root)
    readers = [d for d in divs if d.get("type") == "to_the_reader"]
    files = [{"file": "preface.typ", "title": "To the Christian Reader", "parts": layout.sections(readers[0])},
             {"file": "ad-lectorem.typ", "title": "Ad Lectorem in Epistolas",
              "parts": layout.sections(readers[1])}]
    letters = _letters_in_order(divs)
    runs = []
    for b, ls in letters:
        if b in FILE_STARTS:
            runs.append([])
        runs[-1].append((b, ls))
    for k, run in enumerate(runs, 1):
        a, b = roman(run[0][0]), roman(run[-1][0])
        title = f"Letter {a}" if a == b else f"Letters {a}–{b}"
        files.append({"file": f"letters-{k:02d}.typ", "title": title, "short": title,
                      "parts": [x for _, ls in run for x in ls]})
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
# D-127: print = two 6x9 paperbacks, Volume I = Letters I-CLXXXIV (with the preface and Ad Lectorem),
# Volume II = CLXXXV-CCCLXV; the ebook and web edition one book of all 365 (EPUB above, cover.typ), as
# Morning and Evening. source/make_volumes.py writes the volume files (and letters.typ, the whole book
# as one print file, a working proof only, not built here).
PRINT = ["letters-vol-1.typ", "letters-vol-2.typ", "letters-vol-1-modern.typ", "letters-vol-2-modern.typ"]
COVERS = ["cover-vol-1.typ", "cover-vol-2.typ", "cover-vol-1-modern.typ", "cover-vol-2-modern.typ"]
# The Modern English edition: the same shape (two paperbacks, one ebook of all 365 from chapters/modern,
# cover-modern.typ, ebook-front-modern.html), as Morning and Evening.
EPUB["modern"] = {"chapters": "chapters/modern", "title": "Letters", "file": "letters-modern.epub",
                  "cover": "cover-modern.typ", "front": "ebook-front-modern.html", "toc_short": True}
