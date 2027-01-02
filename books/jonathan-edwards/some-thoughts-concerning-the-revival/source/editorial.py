# Editorial settings for Jonathan Edwards, Some Thoughts Concerning the Present Revival of Religion in
# New-England (Boston: S. Kneeland and T. Green, 1742). Read by build_tei.py, tei_extract.py and ./fgb.
#
# The orig layer is the first printing as Evans-TCP N04004 keys it, kept untouched in N04004.tcp.xml
# (EDITION-RULES 1). What the transcription misread is put right in N04004.supplied.xml, its gaps in
# gap_fixes.py, both from a second reading of every page of the same printing: source/SOURCES.md.

import layout
import runpy as _runpy
from pathlib import Path

T = "{http://www.tei-c.org/ns/1.0}"
_here = Path(__file__).parent

QUOTE_BLOCK = True
MODERNIZE_NOTES = "case"
MODERNIZE_FILLS = True
SMALLCAPS = "smallcaps"
OPENING_SMALLCAPS = "words"
DROP_CAP_CASE = True
EXPAND_ETC = True
QUOTE_START_CASE = True
ITALIC_SENTENCE_QUIRK = False
# this book's capitalized common nouns; he, him, thou and the like are never in the list (EDITION-RULES 3)
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(_here / "nouns.py"))["LOWERCASE_COMMON_NOUNS"]
SPELLING = _runpy.run_path(str(_here / "spelling_book.py"))["SPELLING"]
GAP_FIXES = _runpy.run_path(str(_here / "gap_fixes.py"))["GAP_FIXES"]

# The print's own title page is not reproduced (EDITION-RULES 6); its errata are applied in the reading text.
SKIP_DIVISIONS = {"title_page", "errata"}

# The titles are the 1742 printing's own, over each part; the short form, for the running head and the
# contents, is the edition's, in Edwards's words.
PARTS = [
    ("Showing that the extraordinary work that has of late been going on in this land, is a glorious work of God",
     "A Glorious Work of God"),
    ("Showing the obligations that all are under, to acknowledge, rejoice in, and promote this work, and the great "
     "danger of the contrary", "The Obligation to Promote This Work"),
    ("Showing, in many instances, wherein the subjects, or zealous promoters of this work, have been injuriously blamed",
     "Wherein Its Promoters Have Been Injuriously Blamed"),
    ("Showing what things are to be corrected or avoided, in promoting this work, or in our behavior under it",
     "What Is to Be Corrected or Avoided"),
    ("Showing positively, what ought to be done to promote this work", "What Ought to Be Done to Promote It"),
]
ROMAN = ["I", "II", "III", "IV", "V"]


def _letter(root):
    """Timothy Edwards's testimony of 5 May 1742 (Part I, p. 28), a text within the text in the transcription."""
    return next(q for q in root.iter(f"{T}q") if q.find(f"{T}floatingText") is not None)


_closer_lines = layout.closer_lines


def _as_printed(closer, layer="reg"):
    """The testimony closes as the print has it, place and date first, then the name; the library's house order
    is the name first. Every other closer, of any book, is left to the library."""
    if "TIMOTHY EDWARDS" in "".join(closer.itertext()):
        return _closer_lines(closer, "orig")
    return _closer_lines(closer, layer)


if _closer_lines.__name__ != "_as_printed":       # settings read twice in one run: wrap once
    layout.closer_lines = _as_printed


def _parts(div):
    """A division's blocks, the testimony's paragraph, date and name as blocks of their own."""
    for c in layout.sections(div):
        if c.tag == f"{T}q" and c.find(f"{T}floatingText") is not None:
            yield from (x for x in c.find(f".//{T}div") if x.tag in (f"{T}p", f"{T}closer"))
        else:
            yield c


def LAYOUT(root):
    """The preface, then the five parts, one file each."""
    divs = {(d.get("type"), d.get("n")): d for d in root.iter(f"{T}div")}
    files = [{"file": "preface.typ", "title": "The Preface", "parts": layout.sections(divs["preface", None])}]
    for n, (title, short) in enumerate(PARTS, 1):
        files.append({"file": f"part-{n}.typ", "title": f"Part {ROMAN[n - 1]}. {title}", "short": short,
                      "parts": list(_parts(divs["part", str(n)]))})
    return files


def SKIP_BLOCKS(root):
    """The printed close, FINIS; and the wrapper of the testimony, whose blocks LAYOUT takes one by one."""
    return list(root.iter(f"{T}trailer")) + [_letter(root)]


OUTLINE_MARKS = True

EPUB = {"title": "Some Thoughts Concerning the Present Revival of Religion in New England", "author": "Jonathan Edwards",
        "file": "some-thoughts-concerning-the-revival.epub", "front": "ebook-front.html", "cover": "cover.typ",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "some-thoughts-concerning-the-revival-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["some-thoughts-concerning-the-revival.typ", "some-thoughts-concerning-the-revival-modern.typ"]
