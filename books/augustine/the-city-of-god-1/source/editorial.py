# Editorial settings for Augustine, The City of God, Volume One (De Civitate Dei: Libri I–V): a translated book (EDITION-RULES.md
# section 8, D-141). The Classic is the Latin of Bernhard Dombart's critical edition (Leipzig: Teubner, 3rd ed., 1905 and 1908), our own typing of it kept as ThML so the
# pipeline reads it as it reads a CCEL text; the Modern is our English translation (chapters/modern). Read by
# build_tei.py, tei_extract.py and ./fgb.
#
# One file a part; in each the chapters, and in the chapters the numbered sections ("1.", "2."), one paragraph
# each in both languages: the parallel page pairs them by their numbers.

import layout

# Latin, not early-modern English: no spelling or case rules; typography only.
MODERNIZE = False
TYPOGRAPHY = True
QUOTE_BLOCK = True

SKIP_DIVISIONS = {"titlePage"}
DIV_LEVELS = {"section": 3}
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"
PARTS = [("book-00", "Retractationum Liber Secundus: De Civitate Dei"), ("book-01", "Liber I"), ("book-02", "Liber II"), ("book-03", "Liber III"), ("book-04", "Liber IV"), ("book-05", "Liber V")]


def LAYOUT(root):
    """One file a part (ThML ids p1, p2 ...)."""
    by_id = {d.get(XML_ID): d for d in layout.top_divs(root)}
    return [{"file": f"{name}.typ", "title": title, "parts": layout.sections(by_id[f"ccel-p{n}"])}
            for n, (name, title) in enumerate(PARTS, 1)]


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "The City of God, Volume One", "author": "Augustine",
        "file": "the-city-of-god-1.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "lang": "la", "parallel_label": "The critical edition, 1905 and 1908",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "the-city-of-god-1-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html",
                   "lang": "en"}}
PRINT = ["the-city-of-god-1.typ", "the-city-of-god-1-modern.typ"]

# what the TEI header calls the source, in place of "the CCEL text"
SOURCE_LABEL = "our typing of Dombart's Latin text (Teubner, 1905 and 1908)"

# the notes are numbered afresh in each part: style.typ says where each one is set, for the print check
NOTE_PAGES = True

# verse set apart keeps its lines
VERSE_LINEBREAKS = True
