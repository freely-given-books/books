# Editorial settings for Jonathan Edwards, Justification by Faith Alone, and Other Discourses: his Discourses on
# Various Important Subjects, Nearly concerning the great Affair of the Soul's Eternal Salvation (Boston: S. Kneeland
# and T. Green, 1738). Read by build_tei.py, tei_extract.py and ./fgb.
#
# The orig layer is the first printing as Evans-TCP N03467 keys it, kept untouched in N03467.tcp.xml (EDITION-RULES 1).
# What the transcription misread is put right in N03467.supplied.xml, its gaps in gap_fixes.py, both read on the pages
# of another copy of the same printing: source/SOURCES.md.
#
# The same file goes on with A Faithful Narrative, a book of its own here (A Surprising Work of God): left out whole.

import layout
import sources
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


def _unwrap_marks(root):
    """A stop the transcription could not read stands in it as <g>▪</g>; once the supplement gives the stop, the
    <seg> that holds it takes the place of the <g>, which may hold only text."""
    for g in [g for g in root.iter(f"{T}g") if g.find(f"{T}seg") is not None]:
        seg = g.find(f"{T}seg")
        seg.tail = g.tail
        g.getparent().replace(g, seg)


_load = sources.load


def _loaded(path):
    tree = _load(path)
    _unwrap_marks(tree.getroot())
    return tree


if _load.__name__ != "_loaded":       # settings read twice in one run: wrap once
    sources.load = _loaded            # the build; the other tools read the file first and come by LAYOUT

# The print's own title page is not reproduced (EDITION-RULES 6); its errata are applied in the reading text.
SKIP_DIVISIONS = {"title_page", "errata"}

DISCOURSES = ["Justification by Faith Alone", "Pressing into the Kingdom of God", "Ruth’s Resolution",
              "The Justice of God in the Damnation of Sinners", "The Excellency of Christ"]
# The first discourse is long: one file for each of the five things Edwards proposes, by the words each begins with.
JUSTIFICATION = [
    ("justification-1.typ", "The Text and the Doctrine", None),
    ("justification-2.typ", "The Meaning of the Doctrine", "I. I would explain the Meaning"),
    ("justification-3.typ", "The Evidence of Its Truth", "I now proceed in the"),
    ("justification-4.typ", "How Evangelical Obedience Is Concerned in It", "Having thus conſidered the Evidence"),
    ("justification-5.typ", "Objections Answered", "I now proceed to the"),
    ("justification-6.typ", "The Importance of the Doctrine", "I come now to the"),
]
FILES = ["justification", "pressing", "ruth", "justice", "excellency"]


def _texts(root):
    """The two books of the transcription: these discourses, and A Faithful Narrative after them."""
    return [t for t in root.iter(f"{T}text") if t.find(f".//{T}text") is None and t.getparent().tag == f"{T}group"]


def _printed(el):
    """An element's printed words: in the enriched TEI the edition's reading (reg) stands beside them."""
    if not isinstance(el.tag, str) or el.tag in (f"{T}reg", f"{T}corr", f"{T}ex"):
        return ""
    return (el.text or "") + "".join(_printed(c) + (c.tail or "") for c in el)


def _starts(el, words):
    return " ".join(_printed(el).split()).startswith(words)


def _errata_order(blocks):
    """The print's own note (p. vi): the last two paragraphs of p. 81, set there by mistake, belong after the
    paragraph of p. 78 on David's repentance. The reading text has them there; the as-printed layer keeps the words."""
    two = [b for b in blocks if _starts(b, "But in as much as a Sinner, in his firſt Juſtification")
           or _starts(b, "If Remiſſion of Sins, committed after Converſion")]
    after = [b for b in blocks if _starts(b, "And that it is ſo, that God in that Act of final Juſtification")]
    if len(two) != 2 or len(after) != 1:
        raise SystemExit("the two paragraphs of p. 81 or the one of p. 78 not found")
    rest = [b for b in blocks if b not in two]
    k = rest.index(after[0]) + 1
    return rest[:k] + two + rest[k:]


def LAYOUT(root):
    """The preface; the first discourse in six files; the other four in two each, the second their printed Application."""
    _unwrap_marks(root)
    book = _texts(root)[0]
    divs = {(d.get("type"), d.get("n")): d for d in book.iter(f"{T}div")}
    files = [{"file": "preface.typ", "title": "The Preface", "parts": layout.sections(divs["preface", None])}]
    blocks = layout.sections(divs["discourse", "1"])
    cuts = [0]
    for _, _, words in JUSTIFICATION[1:]:
        hits = [i for i, b in enumerate(blocks) if _starts(b, words)]
        if len(hits) != 1:
            raise SystemExit(f"{words!r} begins {len(hits)} paragraphs")
        cuts.append(hits[0])
    for k, (name, title, _) in enumerate(JUSTIFICATION):
        part = blocks[cuts[k]:(cuts + [None])[k + 1]]
        if k == 3:
            part = _errata_order(part)
        files.append({"file": name, "title": title, "parts": part} | ({"part": DISCOURSES[0]} if k == 0 else {}))
    for n in range(2, 6):
        d = divs["discourse", str(n)]
        app = next(x for x in d if x.tag == f"{T}div")
        files.append({"file": f"{FILES[n - 1]}-1.typ", "title": "The Text and the Doctrine", "part": DISCOURSES[n - 1],
                      "parts": [b for b in layout.sections(d) if b is not app]})
        files.append({"file": f"{FILES[n - 1]}-2.typ", "title": "The Application", "parts": layout.sections(app)})
    return files


def SKIP_BLOCKS(root):
    """FINIS, and the whole of the second book in the file."""
    return list(root.iter(f"{T}trailer")) + [_texts(root)[1]]


OUTLINE_MARKS = True

EPUB = {"title": "Justification by Faith Alone, and Other Discourses", "author": "Jonathan Edwards",
        "file": "justification-by-faith-alone.epub", "front": "ebook-front.html", "cover": "cover.typ",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "justification-by-faith-alone-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["justification-by-faith-alone.typ", "justification-by-faith-alone-modern.typ"]
