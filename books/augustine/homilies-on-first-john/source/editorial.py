# Editorial settings for Augustine, Homilies on First John (In Epistolam Joannis ad Parthos Tractatus X): a
# translated book (EDITION-RULES.md section 8, D-141). The Classic is the Latin of the Benedictine edition, our own
# typing of it kept as ThML so the pipeline reads it as it reads a CCEL text; the Modern is our English
# translation (chapters/modern). Read by build_tei.py, tei_extract.py and ./fgb.
#
# The sections are the Benedictines' numbered paragraphs ("1.", "2."), one paragraph each in both languages; the
# parallel page pairs them by their numbers.

import layout

# Latin, not early-modern English: no spelling or case rules; typography only.
MODERNIZE = False
TYPOGRAPHY = True
QUOTE_BLOCK = True

SKIP_DIVISIONS = {"titlePage"}
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]


def LAYOUT(root):
    """The prologue and the ten homilies, one file each (ThML ids t0-t10)."""
    by_id = {d.get(XML_ID): d for d in layout.top_divs(root)}
    return [{"file": f"homily-{n}.typ", "title": "Prologus" if n == 0 else f"Tractatus {ROMAN[n - 1]}",
             "parts": layout.sections(by_id[f"ccel-t{n}"])} for n in range(11)]


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "Homilies on First John", "author": "Augustine",
        "file": "homilies-on-first-john.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "lang": "la", "parallel_label": "Benedictine edition, reprinted 1845",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "homilies-on-first-john-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html",
                   "lang": "en"}}
PRINT = ["homilies-on-first-john.typ", "homilies-on-first-john-modern.typ"]

# what the TEI header calls the source, in place of "the CCEL text"
SOURCE_LABEL = "our typing of the Benedictine Latin text (Patrologia Latina 35, 1845)"
