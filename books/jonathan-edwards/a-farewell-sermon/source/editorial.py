# Editorial settings for Jonathan Edwards, A Farewell Sermon (Boston: S. Kneeland, 1751), preached
# at Northampton on 2 Cor 1:14, June 22, 1750, with his own preface. Read by build_tei.py,
# tei_extract.py and ./fgb.
import layout
import runpy as _runpy
from pathlib import Path

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"
OPENING_SMALLCAPS = "words"
DROP_CAP_CASE = True
KEEP_DOUBLED_ETH = True
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(Path(__file__).parent / "nouns.py"))["LOWERCASE_COMMON_NOUNS"]
QUOTE_START_CASE = True
ITALIC_SENTENCE_QUIRK = False
# The half-title and title page are the print's (EDITION-RULES 6); the leaf's "Advertisement" is
# the bookseller's notice of An Humble Inquiry, not part of Edwards's text.
SKIP_DIVISIONS = {"half_title", "title_page", "publishers_advertisement"}


def LAYOUT(root):
    """Edwards's preface, then the sermon in one file."""
    divs = {d.get("type"): d for d in root.iter(f"{T}div")}
    return [{"file": "preface.typ", "title": "The Preface",
             "parts": layout.sections(divs["preface"])},
            {"file": "sermon.typ", "title": "A Farewell Sermon",
             "parts": layout.sections(divs["sermon"])}]


EDITION_HEADINGS = True
OUTLINE_MARKS = True

EPUB = {"title": "A Farewell Sermon", "author": "Jonathan Edwards",
        "file": "a-farewell-sermon.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "css": ["../../resources/css/ebook.css", "ebook-override.css"]}
PRINT = ["a-farewell-sermon.typ"]
