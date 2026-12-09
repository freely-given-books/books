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
# Stage 1 layout (stage 2 settles titles, the Latin heads and the house switches): To the Reader,
# then one file per Exercitation, each with its printed argument set off under the title,
# indented both sides (D-019).

import layout
import runpy as _runpy
from pathlib import Path as _Path

_here = _Path(__file__).parent

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"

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
        files.append({"file": f"exercitation-{n}.typ", "title": TITLES[n],
                      "subtitle": arg, "subtitle_rend": "inset",
                      "parts": [p for p in layout.sections(div)
                                if p is not arg and p not in SKIP_BLOCKS(root)]})
    return files
