# Editorial settings for Augustine, Homilies on the Songs of Ascents (Enarrationes in Psalmos 119-133): a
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
ROMAN = ["CXIX", "CXX", "CXXI", "CXXII", "CXXIII", "CXXIV", "CXXV", "CXXVI", "CXXVII", "CXXVIII", "CXXIX", "CXXX",
         "CXXXI", "CXXXII", "CXXXIII"]


def LAYOUT(root):
    """The fifteen sermons, one file each, named by the English number of the psalm (ThML ids t119-t133 are the
    Latin numbers)."""
    by_id = {d.get(XML_ID): d for d in layout.top_divs(root)}
    return [{"file": f"psalm-{n + 1}.typ", "title": f"In Psalmum {ROMAN[n - 119]} enarratio",
             "parts": layout.sections(by_id[f"ccel-t{n}"])} for n in range(119, 134)]


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "Homilies on the Songs of Ascents", "author": "Augustine",
        "file": "homilies-on-the-songs-of-ascents.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "lang": "la", "parallel_label": "Benedictine edition, reprinted 1845",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "homilies-on-the-songs-of-ascents-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html",
                   "lang": "en"}}
PRINT = ["homilies-on-the-songs-of-ascents.typ", "homilies-on-the-songs-of-ascents-modern.typ"]

# what the TEI header calls the source, in place of "the CCEL text"
SOURCE_LABEL = "our typing of the Benedictine Latin text (Patrologia Latina 37, 1845)"
