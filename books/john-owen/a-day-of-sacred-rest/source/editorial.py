# Editorial settings for John Owen, Exercitations Concerning the Name, Original, Nature, Use and
# Continuance of a Day of Sacred Rest (London: R. W. for Nath. Ponder, 1671; Wing O751). Read by
# build_tei.py, tei_extract.py, tcp_structure.py and ./fgb.
#
# The base is the 1671 first edition: EEBO-TCP A53694 (A53694.tcp.xml, untouched) is our
# transcription of it; where it and the page images differ, the page is followed
# (A53694.supplied.xml, <corrections>). Page images: the EEBO film of the base copy,
# work/day-of-sacred-rest/scan-1671/..._1671_0 (379 images, image k = the TCP's (k-1)-th <pb>;
# the film repeats pp. 38-39). Witnesses: "The second Edition", 1671 (a page-for-page resetting,
# no revision; scan-1671-2nd), which decides a suspected slip, and Goold, Works vol. 19 (1854),
# for hard readings and the Greek and Hebrew (work/day-of-sacred-rest/SOURCES.md).
#
# Layout (stage 2, 2026-12-09): To the Reader, then one file per Exercitation. Each file's title is
# the printed English head ("The Second Exercitation. Of the Original of the Sabbath."; IV's subject
# from its Latin head line, "Exercitatio Quarta. Of the Judaical Sabbath."). The Latin heads over
# I-IV ("Exercitatio Secunda.") only double the English one and are left out of the edition, as a
# printed "CHAP. II." is never doubled under "Chapter 2" (EDITION-RULES 4); the as-printed layer
# keeps them (the TEI). The printed argument
# is set off under the title, inset (D-019). Exercitation I's printed <epigraph> (Heb 4:9 in Greek,
# printed between the Latin head and the argument) stays a part of the file: the extractor sets it
# as the centred scripture epigraph, as a layout "epigraph" would, and either way after the inset
# argument (a layout epigraph is not placed before the subtitle; the <epigraph> wrapper itself
# is not covered by a layout pair, so check() would lose it).

import layout
import runpy as _runpy
from pathlib import Path as _Path

_here = _Path(__file__).parent

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"
# House switches, as Shepard's Theses Sabbaticae (the series' model): drop-cap words in sentence
# case ("HAving" -> "Having"), &c. -> etc., Latin runs left as printed, the book's own spellings
# (spelling_book.py) and mid-sentence capitals lowercased (nouns.py).
DROP_CAP_CASE = True
ITALIC_SENTENCE_QUIRK = False
EXPAND_ETC = True
TYPST_ENUM = None
LATIN_RUNS = True
SPELLING = _runpy.run_path(str(_here / "spelling_book.py"))["SPELLING"]
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(_here / "nouns.py"))["LOWERCASE_COMMON_NOUNS"]
# The outline set full width, each numbered point marked by its level (D-018; print:
# scripts/outline_marks.typ).
OUTLINE_MARKS = True

# Illegible print and the Greek and Hebrew the TCP could not key, read on the page images
# (work/day-of-sacred-rest/gapread); kept in gaps.py (written by tools/merge_gaps.py), keyed as
# build_tei.py --list numbers them.
GAP_FIXES = _runpy.run_path(str(_here / "gaps.py"))["GAP_FIXES"]

# The portrait, the title page and Ponder's advertisement of his books are the print's, not the
# edition's (EDITION-RULES 6; as other books' publisher lists). Kept in the TEI as printed.
SKIP_DIVISIONS = {"illustration", "title_page", "publishers_advertisement"}



def SKIP_BLOCKS(root):
    """The film repeats pp. 38-39; the TCP keys them as two "duplicate" page gaps at the end of
    Exercitation I: not text."""
    return [g for g in root.iter(f"{T}gap") if g.get("reason") == "duplicate"]


TITLES = {
    "1": "The First Exercitation",
    "2": "The Second Exercitation: Of the Original of the Sabbath",
    "3": "The Third Exercitation: Causes of the Sabbath",
    "4": "The Fourth Exercitation: Of the Judaical Sabbath",
    "5": "The Fifth Exercitation: Of the Lord's Day",
    "6": "The Sixth Exercitation: Of the Lord's Day",
}


def LAYOUT(root):
    """To the Reader, then the six Exercitations, one file each, each printed argument set off
    under the title (inset)."""
    divs = layout.top_divs(root)
    reader = next(d for d in divs if d.get("type") == "to_the_reader")
    files = [{"file": "to-the-reader.typ", "title": "To the Reader",
              "parts": layout.sections(reader)}]
    parts = [d for d in divs if d.get("type") == "part"]
    assert [d.get("n") for d in parts] == [str(k) for k in range(1, 7)]
    for div in parts:
        n = div.get("n")
        arg = div.find(f"{T}argument")
        f = {"file": f"exercitation-{n}.typ", "title": TITLES[n],
             "subtitle": arg, "subtitle_rend": "inset",
             "parts": [p for p in layout.sections(div)
                       if p is not arg and p not in SKIP_BLOCKS(root)]}
        files.append(f)
    return files


EPUB = {"title": "A Day of Sacred Rest", "author": "John Owen",
        "file": "a-day-of-sacred-rest.epub", "front": "ebook-front.html", "cover": "cover.typ",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "a-day-of-sacred-rest-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["a-day-of-sacred-rest.typ", "a-day-of-sacred-rest-modern.typ"]

# Another word, not a spelling (the Classic-suspect check, 2026-12-09): VI §10 "possessed with robbery",
# p. 433, where the sense and Goold read "without".
EMENDATION_PAIRS = {("with", "without")}
