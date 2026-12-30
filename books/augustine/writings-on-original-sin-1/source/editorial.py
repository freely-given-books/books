# Editorial settings for Augustine, Writings on Original Sin, Volume One (De Peccato Originali: Volumen 1): a translated book (EDITION-RULES.md
# section 8, D-141). The Classic is the Latin of the Vienna critical edition (CSEL 60, 1913), our own typing of it kept as ThML so the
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
PARTS = [("retractations-1", "Retractationum Liber Secundus: De Peccatorum Meritis et Remissione"), ("forgiveness-of-sins-1", "De Peccatorum Meritis et Remissione: Liber Primus"), ("forgiveness-of-sins-2", "De Peccatorum Meritis et Remissione: Liber Secundus"), ("forgiveness-of-sins-3", "De Peccatorum Meritis et Remissione: Liber Tertius"), ("retractations-2", "Retractationum Liber Secundus: De Anima et eius Origine"), ("soul-and-its-origin-1", "De Anima et eius Origine: Liber Primus"), ("soul-and-its-origin-2", "De Anima et eius Origine: Liber Secundus"), ("soul-and-its-origin-3", "De Anima et eius Origine: Liber Tertius"), ("soul-and-its-origin-4", "De Anima et eius Origine: Liber Quartus")]


def LAYOUT(root):
    """One file a part (ThML ids p1, p2 ...)."""
    by_id = {d.get(XML_ID): d for d in layout.top_divs(root)}
    return [{"file": f"{name}.typ", "title": title, "parts": layout.sections(by_id[f"ccel-p{n}"])}
            for n, (name, title) in enumerate(PARTS, 1)]


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "Writings on Original Sin, Volume One", "author": "Augustine",
        "file": "writings-on-original-sin-1.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "lang": "la", "parallel_label": "The critical edition, 1913",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "writings-on-original-sin-1-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html",
                   "lang": "en"}}
PRINT = ["writings-on-original-sin-1.typ", "writings-on-original-sin-1-modern.typ"]

# what the TEI header calls the source, in place of "the CCEL text"
SOURCE_LABEL = "our typing of the Latin text of the Vienna edition (CSEL 60, 1913)"

# the notes are numbered afresh in each part: style.typ says where each one is set, for the print check
NOTE_PAGES = True
