# Editorial settings for Augustine, The Enchiridion and Other Books on the Faith (Enchiridion et Alii Libri de Fide): a translated book (EDITION-RULES.md
# section 8, D-141). The Classic is the Latin of Krabinger (1861), the Benedictines (Migne, Patrologia Latina 40, 1845) and Zycha (CSEL 25, 1, 1891, and 41, 1900), our own typing of it kept as ThML so the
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
PARTS = [("retractations-1", "Retractationum Liber Secundus: Enchiridion"), ("enchiridion", "Enchiridion ad Laurentium"), ("retractations-2", "Retractationum Liber Secundus: De Catechizandis Rudibus"), ("catechizing-beginners", "De Catechizandis Rudibus"), ("retractations-3", "Retractationum Liber Primus: De Fide et Symbolo"), ("faith-and-the-creed", "De Fide et Symbolo"), ("things-unseen", "De Fide Rerum Quae Non Videntur"), ("retractations-5", "Retractationum Liber Primus: De Utilitate Credendi"), ("profit-of-believing", "De Utilitate Credendi"), ("sermon-on-the-creed", "De Symbolo Sermo ad Catechumenos")]


def LAYOUT(root):
    """One file a part (ThML ids p1, p2 ...)."""
    by_id = {d.get(XML_ID): d for d in layout.top_divs(root)}
    return [{"file": f"{name}.typ", "title": title, "parts": layout.sections(by_id[f"ccel-p{n}"])}
            for n, (name, title) in enumerate(PARTS, 1)]


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "The Enchiridion and Other Books on the Faith", "author": "Augustine",
        "file": "enchiridion-and-other-books-on-the-faith.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "lang": "la", "parallel_label": "The Latin editions, 1845–1900",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "enchiridion-and-other-books-on-the-faith-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html",
                   "lang": "en"}}
PRINT = ["enchiridion-and-other-books-on-the-faith.typ", "enchiridion-and-other-books-on-the-faith-modern.typ"]

# what the TEI header calls the source, in place of "the CCEL text"
SOURCE_LABEL = "our typing of the Latin texts of Krabinger (1861), the Benedictines (1845) and Zycha (CSEL 25, 1, 1891, and 41, 1900)"

# the notes are numbered afresh in each part: style.typ says where each one is set, for the print check
NOTE_PAGES = True
