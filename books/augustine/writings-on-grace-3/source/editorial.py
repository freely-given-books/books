# Editorial settings for Augustine, Writings on Grace, Volume Three (De Gratia Dei: Volumen 3): a translated book (EDITION-RULES.md
# section 8, D-141). The Classic is the Latin of the Benedictines of Saint-Maur (Migne, Patrologia Latina 44-45, 1845), our own typing of it kept as ThML so the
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
PARTS = [("retractations-1", "Retractationum Liber Secundus: De Gratia et Libero Arbitrio"), ("grace-and-free-will", "De Gratia et Libero Arbitrio"), ("retractations-2", "Retractationum Liber Secundus: De Correptione et Gratia"), ("rebuke-and-grace", "De Correptione et Gratia"), ("predestination", "De Praedestinatione Sanctorum"), ("perseverance", "De Dono Perseverantiae")]


def LAYOUT(root):
    """One file a part (ThML ids p1, p2 ...)."""
    by_id = {d.get(XML_ID): d for d in layout.top_divs(root)}
    return [{"file": f"{name}.typ", "title": title, "parts": layout.sections(by_id[f"ccel-p{n}"])}
            for n, (name, title) in enumerate(PARTS, 1)]


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "Writings on Grace, Volume Three", "author": "Augustine",
        "file": "writings-on-grace-3.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "lang": "la", "parallel_label": "The Benedictines’ text, 1845",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "writings-on-grace-3-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html",
                   "lang": "en"}}
PRINT = ["writings-on-grace-3.typ", "writings-on-grace-3-modern.typ"]

# what the TEI header calls the source, in place of "the CCEL text"
SOURCE_LABEL = "our typing of the Benedictines' Latin text (Patrologia Latina 44-45, 1845)"

# the notes are numbered afresh in each part: style.typ says where each one is set, for the print check
NOTE_PAGES = True
