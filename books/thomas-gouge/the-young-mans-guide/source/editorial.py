# Editorial settings for Thomas Gouge, The Young Man's Guide through the Wilderness of This World
# to the Heavenly Canaan (London: by S. and B. G. for Nevil Simmons, 1676). Read by build_tei.py,
# tei_extract.py and ./fgb.
#
# The orig layer is the 1676 printing as EEBO-TCP A41668 keys it, kept untouched in
# A41668.tcp.xml. The scan of that printing (archive.org, work/young-mans-guide/scan-1676) is the
# witness for the gaps and the Greek; the other lifetime printings (1670, 1672, 1680) are surveyed
# for Gouge's own revisions (EDITION-RULES 1.3) in work/young-mans-guide/editions; the Works
# (1706; the 1815 reprint, work/thomas-gouge/sources/scan-1815) is a later witness.

import layout
import runpy as _runpy
from pathlib import Path

T = "{http://www.tei-c.org/ns/1.0}"

# the house settings of Gouge's other book (The Surest Way of Thriving, same press and decade)
QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"
OPENING_SMALLCAPS = True
DROP_CAP_CASE = True
ITALIC_SENTENCE_QUIRK = False
EXPAND_ETC = True
TYPST_ENUM = None
OUTLINE_MARKS = True
# chapter 6's four-level outline gets two edition headings (=== lines in chapters/typ)
EDITION_HEADINGS = True

# the printed title page and contents are not reproduced (EDITION-RULES 6)
SKIP_DIVISIONS = {"title_page", "contents"}
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(Path(__file__).parent / "nouns.py"))["LOWERCASE_COMMON_NOUNS"]
GAP_FIXES = _runpy.run_path(str(Path(__file__).parent / "gap_fixes.py"))["GAP_FIXES"]

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
         "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX",
         "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI", "XXVII", "XXVIII", "XXIX", "XXX"]

# Running heads and contents lines: what each chapter is, in Gouge's words from its printed head.
SHORT = [
    "The Words Explained", "The Proposition and Its Reasons", "A Reproof",
    "An Exhortation", "Objections Answered", "Directions for Young Men",
    "Two Arguments to Conversion", "A Stock of Grace", "A Godly Life", "Following Thy Calling",
    "Frauds in Trading", "Rash Anger", "Drunkenness", "Wantonness and Uncleanness",
    "Swearing", "Lying", "Back-biting", "Ordering Our Thoughts", "Governing Our Words",
    "Ordering Our Actions", "Ordering Our Lives", "Meat and Drink", "Sports and Recreations",
    "Seeking after Riches", "Bad Company and Good", "A Peaceable Disposition",
    "Carriage towards Others", "Mercy to the Miserable", "Restoring Ill-gotten Goods",
    "Relative Duties",
]


# the Modern English edition's short titles: the same, in its words (wantonness = lust, card #270)
SHORT_MODERN = {"Following Thy Calling": "Following Your Calling", "Wantonness and Uncleanness": "Lust and Uncleanness",
                "Back-biting": "Backbiting", "A Stock of Grace": "A Store of Grace", "Meat and Drink": "Food and Drink",
                "Carriage towards Others": "Conduct toward Others",
                "Restoring Ill-gotten Goods": "Restoring Goods Wrongly Gained",
                "Relative Duties": "The Duties of Our Relationships"}


def SKIP_BLOCKS(root):
    """The printed "FINIS." at the end (as Bunyan, Sibbes, Edwards)."""
    return list(root.iter(f"{T}trailer"))


def LAYOUT(root):
    """The epistle to the youth of England, then the thirty chapters, one file each: the edition's
    "Chapter N" with Gouge's printed chapter head set under it (Watson's shape; its printed
    "CHAP. N." is dropped in the review, work/young-mans-guide/typ_edits.py, so the number is not
    doubled). The treatise's printed title over Chapter I ("THE Young Man's Guide.") is the
    book's title, not a part: left out, as the title page is."""
    divs = layout.top_divs(root)
    files = [{"file": "epistle.typ", "title": "The Epistle Dedicatory",
              "short": "The Epistle Dedicatory",
              "parts": layout.sections(next(d for d in divs if d.get("type") == "dedication"))}]
    text = next(d for d in divs if d.get("type") == "text")
    chapters = [d for d in text if layout.local(d) == "div" and d.get("type") == "chapter"]
    assert [d.get("n") for d in chapters] == [str(k) for k in range(1, 31)]
    for k, div in enumerate(chapters, 1):
        files.append({"file": f"chapter-{k:02d}.typ", "title": f"Chapter {ROMAN[k - 1]}",
                      "short": f"Chapter {ROMAN[k - 1]}: {SHORT[k - 1]}",
                      "short_modern": f"Chapter {k}: {SHORT_MODERN.get(SHORT[k - 1], SHORT[k - 1])}",   # the Modern in plain numbers (the editor, 2026-12-12)
                      "subtitle": div.find(f"{T}head"), "subtitle_rend": "strong",
                      "parts": layout.sections(div)})
    return files


REPORT_NOTES = []

EPUB = {"title": "The Young Man's Guide", "author": "Thomas Gouge",
        "file": "the-young-mans-guide.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "toc_short": True,
        "modern": {"chapters": "chapters/modern", "file": "the-young-mans-guide-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["the-young-mans-guide.typ", "the-young-mans-guide-modern.typ"]
