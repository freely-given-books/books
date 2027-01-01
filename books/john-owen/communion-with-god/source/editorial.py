# Editorial settings for John Owen, Of Communion with God the Father, Son, and Holy Ghost, Each Person
# Distinctly, in Love, Grace, and Consolation (Oxford: printed by A. Lichfield for Tho. Robinson, 1657;
# Wing O778). Read by build_tei.py, tei_extract.py, tcp_structure.py and ./fgb.
#
# The base is the 1657 first printing: EEBO-TCP A53713 (A53713.tcp.xml, untouched) is the transcription of
# it; where it and the page images differ, the page is followed. Witnesses: the 1700 printing (after
# Owen's death) and Goold's text (Works, vol. 2, 1850s, CCEL's ThML), for hard readings, the Greek and
# Hebrew, and the outline (work/communion-with-god/STATE.md).
#
# Layout: To the Reader, then a file for each chapter of the three Parts. The two Digressions of Part II,
# chapter 3 (10,500 and 20,900 words) are files of their own after it, as Owen heads them.

import layout
import runpy as _runpy
from pathlib import Path as _Path

_here = _Path(__file__).parent

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"
# House switches, as Owen's A Day of Sacred Rest: drop-cap words in sentence case, &c. -> etc., Latin
# runs left as printed.
DROP_CAP_CASE = True
ITALIC_SENTENCE_QUIRK = False
EXPAND_ETC = True
TYPST_ENUM = None
LATIN_RUNS = True
OUTLINE_MARKS = True
EDITION_HEADINGS = True   # headings over the main parts of the deep chapters, in the words of Owen's own arguments
# the book's own spellings, and the mid-sentence capitals set lowercase
SPELLING = _runpy.run_path(str(_here / "spelling_book.py"))["SPELLING"]
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(_here / "nouns.py"))["LOWERCASE_COMMON_NOUNS"]

# Illegible print and the Greek and Hebrew the TCP could not key, read on the page images; keyed as
# build_tei.py --list numbers them.
if (_here / "gaps.py").exists():
    GAP_FIXES = _runpy.run_path(str(_here / "gaps.py"))["GAP_FIXES"]

# Macrons that stand for m (read on the page, 2026-12-28); the others are n. Nos. 19 and 21 (pp. 297, 298)
# are strokes over the i of "Spirit" and no letter: the reading text has "Spirit".
MACRON_M = {0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 14, 15, 16, 18, 22, 24, 27}

# The title page is the print's, not the edition's.
SKIP_DIVISIONS = {"title_page"}



def SKIP_BLOCKS(root):
    """The printer's "FINIS." at the end."""
    return list(root.iter(T + "trailer"))


ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
# The printed heads of the Parts are bare ("PART. II."); their subjects are Owen's own words in his heads
# and arguments
PARTS = {1: "Part I: Communion with the Father", 2: "Part II: Communion with the Son",
         3: "Part III: Communion with the Holy Ghost"}


def _file(div, name, title, short=None):
    arg = div.find(f"{T}argument")
    f = {"file": name, "title": title, "short": short,
         "parts": [p for p in layout.sections(div) if p is not arg and p.get("type") != "digression"]}
    if arg is not None:
        f.update(subtitle=arg, subtitle_rend="inset")
    return f


def LAYOUT(root):
    divs = layout.top_divs(root)
    files = [{"file": "to-the-reader.typ", "title": "To the Reader",
              "parts": layout.sections(next(d for d in divs if d.get("type") == "to_the_reader"))}]
    parts = [d for d in divs if d.get("type") == "part"]
    assert len(parts) == 3
    for p, part in enumerate(parts, 1):
        chapters = [d for d in part if d.tag == T + "div"]
        assert [d.get("n") for d in chapters] == [str(k) for k in range(1, len(chapters) + 1)]
        for n, div in enumerate(chapters, 1):
            f = _file(div, f"part-{p}/chapter-{n:02d}.typ", f"Chapter {ROMAN[n - 1]}")
            if n == 1:
                f["part"] = PARTS[p]
                f["part_modern"] = PARTS[p].replace("Holy Ghost", "Holy Spirit")   # the Modern's ebook
            files.append(f)
            for d in div.iter(T + "div"):
                if d.get("type") == "digression":
                    k = int(d.get("n"))
                    files.append(_file(d, f"part-{p}/chapter-{n:02d}-digression-{k}.typ",
                                       f"Digression {ROMAN[k - 1]}"))
    return files


EPUB = {"title": "Communion with God", "author": "John Owen",
        "file": "communion-with-god.epub", "front": "ebook-front.html", "cover": "cover.typ", "toc_depth": 3,
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "communion-with-god-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["communion-with-god.typ", "communion-with-god-modern.typ"]
