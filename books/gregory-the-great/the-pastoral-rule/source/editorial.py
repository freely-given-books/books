# Editorial settings for Gregory the Great, The Pastoral Rule: a book of the church fathers
# (EDITION-RULES.md section 8, D-129). The Classic is James Barmby's English as printed in 1895, with
# his preface, our corrected text of it kept as ThML in barmby-1895.thml.xml so the pipeline reads it
# as it reads a CCEL text. The Modern (chapters/modern) is Barmby put into modern English and checked
# line by line against the Latin; it is the paperback. Read by build_tei.py, tei_extract.py and ./fgb.
#
# One file per Part: the chapters (63, some of half a page) follow on, as printed.

import layout

# A modern text: the early-modern spelling and case rules stay off.
MODERNIZE = False
TYPOGRAPHY = True
QUOTE_BLOCK = True

SKIP_DIVISIONS = {"titlePage"}
DIV_LEVELS = {"section": 3}

XML_ID = "{http://www.w3.org/XML/1998/namespace}id"

# file, ThML division, the edition's title (Barmby's own words)
FILES = [
    ("barmby-preface", "preface", "Barmby’s Preface"),
    ("to-john", "prologue", "To John, Bishop of Ravenna"),
    ("part-1", "part-1", "Part I"),
    ("part-2", "part-2", "Part II. Of the Life of the Pastor"),
    ("part-3", "part-3", "Part III. How the Ruler, While Living Well, Ought to Teach and "
                         "Admonish Those That Are Put Under Him"),
    ("part-4", "part-4", "Part IV. How the Preacher, When He Has Accomplished All Aright, Should "
                         "Return to Himself, Lest Either His Life or His Preaching Lift Him Up"),
]
SHORT = {"part-2": "Part II", "part-3": "Part III", "part-4": "Part IV"}


def LAYOUT(root):
    by_id = {d.get(XML_ID): d for d in layout.top_divs(root)}
    return [{"file": f"{name}.typ", "title": title, "short": SHORT.get(name),
             "parts": layout.sections(by_id[f"ccel-{i}"])} for name, i, title in FILES]


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "The Pastoral Rule", "author": "Gregory the Great",
        "file": "the-pastoral-rule.epub", "front": "ebook-front.html",
        "cover": "cover.typ",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "the-pastoral-rule-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["the-pastoral-rule.typ", "the-pastoral-rule-modern.typ"]

# what the TEI header calls the source, in place of "the CCEL text"
SOURCE_LABEL = "our text of Barmby's translation as printed in 1895"

# the notes are numbered afresh in each Part: style.typ says where each one is set, for the print check
NOTE_PAGES = True
