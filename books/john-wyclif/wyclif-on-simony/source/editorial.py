# Editorial settings for John Wyclif, On Simony (Tractatus de simonia, c. 1379-80): a translated
# book (EDITION-RULES.md section 8). The Classic is the Latin of the Wyclif Society's edition
# (London, 1898), our own transcription kept as ThML in de-simonia-1898.thml.xml so the pipeline
# reads it as it reads a CCEL text; the Modern is our English translation (chapters/modern).
# Read by build_tei.py, tei_extract.py and ./fgb.
#
# Each chapter's divisions are the 1898 editors' English side-notes, one division per note, the
# note as its heading: the same divisions head the English, so the two line up section by section.

import layout

# Latin, not early-modern English: no spelling or case rules; typography only.
MODERNIZE = False
TYPOGRAPHY = True
QUOTE_BLOCK = True       # the fgbooks template sets #quote as a block, no marks

# The title page is the transcription's own; the template sets the book's.
SKIP_DIVISIONS = {"titlePage"}

# The side-notes, one heading level under the chapter.
DIV_LEVELS = {"section": 3}

XML_ID = "{http://www.w3.org/XML/1998/namespace}id"


def LAYOUT(root):
    """Wyclif's eight chapters, one file each; the side-notes are headings inside them.
    ThML ids: i is the title page, ii-ix the chapters."""
    by_id = {d.get(XML_ID): d for d in layout.top_divs(root)}
    ids = ["ii", "iii", "iv", "v", "vi", "vii", "viii", "ix"]
    roman = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
    return [{"file": f"chapter-{n}.typ", "title": f"Capitulum {roman[n - 1]}",
             "parts": layout.sections(by_id[f"ccel-{i}"])}
            for n, i in enumerate(ids, 1)]


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "On Simony", "author": "John Wyclif",
        "file": "on-simony.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "lang": "la", "parallel_label": "Wyclif Society edition, 1898",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "on-simony-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html",
                   "lang": "en"}}
PRINT = ["on-simony.typ", "on-simony-modern.typ"]

# what the TEI header calls the source, in place of "the CCEL text" (colophon 0.85.0)
SOURCE_LABEL = "our transcription of the Latin text of the Wyclif Society's edition (1898)"
