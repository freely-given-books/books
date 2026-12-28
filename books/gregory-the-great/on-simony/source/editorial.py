# Editorial settings for Gregory the Great, On Simony: a book of the church fathers (EDITION-RULES.md
# section 8, D-129), chosen from his homilies and letters. The Classic is the old English in its own words:
# Patrick Boyle's of the homily to the bishops (1908) and James Barmby's of thirty-seven letters (1895, 1898),
# our corrected text of them kept as ThML in barmby-boyle.thml.xml. The Modern (chapters/modern) is Barmby
# put into modern English and corrected from the Latin, with both homilies and the council's decree newly
# translated from the Latin; it is the paperback. No old English was found of Homily 4 or of the decree,
# so these two stand in the Modern only: in homilies.typ and letters-2.typ.
# Read by build_tei.py, tei_extract.py and ./fgb.

import layout

# A modern text: the early-modern spelling and case rules stay off.
MODERNIZE = False
TYPOGRAPHY = True
QUOTE_BLOCK = True

SKIP_DIVISIONS = {"titlePage"}
DIV_LEVELS = {"section": 3}

XML_ID = "{http://www.w3.org/XML/1998/namespace}id"

# file, ThML division, the edition's title
FILES = [
    ("homilies", "homilies", "The Homily"),
    ("letters-1", "letters-1", "Letters, 591–594"),
    ("letters-2", "letters-2", "Letters, 595–596"),
    ("letters-3", "letters-3", "Letters, 597–599"),
    ("letters-4", "letters-4", "Letters, 601–603"),
]


def LAYOUT(root):
    by_id = {d.get(XML_ID): d for d in layout.top_divs(root)}
    return [{"file": f"{name}.typ", "title": title,
             "parts": layout.sections(by_id[f"ccel-{i}"])} for name, i, title in FILES]


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "On Simony", "author": "Gregory the Great",
        "file": "on-simony.epub", "front": "ebook-front.html",
        "cover": "cover.typ",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "on-simony-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["on-simony.typ", "on-simony-modern.typ"]
# the inside margin chosen: 0.875in, the same as the outside; wider than Lulu's least for the pages
INSIDE = 0.875

# what the TEI header calls the source, in place of "the CCEL text"
SOURCE_LABEL = "our text of Barmby's and Boyle's translations as printed in 1895, 1898 and 1908"

# the notes are numbered afresh in each part: style.typ says where each one is set, for the print check
NOTE_PAGES = True
