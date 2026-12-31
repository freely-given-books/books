# Editorial settings for Augustine, Confessions (Confessionum libri XIII): a translated book (EDITION-RULES.md
# section 8, D-141). The Classic is the Latin of Knoell's critical edition, our own typing of it kept as ThML so the
# pipeline reads it as it reads a CCEL text; the Modern is our English translation (chapters/modern). Read by
# build_tei.py, tei_extract.py and ./fgb.
#
# Thirteen files, one a book; in each the chapters, and in the chapters the numbered sections ("1.", "2."), one
# paragraph each in both languages, which run through the whole book: the parallel page pairs them by their numbers.

import layout

# Latin, not early-modern English: no spelling or case rules; typography only.
MODERNIZE = False
TYPOGRAPHY = True
QUOTE_BLOCK = True

SKIP_DIVISIONS = {"titlePage"}
DIV_LEVELS = {"section": 3}
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"
ORDINAL = ["Primus", "Secundus", "Tertius", "Quartus", "Quintus", "Sextus", "Septimus", "Octavus", "Nonus",
           "Decimus", "Undecimus", "Duodecimus", "Tertius Decimus"]


def LAYOUT(root):
    """The thirteen books, one file each (ThML ids b1-b13)."""
    by_id = {d.get(XML_ID): d for d in layout.top_divs(root)}
    return [{"file": f"book-{n}.typ", "title": f"Liber {ORDINAL[n - 1]}",
             "parts": layout.sections(by_id[f"ccel-b{n}"])} for n in range(1, 14)]


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "Confessions", "author": "Augustine",
        "file": "confessions.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "lang": "la", "parallel_label": "Knöll’s edition, 1896",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "confessions-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html",
                   "lang": "en"}}
PRINT = ["confessions.typ", "confessions-modern.typ"]

# what the TEI header calls the source, in place of "the CCEL text"
SOURCE_LABEL = "our typing of Knöll's Latin text (CSEL 33, 1896)"

# the notes are numbered afresh in each book: style.typ says where each one is set, for the print check
NOTE_PAGES = True
