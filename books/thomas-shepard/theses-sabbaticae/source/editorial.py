# Editorial settings for Thomas Shepard, Theses Sabbaticae (London: T. R. and E. M. for John
# Rothwell, 1650; Wing S3145). Read by build_tei.py, tei_extract.py, tcp_structure.py and ./fgb.
#
# The base is the 1650 octavo (card #247, decided 2026-12-08: editor chose option 1): EEBO-TCP A59693 (A59693.tcp.xml,
# untouched) is our transcription of it; where it and the page images differ, the page is
# followed (A59693.supplied.xml, <corrections>). Page images: the EEBO film of the base copy,
# work/theses-sabbaticae/scan-1650 (313 images, image k = the TCP's k-th <pb>). A suspected
# printer's slip follows the 1649 first printing (Princeton copy, scan-1649), a separate setting.
#
# The TCP is a <group> of four <text>s, one per part, each with its own title page and contents
# (as Sinners in the Hands, N05520). The first text's front holds the Preface and the general
# contents. Stage 1 layout (stage 2 settles the titles): the
# Preface, then each part as one file.

import layout
import runpy as _runpy
from pathlib import Path as _Path

_here = _Path(__file__).parent

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True
TYPST_ENUM = None

# Illegible print, read on the page images (work/theses-sabbaticae/scan-1650, and scan-1649 for
# the same words in the 1649 setting); kept in gaps.py, keyed as build_tei.py --list numbers them.
GAP_FIXES = _runpy.run_path(str(_here / "gaps.py"))["GAP_FIXES"]

# The title pages and contents tables are the print's, not the edition's (EDITION-RULES 6: "The
# print's title page and contents are not reproduced"). Kept in the TEI as printed.
SKIP_DIVISIONS = {"title_page", "table_of_contents"}

DIV_LEVELS = {"thesis": 2}

PARTS = [
    ("part-1-morality.typ", "The Morality of the Sabbath"),
    ("part-2-change.typ", "The Change of the Sabbath"),
    ("part-3-beginning.typ", "The Beginning of the Sabbath"),
    ("part-4-sanctification.typ", "The Sanctification of the Sabbath"),
]


def _texts(root):
    """The four parts in the TCP group."""
    return root.findall(f".//{T}group/{T}text")


def _front(text, kind):
    return [d for d in text.findall(f"{T}front/{T}div") if d.get("type") == kind]


def LAYOUT(root):
    texts = _texts(root)
    assert len(texts) == 4, len(texts)
    first = texts[0]
    files = [
        {"file": "preface.typ", "title": "The Preface of the Author to the Reader",
         "parts": layout.sections(_front(first, "author_to_the_reader")[0])},
    ]
    for k, (name, title) in enumerate(PARTS):
        text = texts[k]
        body = text.find(f"{T}body/{T}div")
        files.append({"file": name, "title": title, "parts": layout.sections(body)})
    return files


EPUB = {"title": "Theses Sabbaticae", "author": "Thomas Shepard",
        "file": "theses-sabbaticae.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "css": ["../../resources/css/ebook.css"]}
PRINT = ["theses-sabbaticae.typ"]
