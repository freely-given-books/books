# Editorial settings for Vincent of Lérins, The Commonitory, with Phoebadius and Leporius (Commonitorium, cum Phoebadio et Leporio): a translated book (EDITION-RULES.md
# section 8, D-141). The Classic is the Latin of R. S. Moxon (1915), J. Durengues (1927) with Migne (1845, 1846) and A. Goldbacher (CSEL 57, 1911), our own typing of it kept as ThML so the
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
PARTS = [("commonitory", "Vincentius Lerinensis: Commonitorium"), ("against-the-arians", "Phoebadius Agennensis: Contra Arianos"), ("recantation", "Leporius: Libellus Emendationis"), ("letter-about-leporius", "Epistola Episcoporum Africae de Leporio")]


def LAYOUT(root):
    """One file a part (ThML ids p1, p2 ...)."""
    by_id = {d.get(XML_ID): d for d in layout.top_divs(root)}
    return [{"file": f"{name}.typ", "title": title, "parts": layout.sections(by_id[f"ccel-p{n}"])}
            for n, (name, title) in enumerate(PARTS, 1)]


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "The Commonitory, with Phoebadius and Leporius", "author": "Vincent of Lérins",
        "file": "the-commonitory.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "lang": "la", "parallel_label": "The Latin",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "the-commonitory-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html",
                   "lang": "en"}}
PRINT = ["the-commonitory.typ", "the-commonitory-modern.typ"]

# what the TEI header calls the source, in place of "the CCEL text"
SOURCE_LABEL = "our typing of the Latin texts (Moxon, 1915; Migne, 1845 and 1846, with Durengues, 1927; Goldbacher, 1911)"

# the notes are numbered afresh in each part: style.typ says where each one is set, for the print check
NOTE_PAGES = True
