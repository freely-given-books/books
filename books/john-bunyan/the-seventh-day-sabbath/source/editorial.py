# Editorial settings for John Bunyan, Questions about the Nature and Perpetuity of the
# Seventh-Day-Sabbath (London: for Nath. Ponder, 1685; Wing B5587), the only edition printed in
# Bunyan's lifetime. Read by build_tei.py, tei_extract.py, tcp_structure.py and ./fgb.
#
# The 1685 printing is the base and decides everything (EDITION-RULES 1-2). EEBO-TCP A30197
# (A30197.tcp.xml, untouched) is our transcription of it; where it and the page images differ,
# the page is followed (A30197.supplied.xml, <corrections>). Offor's Works (1853-5) is a witness
# only, used for words lost in the gutter of the film (source/SOURCES.md). Page images:
# archive.org bim_early-english-books-1641-1700_questions-about-the-natu_bunyan-john_1685 (one
# printed page per image; work/seventh-day-sabbath/scan-1685; printed p. n = scan n + 12).
#
# The print: "To the Reader", then five Questions; the fifth (60% of the book) holds Bunyan's
# objections ("Obj."), further questions ("Quest.") and answers ("Answ."), keyed as unheaded
# divisions. Stage 1 layout: one file per Question; stage 2 may cut Question V at its turns.

import runpy as _runpy
from pathlib import Path

import layout

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True        # the fgbooks template sets #quote as a block, no marks
SMALLCAPS = "smallcaps"
DROP_CAP_CASE = True      # the print's drop capitals ("IT is", "THe")
EXPAND_ETC = True         # "&c." -> "etc.", as on the rest of the shelf
ITALIC_SENTENCE_QUIRK = False
TYPST_ENUM = None
# The closing "Amen." of Question V is a <closer> with no signature, set as a paragraph of its
# own (colophon PR "closer-text-only"; colophon 0.77.2 and before dropped it).
# Headings this edition adds inside Question V (60% of the book), at Bunyan's own turns, in his
# words: his two kinds of texts ("more close" and "more express"), each objection ("Obj.") and
# further question ("Quest.") and his closing caution (the reading pass, chapters/typ, synced).
EDITION_HEADINGS = True

_here = Path(__file__).parent
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(_here / "nouns.py"))["LOWERCASE_COMMON_NOUNS"]
SPELLING = _runpy.run_path(str(_here / "spelling_book.py"))["SPELLING"]

# The title page is the print's, not the edition's (EDITION-RULES 6).
SKIP_DIVISIONS = {"title_page"}

E = "#editor"


def _h(letters, note):
    return (letters, "high", "1685 page: " + note, E)


def _g(letters, note):
    return (letters, "high", "1685 page, letters lost in the gutter of the film: " + note, E)


# Every illegible place in the TCP (build_tei.py --list, 21 gaps), read on the 1685 page images
# (work/seventh-day-sabbath/gaps, 2026-12-08); "scan N" is the page image. Most fall at the
# gutter, where the film clips the line ends; there the visible letters and the sense decide,
# with Offor's text (Works vol. 2, 1855) agreeing in every case.
GAP_FIXES = {
    0: _h("e", "scan 1, title page imprint 'Nath. Ponder'"),
    # the print's italic w is blotted; the TCP keyed it as m (A30197.supplied.xml)
    1: _h("a", "scan 14, 'for man is a Law unto himself' (Rom 2:14), the w blotted"),
    2: _h("n", "scan 18, 'yet I find not till then'"),
    3: ("ink", "medium", "1685 page, scan 61: 'one would think left any hole', 'thi' visible, "
        "the rest under an ink stroke across the line; Offor 'think,' (a comma there cannot be "
        "seen, so none is supplied)", E),
    4: _h("ur", "scan 69, 'moment or hour universally'"),
    5: _g("e", "scan 78, 'the head of the corner' (Ps 118:22)"),
    6: _g("y", "scan 78, 'set at nought by them'"),
    7: _g("e", "scan 78, 'the day that the Lord Jehovah has made'"),
    8: _g("f", "scan 78, 'a day of rejoycing'"),
    9: _g("n", "scan 78, 'rejoyce and be glad in it' (Ps 118:24)"),
    10: _g("s", "scan 80, 'the day on which he did this, has this note'; Offor 'has'"),
    11: _g("st", "scan 80, 'the First of the Week'"),
    12: _g("y", "scan 80, 'in that day'"),
    13: _g("f", "scan 80, 'This first day of the week'"),
    14: _g("d", "scan 80, 'God found that pleasure'"),
    15: _g("n", "scan 80, 'which he found not in the Seventh day'"),
    16: _h("e", "scan 113, 'makes free, the heart to the Poor'"),
    17: _h("th", "scan 118, the print has 'te sanction', the h not inked; "
           "'put away the sanction' (Offor 'the')"),
    18: _g("t", "scan 156, 'could not rest until it found rest in Christ'"),
    19: _g("Let", "scan 156, 'Le' visible at the gutter, 'Let this then to such be'; Offor 'Let'"),
    20: _g("f", "scan 156, 'and of what he did on this day'"),
}


def SKIP_BLOCKS(root):
    """The printed "FINIS." at the end (as Sibbes, Edwards)."""
    return list(root.iter(f"{T}trailer"))


def LAYOUT(root):
    """Bunyan's address to the reader, then one file per Question, its printed head set under
    the file's title (the treatise's printed title too, over Question I)."""
    divs = layout.top_divs(root)
    reader = next(d for d in divs if d.get("type") == "to_the_reader")
    qs = next(d for d in divs if d.get("type") == "questions")
    files = [{"file": "to-the-reader.typ", "title": "To the Reader",
              "parts": layout.sections(reader)}]
    numerals = ["I", "II", "III", "IV", "V"]
    for k, q in enumerate(d for d in qs if layout.local(d) == "div"):
        sub = [q.find(f"{T}head")]
        if k == 0:
            sub = [qs.find(f"{T}head")] + sub
        files.append({"file": f"question-{k + 1}.typ", "title": f"Question {numerals[k]}",
                      "subtitle": sub, "parts": layout.sections(q)})
    return files


REPORT_NOTES = []

# ./fgb epub / pdf / build (paths from the book folder); cover.typ is a placeholder until the
# stage 4 cover card is answered
EPUB = {"title": "Questions about the Nature and Perpetuity of the Seventh-Day Sabbath",
        "author": "John Bunyan",
        "file": "the-seventh-day-sabbath.epub", "front": "ebook-front.html",
        "cover": "cover.typ",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "toc_depth": 4,   # the ebook's contents list Question V's headings (print: chapters only)
        "modern": {"chapters": "chapters/modern", "file": "the-seventh-day-sabbath-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["the-seventh-day-sabbath.typ", "the-seventh-day-sabbath-modern.typ"]
