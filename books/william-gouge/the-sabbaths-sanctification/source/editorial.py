# Editorial settings for William Gouge ("W. G."), The Sabbaths Sanctification (London: G. M. for
# Joshua Kirton and Thomas Warren, 1641; Wing G1395). Read by build_tei.py, tei_extract.py,
# tcp_structure.py and ./fgb.
#
# The 1641 printing is the base. EEBO-TCP A41671 (A41671.tcp.xml, untouched) is our transcription
# of it; where it and the page images differ, the page is followed (A41671.supplied.xml,
# <corrections>). Page images: archive.org bim_early-english-books-1641-1700_the-sabbaths-
# sanctificat_gouge-william_1641 (and its _0 refilming of the same Union Theological Seminary
# copy), one printed page per image (work/sabbaths-sanctification/scan-1641).
#
# The print is a catechism of 83 questions, numbered 1-71 and 74-85 (nothing lost between), in five parts (the title page lists them:
# grounds of the morality of the Sabbath, directions, proofs that the Lord's day is the
# Christian's Sabbath, aberrations, motives). The TCP keys it as one division with no heads for
# the parts; only "Hitherto of Directions. Aberrations follow." marks a turn. Stage 2 cuts it into
# the five parts (LAYOUT, below).

import layout
import runpy as _runpy
from pathlib import Path as _Path

_here = _Path(__file__).parent

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"
DROP_CAP_CASE = True
ITALIC_SENTENCE_QUIRK = False
EXPAND_ETC = True
TYPST_ENUM = None
# the one margin note that is English (Mark 8:31 and the transfiguration's "six daies") is modernized
# as the text is; the Latin catechism note is left as printed (LATIN_RUNS)
MODERNIZE_NOTES = True
LATIN_RUNS = True
SPELLING = _runpy.run_path(str(_here / "spelling_book.py"))["SPELLING"]
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(_here / "nouns.py"))["LOWERCASE_COMMON_NOUNS"]

# The title page is the print's, not the edition's (EDITION-RULES 6).
SKIP_DIVISIONS = {"title_page"}

# Illegible print, read on the page images (work/sabbaths-sanctification/scan-1641).
GAP_FIXES = {
    0: ("h", "high",
        "p. 27 (sig. E2r), last line: \"What is this, but to suppose that\" / \"men may be wiser "
        "then God\"; \"that\" read whole on both filmings of the UTS copy (scan-1641, image 31 of "
        "each)", "#editor"),
}


def _duplicates(root):
    """Pages 36-41 the TCP's microfilm photographed twice (images 25-27); the TCP marks the
    second copy as six gaps inside the paragraph that runs from p. 41 to p. 42. Nothing is
    missing: p. 41 ends "(provided" and p. 42 opens "that superstition", as on the UTS copy."""
    return root.findall(f".//{T}body//{T}gap[@reason='duplicate']")


def SKIP_BLOCKS(root):
    return _duplicates(root)


# The five parts the title page lists ("Herein I. The Grounds of the morality of the Sabbath. II.
# Directions for sanctifying it. III. Proofs that the Lords day is the Christians Sabbath. IIII.
# Aberrations about the Sabbath. V. Motives to sanctifie the Sabbath."), each its own file, cut at
# the printed opening of its first block. The print heads none of them; the titles are the edition's,
# in the title page's words. The turns, read in the text: Q. 1-4 prove the Sabbath moral and of
# twenty-four hours; Q. 5 "How can all that time be sanctified?" opens the duties; Q. 43 "Is our
# Lords day now the true Sabbath?" the proofs (with Q. 48-50, when the Lord's day begins); "Hitherto
# of Directions. Aberrations follow." the aberrations, with their scheme; Q. 70 "What motives may be
# given for sanctifying the Sabbath?" the motives.
PARTS = [
    ("part-1-grounds.typ", "The Grounds of the Morality of the Sabbath", None),
    ("part-2-directions.typ", "Directions for Sanctifying the Sabbath", "5 Q. How can all that time"),
    ("part-3-proofs.typ", "Proofs That the Lord’s Day Is the Christian’s Sabbath", "43 Q. Is our Lords day"),
    ("part-4-aberrations.typ", "Aberrations about the Sabbath", "Hitherto of Directions"),
    ("part-5-motives.typ", "Motives to Sanctify the Sabbath", "70 Q. What motives"),
]


def _text(el):
    return " ".join(layout.printed_text(el).replace("ſ", "s").split())


def LAYOUT(root):
    """To the Reader, then the catechism in its five parts."""
    divs = layout.top_divs(root)
    reader = next(d for d in divs if d.get("type") == "to_the_reader")
    text = next(d for d in divs if d.get("type") == "text")
    blocks = layout.sections(text)
    at = [0]
    for _, _, opening in PARTS[1:]:
        hits = [i for i, b in enumerate(blocks) if i > at[-1] and _text(b).startswith(opening)]
        assert len(hits) == 1, (opening, hits)
        at.append(hits[0])
    at.append(len(blocks))
    files = [{"file": "to-the-reader.typ", "title": "To the Reader", "parts": layout.sections(reader)}]
    for k, (name, title, _) in enumerate(PARTS):
        files.append({"file": name, "title": title, "parts": blocks[at[k]:at[k + 1]]})
    return files


EPUB = {"title": "The Sabbath’s Sanctification", "author": "William Gouge",
        "file": "the-sabbaths-sanctification.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "the-sabbaths-sanctification-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["the-sabbaths-sanctification.typ", "the-sabbaths-sanctification-modern.typ"]
