# Editorial settings for Samuel Rutherford, Lex, Rex: The Law and the Prince (London: for John
# Field, 1644; Wing R2386), the first printing. Read by build_tei.py, tei_extract.py,
# tcp_structure.py and ./fgb.
#
# EEBO-TCP A57975 (A57975.tcp.xml, untouched) is our transcription of the 1644 printing. Page
# images: archive.org lexrexlawandpri00maxwgoog (Google/Oxford, 459 images;
# work/lex-rex/scan-1644, Kraken and Tesseract read 2026-12-13/14). Witness: the Edinburgh
# reprint of 1843 (archive.org lexrexorlawprinc00ruth).
#
# The print: title page, the Preface, an analytical table of contents (a summary of each
# Question), then 44 Questions, then the errata. The edition has the preface and one file per
# Question; the contents page is not reproduced and the errata are applied as emendations in the
# text (EDITION-RULES 6; work/lex-rex/errata-applied.md).

import runpy as _runpy
from pathlib import Path

import layout

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"
DROP_CAP_CASE = True
EXPAND_ETC = True
ITALIC_SENTENCE_QUIRK = False
TYPST_ENUM = None
OUTLINE_MARKS = True     # the outline marks layout (EDITION-RULES 4)
# The margin notes are mostly Latin (the fathers, the schoolmen, the lawyers) with English
# citations and comments: Latin runs are left as printed (LATIN_RUNS); the English notes are
# modernized as the text is.
MODERNIZE_NOTES = "case"
LATIN_RUNS = True
# Old spellings the shared table leaves (spelling_book.py), and the common nouns the print
# capitalizes mid-sentence (nouns.py, made by work/lex-rex/case/nouns.py). King/Kings/Emperor are
# cased by sense in work/lex-rex/stage2/edits.py (King David, the king).
SPELLING = _runpy.run_path(str(Path(__file__).parent / "spelling_book.py"))["SPELLING"]
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(Path(__file__).parent / "nouns.py"))["LOWERCASE_COMMON_NOUNS"]

# The title page, the contents table and the errata are the print's, not the edition's
# (EDITION-RULES 6); they stay in the TEI as printed.
SKIP_DIVISIONS = {"title_page", "table_of_contents", "errata"}

# Every gap read on the page images (work/lex-rex/gapread, 2026-12-14): source/gaps.py, written
# by work/lex-rex/tools/merge_gaps.py. Six stay open (REPORT_NOTES).
GAP_FIXES = _runpy.run_path(str(Path(__file__).parent / "gaps.py"))["GAP_FIXES"]


def _roman(n):
    out = ""
    for v, s in ((40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out += s
            n -= v
    return out


# The edition's short title for each Question, for the contents and running heads (the editor,
# 2026-12-16: "add chapter titles"), made from the printed question in Rutherford's words.
TITLES = [
    'In What Sense Is Government from God?',
    'Is Government from the Law of Nature?',
    'Are Royal Power and Its Forms from God?',
    'Is the King from God Alone?',
    'Is God the Immediate Author of Sovereignty?',
    'Is the King Designated by God Alone?',
    'Is the King of the People’s Making?',
    'Can the People Hold Power of Government?',
    'Does Sovereignty Remain in the People?',
    'Is Royal Birth Equal to Divine Anointing?',
    'King by Birth or King by Election?',
    'May a Kingdom Be Won by Conquest Alone?',
    'Is Royal Dignity from Nature?',
    'The King Made Conditionally, by Covenant',
    'Is the King a Father?',
    'Is the King Lord of Men and Things?',
    'Is the King’s Power a Trust?',
    'The Manner of the King (1 Sam 8:11)',
    'Is the King above the People?',
    'Inferior Judges: God’s or the King’s?',
    'The Power of the People and Parliament',
    'Is the King’s Power Absolute or Limited?',
    'May the King Dispense with Laws?',
    'A King and a Tyrant',
    'The People’s Safety, the Supreme Law',
    'Is the King above the Law?',
    'The King as Interpreter of the Law',
    'Are Defensive Wars Lawful?',
    'The King’s Person and the King’s Office',
    'Passive Obedience, Resistance and Flight',
    'Is Self-Defense Lawful?',
    'Defensive Wars in Scripture',
    'Does Romans 13 Forbid All Resistance?',
    'The Royalists against Defensive Wars',
    'The Early Martyrs and Defensive Wars',
    'Is the Power of War in the King Alone?',
    'May Scotland Help England?',
    'Is Monarchy the Best Government?',
    'A Prerogative above the Law?',
    'Have the People Any Power over the King?',
    'Do We Teach the Doctrine of the Jesuits?',
    'Are Christian Kings Christ’s Vicegerents?',
    'Is Scotland’s King an Absolute Prince?',
    'General Results, in Some Few Corollaries',
]


def LAYOUT(root):
    """The preface, one file per Question (its printed head set under
    the file's title; the treatise's printed title over Question I)."""
    divs = layout.top_divs(root)
    by = {d.get("type"): d for d in divs}
    files = [{"file": "preface.typ", "title": "The Preface",
              "parts": layout.sections(by["preface"])}]
    text = by["text"]
    for k, q in enumerate(d for d in text if layout.local(d) == "div"):
        sub = [q.find(f"{T}head")]
        if k == 0:
            sub = [text.find(f"{T}head")] + sub
        files.append({"file": f"question-{k + 1:02d}.typ", "title": f"Question {_roman(k + 1)}",
                      "short": f"Question {_roman(k + 1)}: {TITLES[k]}",
                      "subtitle": sub, "parts": layout.sections(q)})
    return files


def SKIP_BLOCKS(root):
    """The printed "FINIS." at the end (as Sibbes, Edwards, Bunyan)."""
    return list(root.iter(f"{T}trailer"))


REPORT_NOTES = [
    "One gap stays open in the edition: 448 ('Gre?gor.', a blot). (Gap 10, in the contents table, is not "
    "reproduced.)",
    "The TCP's 120 unkeyed punctuation marks (char:punc, shown as a black square): 25 are read from the "
    "OCR witnesses (two or more agree), the other 95 read on the page images (85 high or medium; 10 by sense, "
    "low: three on the leaf pp. 376-377 missing from the Oxford copy, the rest in margins cut at the image "
    "edge), in the reading text only (work/lex-rex/gapread/punct-final.tsv).",
    "The 1644 errata are applied in the text as editor emendations (work/lex-rex/errata-applied.md); six "
    "could not be placed on the page and are listed there.",
    "The archive.org upload of the Google/Oxford copy lacks pp. 4, 7, 38-39, 114-117, 166-167, "
    "246-249, 276-279, 420, 428-431: gaps there are read on the Bodleian's own PDF of the same copy "
    "(dbooks 600075115). Pp. 154-155 and 376-377, a leaf missing from that copy, have only the "
    "TCP's text (keyed from the Thomason copy) and the 1843 reprint (medium at most).",
    "The Oxford copy is the variant with 18 lines of errata (the TCP's Thomason copy has 15).",
]

# ./fgb epub / pdf / page (paths from the book folder): the Classic and the Modern English.
EPUB = {"title": "Lex, Rex", "author": "Samuel Rutherford",
        "file": "lex-rex.epub", "front": "ebook-front.html", "cover": "cover.typ",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"], "toc_short": True,
        # the Modern English edition: the same Question titles in its contents (the layout's "short")
        "modern": {"chapters": "chapters/modern", "file": "lex-rex-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["lex-rex.typ", "lex-rex-modern.typ"]
