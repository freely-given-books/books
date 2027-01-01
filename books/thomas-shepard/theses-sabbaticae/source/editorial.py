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
SMALLCAPS = "smallcaps"
DROP_CAP_CASE = True
ITALIC_SENTENCE_QUIRK = False
EXPAND_ETC = True
TYPST_ENUM = None
# The margin notes are nearly all Latin (Gibieuf, Valentia, the Fathers): Latin runs are left as
# printed (LATIN_RUNS); the few English notes are modernized as the text is.
MODERNIZE_NOTES = True
LATIN_RUNS = True
SPELLING = _runpy.run_path(str(_here / "spelling_book.py"))["SPELLING"]
# Printer's errors corrected in the reading edition that look like spellings (colophon EMENDATION_PAIRS),
# Modern stage 4 (2026-12-10), each with its evidence in work/theses-sabbaticae/stage2/stage4_edits.py:
# the 1649 has the word (eternall/external, luxurant/luxuriant, sure/suit "sute", suroris/furoris, those/these,
# him/them, Nor/Now), or the sense and the Latin decide (now/not, promissive/permissive, eum/cum,
# definit/desinit, affectus/effectus, evident/evidently).
EMENDATION_PAIRS = {("eternall", "external"), ("luxurant", "luxuriant"), ("sure", "suit"),
                    ("suroris", "furoris"), ("those", "these"), ("him", "them"), ("nor", "now"),
                    ("now", "not"), ("promissive", "permissive"), ("eum", "cum"), ("definit", "desinit"),
                    ("affectus", "effectus"), ("evident", "evidently"), ("mentioned", "mention"),
                    ("whereby", "were by"), ("men", "man")}
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(_here / "nouns.py"))["LOWERCASE_COMMON_NOUNS"]

# Illegible print, read on the page images (work/theses-sabbaticae/scan-1650, and scan-1649 for
# the same words in the 1649 setting); kept in gaps.py, keyed as build_tei.py --list numbers them.
GAP_FIXES = _runpy.run_path(str(_here / "gaps.py"))["GAP_FIXES"]

# The title pages and contents tables are the print's, not the edition's (EDITION-RULES 6: "The
# print's title page and contents are not reproduced"). Kept in the TEI as printed.
SKIP_DIVISIONS = {"title_page", "table_of_contents"}

DIV_LEVELS = {"thesis": 3}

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
        # Part I's printed argument ("Wherein the chief Arguments ...", two paragraphs) stays
        # as the print sets it, under the title; its head "PART. I. The Morality of the
        # Sabbath." is the file's title. (As a layout subtitle the two paragraphs would run
        # together with the head.)
        f = {"file": name, "title": title, "parts": layout.sections(body)}
        files.append(f)
    return files


EPUB = {"title": "Theses Sabbaticae", "author": "Thomas Shepard",
        "file": "theses-sabbaticae.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "theses-sabbaticae-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["theses-sabbaticae.typ", "theses-sabbaticae-modern.typ"]
