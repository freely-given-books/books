# Editorial settings for Athanasius, Against the Heathen and On the Incarnation: a book of the church
# fathers (EDITION-RULES.md section 8, D-129). The Classic is Archibald Robertson's English as printed in
# 1892, with his introductions and notes, our corrected text of it kept as ThML in robertson-1892.thml.xml
# so the pipeline reads it as it reads a CCEL text. The Modern (chapters/modern) is Robertson put into modern
# English and checked line by line against the Greek; it is the paperback. Read by build_tei.py,
# tei_extract.py and ./fgb.
#
# One file per work and introduction: the chapters follow on, as printed.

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
    ("introduction-heathen", "introduction-heathen", "Robertson’s Introduction to Against the Heathen"),
    ("against-the-heathen", "heathen", "Against the Heathen"),
    ("introduction-incarnation", "introduction-incarnation", "Robertson’s Introduction to On the Incarnation"),
    ("on-the-incarnation", "incarnation", "On the Incarnation of the Word"),
]
SHORT = {"introduction-heathen": "Introduction", "introduction-incarnation": "Introduction",
         "on-the-incarnation": "On the Incarnation"}


def LAYOUT(root):
    by_id = {d.get(XML_ID): d for d in layout.top_divs(root)}
    return [{"file": f"{name}.typ", "title": title, "short": SHORT.get(name),
             "parts": layout.sections(by_id[f"ccel-{i}"])} for name, i, title in FILES]


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "Against the Heathen and On the Incarnation", "author": "Athanasius",
        "file": "on-the-incarnation.epub", "front": "ebook-front.html",
        "cover": "cover.typ",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "on-the-incarnation-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["on-the-incarnation.typ", "on-the-incarnation-modern.typ"]

# what the TEI header calls the source, in place of "the CCEL text"
SOURCE_LABEL = "our text of Robertson's translation as printed in 1892"

# the notes are numbered afresh in each work: style.typ says where each one is set, for the print check
NOTE_PAGES = True

# Robertson cites the notes of other works by number: Newman's on the Orations and the De Decretis, elsewhere in
# his volume, and two modern books. Those numbers are not this book's (rules.py, note_references).
OUTSIDE_NOTES = [r"Orat", r"De Decr", r"Synodis", r"Bampt", r"Semites"]
