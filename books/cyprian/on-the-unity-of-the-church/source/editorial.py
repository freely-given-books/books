# Editorial settings for Cyprian, The Unity of the Catholic Church and Other Treatises (De Catholicae Ecclesiae Unitate et Alii Tractatus): a translated book (EDITION-RULES.md
# section 8, D-141). The Classic is the Latin of W. Hartel (Vienna, CSEL 3.1, 1868), our own typing of it kept as ThML so the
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
PARTS = [("donatus", "Ad Donatum"), ("dress", "De Habitu Virginum"), ("unity", "De Catholicae Ecclesiae Unitate"), ("lapsed", "De Lapsis"), ("lords-prayer", "De Dominica Oratione"), ("mortality", "De Mortalitate"), ("fortunatus", "Ad Fortunatum"), ("demetrianus", "Ad Demetrianum"), ("works-and-alms", "De Opere et Eleemosynis"), ("patience", "De Bono Patientiae"), ("jealousy", "De Zelo et Livore")]


def LAYOUT(root):
    """One file a part (ThML ids p1, p2 ...)."""
    by_id = {d.get(XML_ID): d for d in layout.top_divs(root)}
    return [{"file": f"{name}.typ", "title": title, "parts": layout.sections(by_id[f"ccel-p{n}"])}
            for n, (name, title) in enumerate(PARTS, 1)]


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "The Unity of the Catholic Church and Other Treatises", "author": "Cyprian",
        "file": "on-the-unity-of-the-church.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "lang": "la", "parallel_label": "Hartel’s edition, 1868",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "on-the-unity-of-the-church-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html",
                   "lang": "en"}}
PRINT = ["on-the-unity-of-the-church.typ", "on-the-unity-of-the-church-modern.typ"]

# what the TEI header calls the source, in place of "the CCEL text"
SOURCE_LABEL = "our typing of Hartel's Latin text (Vienna, CSEL 3.1, 1868)"

# the notes are numbered afresh in each part: style.typ says where each one is set, for the print check
NOTE_PAGES = True
