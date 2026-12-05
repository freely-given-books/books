# Editorial settings for Jonathan Edwards, An Account of the Revival at Northampton, 1740-1742: his
# letter to the Rev. Thomas Prince, dated Northampton, 12 December 1743, first printed in Prince's
# weekly The Christian History, Nos. 46-48 (Boston, 14, 21 and 28 January 1744). Read by build_tei.py,
# tei_extract.py and ./fgb.
#
# No EEBO-TCP or Evans text exists, so the as-printed layer is our own transcription of the three
# numbers' page images (PL1744.tcp.xml: each page read from the scan against Kraken and Tesseract
# drafts, italics from the slant of the type; source/transcription/). Prince's editorial title and
# his note in No. 45 are left out.

import layout
import runpy as _runpy
from pathlib import Path

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"
OPENING_SMALLCAPS = "words"
DROP_CAP_CASE = True
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(Path(__file__).parent / "nouns.py"))["LOWERCASE_COMMON_NOUNS"]
QUOTE_START_CASE = True
ITALIC_SENTENCE_QUIRK = False


def LAYOUT(root):
    """Edwards's letter, one file."""
    divs = layout.top_divs(root)
    return [{"file": "letter.typ", "title": "An Account of the Revival at Northampton, 1740–1742",
             "parts": layout.sections(divs[0])}]


EDITION_HEADINGS = True

EPUB = {"title": "An Account of the Revival at Northampton, 1740–1742", "author": "Jonathan Edwards",
        "file": "an-account-of-the-revival-at-northampton.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "an-account-of-the-revival-at-northampton-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["an-account-of-the-revival-at-northampton.typ", "an-account-of-the-revival-at-northampton-modern.typ"]

SPELLING = _runpy.run_path(str(Path(__file__).parent / "spelling_book.py"))["SPELLING"]
