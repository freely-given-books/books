# Editorial settings for Jonathan Edwards, Concerning the End for Which God Created the World, the
# first of his Two Dissertations. Read by build_tei.py, tei_extract.py and ./fgb.
#
# The orig layer is the first edition (Boston: S. Kneeland, 1765, seven years after Edwards's
# death, from the manuscript he had written out for the press) as Evans-TCP N07809 keys it, kept
# untouched in N07809.tcp.xml (EDITION-RULES 1). The same file carries the second dissertation, The
# Nature of True Virtue (pp. 116-191), which is not in this edition. Page images: source/SOURCES.md.

import layout
import runpy as _runpy
from pathlib import Path

T = "{http://www.tei-c.org/ns/1.0}"
_here = Path(__file__).parent

QUOTE_BLOCK = True
MODERNIZE_NOTES = "case"
MODERNIZE_FILLS = True
SMALLCAPS = "smallcaps"
# the opening word in small capitals, a numeral opening a point not
OPENING_SMALLCAPS = "words"
# a decorated initial and its word printed in capitals ("HAving") set as a word (Having)
DROP_CAP_CASE = True
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(_here / "nouns.py"))["LOWERCASE_COMMON_NOUNS"]
QUOTE_START_CASE = True
ITALIC_SENTENCE_QUIRK = False
GAP_FIXES = _runpy.run_path(str(_here / "gap_fixes.py"))["GAP_FIXES"]

# The print's own title page and contents are not reproduced (EDITION-RULES 6); its errata are
# applied in the reading text.
SKIP_DIVISIONS = {"title_page", "errata", "table_of_contents"}

# Each section: the edition's title, short, in Edwards's words; his own long title stands under it.
SECTIONS = {
    1: ["Some Things Which Reason Dictates", "What Reason Supposes God Aimed At",
        "God’s Supreme Regard to Himself", "Some Objections Considered"],
    2: ["God Makes Himself His Own Last End", "A Just Method of Arguing from Scripture",
        "God’s Glory an Ultimate End of the Creation", "For His Name and for His Praise",
        "Communication of Good to the Creature", "The Glory of God and the Name of God",
        "The Ultimate End Is But One"],
}
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII"]


def _dissertations(root):
    return [d for d in layout.top_divs(root) if d.get("type") == "dissertation"]


def LAYOUT(root):
    """The 1765 editor's preface; the introduction; the two chapters, one file for each section."""
    preface = next(d for d in layout.top_divs(root) if d.get("type") == "preface")
    end = _dissertations(root)[0]
    intro = next(d for d in end.findall(f"{T}div") if d.get("type") == "introduction")
    files = [{"file": "preface.typ", "title": "The Preface of 1765", "parts": layout.sections(preface)},
             {"file": "introduction.typ", "title": "Introduction", "subtitle": intro.findall(f"{T}head")[1],
              "parts": layout.sections(intro)}]
    for c, chapter in enumerate([d for d in end.findall(f"{T}div") if d.get("type") == "chapter"], 1):
        divs = chapter.findall(f"{T}div")
        assert len(divs) == len(SECTIONS[c])
        for n, (div, title) in enumerate(zip(divs, SECTIONS[c]), 1):
            heads, blocks = div.findall(f"{T}head"), layout.sections(div)
            # his section title is a second printed head, or the section's first paragraph
            summary = heads[1] if len(heads) > 1 else blocks.pop(0)
            files.append({"file": f"chapter-{c}/section-{n}.typ", "title": title,
                          "kicker": f"Chapter {ROMAN[c - 1]} · Section {ROMAN[n - 1]}",
                          "part": f"Chapter {ROMAN[c - 1]}" if n == 1 else None,
                          "subtitle": summary, "subtitle_rend": "inset", "parts": blocks})
    return files


def SKIP_BLOCKS(root):
    """The second dissertation, and the printed close of the first."""
    return [_dissertations(root)[1]] + list(root.iter(f"{T}trailer"))


OUTLINE_MARKS = True

EPUB = {"title": "The End for Which God Created the World", "author": "Jonathan Edwards",
        "file": "the-end-for-which-god-created-the-world.epub", "front": "ebook-front.html", "cover": "cover.typ",
        "toc_depth": 3, "css": ["../../resources/css/ebook.css", "ebook-override.css"]}
PRINT = ["the-end-for-which-god-created-the-world.typ"]
