# Editorial settings for Augustine, On the Trinity, Volume One (De Trinitate: Libri I–VIII): a translated book (EDITION-RULES.md
# section 8, D-141). The Classic is the Latin of the Benedictines of Saint-Maur (Migne, Patrologia Latina 42, 1886 printing), our own typing of it kept as ThML so the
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
PARTS = [("retractations", "Retractationum Liber Secundus: De Trinitate"), ("letter-to-aurelius", "Epistola CLXXIV, ad Aurelium"), ("book-01", "Liber I"), ("book-02", "Liber II"), ("book-03", "Liber III"), ("book-04", "Liber IV"), ("book-05", "Liber V"), ("book-06", "Liber VI"), ("book-07", "Liber VII"), ("book-08", "Liber VIII")]


def LAYOUT(root):
    """One file a part (ThML ids p1, p2 ...)."""
    by_id = {d.get(XML_ID): d for d in layout.top_divs(root)}
    return [{"file": f"{name}.typ", "title": title, "parts": layout.sections(by_id[f"ccel-p{n}"])}
            for n, (name, title) in enumerate(PARTS, 1)]


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "On the Trinity, Volume One", "author": "Augustine",
        "file": "on-the-trinity-1.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "lang": "la", "parallel_label": "The Benedictines’ text, 1886",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "on-the-trinity-1-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html",
                   "lang": "en"}}
PRINT = ["on-the-trinity-1.typ", "on-the-trinity-1-modern.typ"]

# what the TEI header calls the source, in place of "the CCEL text"
SOURCE_LABEL = "our typing of the Benedictines' Latin text (Patrologia Latina 42, 1886 printing)"

# the notes are numbered afresh in each part: style.typ says where each one is set, for the print check
NOTE_PAGES = True
