# Editorial settings for Jonathan Edwards, A Faithful Narrative of the Surprising Work of God in the
# Conversion of Many Hundred Souls in Northampton (the third edition, Boston: S. Kneeland and
# T. Green, 1738), with the Watts and Guyse preface, the Boston ministers' preface and the Hampshire
# ministers' attestation. Read by build_tei.py, tei_extract.py and ./fgb.
#
# No EEBO-TCP or Evans text exists for any printing of this book, so the as-printed layer is our own
# transcription of the Boston 1738 scan (FN1738.tcp.xml: each page read from the page image against
# Kraken and Tesseract drafts, italics from the slant of the type; source/transcription/). The
# gutter of that copy hides the first letters of many lines: those are supplied from the London 1737
# first edition (resp="#london1737") and, in the Boston ministers' preface, which London does not
# print, from an 1831 reprint (resp="#reprint1831"): source/transcription/gutter-fills.tsv.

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
# The print's title page and the title block over the letter are the print's, not the edition's.
SKIP_DIVISIONS = {"title_page", "narrative_title"}


def LAYOUT(root):
    """The two prefaces and the attestation, then Edwards's letter in one file."""
    divs = [d for d in layout.top_divs(root) if d.get("type") not in SKIP_DIVISIONS]
    by = {}
    for d in divs:
        by[d.get("n") or d.get("type")] = d
    return [{"file": "preface-watts-guyse.typ", "title": "The Preface by Dr. Watts and Dr. Guyse",
             "parts": layout.sections(by["watts_guyse"])},
            {"file": "preface-boston-ministers.typ", "title": "The Preface by the Boston Ministers",
             "parts": layout.sections(by["boston_ministers"])},
            {"file": "attestation.typ", "title": "The Attestation of the Hampshire Ministers",
             "parts": layout.sections(by["attestation"])},
            {"file": "narrative.typ", "title": "A Faithful Narrative of the Surprising Work of God",
             "parts": layout.sections(by["narrative"])}]


EDITION_HEADINGS = True

EPUB = {"title": "A Faithful Narrative of the Surprising Work of God", "author": "Jonathan Edwards",
        "file": "a-faithful-narrative-of-the-surprising-work-of-god.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "a-faithful-narrative-of-the-surprising-work-of-god-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["a-faithful-narrative-of-the-surprising-work-of-god.typ", "a-faithful-narrative-of-the-surprising-work-of-god-modern.typ"]

SPELLING = _runpy.run_path(str(Path(__file__).parent / "spelling_book.py"))["SPELLING"]
