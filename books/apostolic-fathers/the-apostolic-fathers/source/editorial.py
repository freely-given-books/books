# Editorial settings for The Apostolic Fathers: a book of the church fathers (EDITION-RULES.md
# section 8, D-129), so it has three texts. The Classic is J. B. Lightfoot's English as printed in
# 1891, with his introductions, our own transcription kept as ThML in lightfoot-1891.thml.xml so the
# pipeline reads it as it reads a CCEL text. The Modern (chapters/modern) is our own new translation
# from the Greek, not a revision of Lightfoot; it is the paperback. The Greek is in source/greek/.
# Read by build_tei.py, tei_extract.py and ./fgb.
#
# One file per writing and one per introduction. Lightfoot's chapter numbers, printed at the head of
# each chapter's first line, are headings here, as our own chapters are, so the two line up.

import layout

# A modern text: the early-modern spelling and case rules stay off.
MODERNIZE = False
TYPOGRAPHY = True
QUOTE_BLOCK = True

SKIP_DIVISIONS = {"titlePage"}
DIV_LEVELS = {"section": 3}

XML_ID = "{http://www.w3.org/XML/1998/namespace}id"

# file, ThML division; an introduction in FIRST_PART is given without its later sections, on the
# manuscripts (the editor, 2026-12-27); the source keeps them whole
FILES = [
    ("intro-clement-1", "a01"), ("clement-1", "a02"),
    ("intro-clement-2", "a03"), ("clement-2", "a04"),
    ("intro-ignatius", "a05"),
    ("ignatius-ephesians", "a06"), ("ignatius-magnesians", "a07"), ("ignatius-trallians", "a08"),
    ("ignatius-romans", "a09"), ("ignatius-philadelphians", "a10"), ("ignatius-smyrnaeans", "a11"),
    ("ignatius-polycarp", "a12"),
    ("intro-polycarp", "a13"), ("polycarp", "a14"),
    ("intro-martyrdom", "a15"), ("martyrdom", "a16"),
    ("intro-didache", "a17"), ("didache", "a18"),
    ("intro-barnabas", "a19"), ("barnabas", "a20"),
    ("intro-diognetus", "a21"), ("diognetus", "a22"),
]
FIRST_PART = {"a01", "a05", "a13", "a15", "a19"}


def _divs(root):
    return {d.get(XML_ID): d for d in layout.top_divs(root)}


def _sections(div):
    return [c for c in div if isinstance(c.tag, str) and c.tag.endswith("}div")]


def SKIP_BLOCKS(root):
    """The sections on the manuscripts, and the number of the one section that is left."""
    by_id = _divs(root)
    out = []
    for i in FIRST_PART:
        first, *rest = _sections(by_id[f"ccel-{i}"])
        out += rest
    return out


def LAYOUT(root):
    by_id = _divs(root)
    files = []
    for name, i in FILES:
        div = by_id[f"ccel-{i}"]
        title = " ".join("".join(div.find("{*}head").itertext()).split())
        parts = layout.sections(div)
        if i in FIRST_PART:
            parts = layout.sections(_sections(div)[0])
        # æ spelled out, as in the text
        files.append({"file": f"{name}.typ", "title": title.replace("æ", "ae"), "parts": parts})
    return files


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "The Apostolic Fathers", "author": "Clement, Ignatius, Polycarp, and Others",
        "file": "the-apostolic-fathers.epub", "front": "ebook-front.html",
        "cover": "cover.typ",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "the-apostolic-fathers-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["the-apostolic-fathers.typ", "the-apostolic-fathers-modern.typ"]

# what the TEI header calls the source, in place of "the CCEL text"
SOURCE_LABEL = "our transcription of Lightfoot's English as printed in 1891"

# the notes are numbered afresh in each writing (over a thousand in all): style.typ says where each
# one is set, for the print check
NOTE_PAGES = True
