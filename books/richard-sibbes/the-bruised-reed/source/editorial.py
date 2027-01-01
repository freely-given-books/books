# Editorial settings for Richard Sibbes, The Bruised Reed and Smoking Flax (London: printed by
# M.F. for R. Dawlman, 1635), the last printing of Sibbes's lifetime. Read by build_tei.py,
# tei_extract.py, tcp_structure.py and ./fgb.
#
# The 1635 printing is the base (the editor, 2026-12-01: "Sibbes own latest works as our base").
# No TCP text of it exists: bruised-reed-1635.tcp.xml is our transcription of it, made from the
# EEBO-TCP text of the 1630 first edition (A12171, kept untouched as A12171.witness.xml) corrected
# to the 1635 page images word by word, with every passage, word and margin note 1635 adds read
# from the page (source/transcription-report.md). The 1630 TCP, Grosart's Works vol. 1 (1862,
# which prints this 1635 text with the 1630 and 1631 readings in notes) and the later printings
# are witnesses only (source/SOURCES.md).
#
# Sibbes's own divisions, from his table of contents: three Parts on the three clauses of
# Matthew 12:20 (the bruised reed; the smoking flax; until he send forth judgment unto victory),
# the second divided by its Uses, the third into six Conclusions. The edition cuts its chapters
# at those turns and titles them in the contents' words. The chapter titles of the posthumous
# 1658 printing (Grosart's and later reprints') are not Sibbes's and are not used.

import runpy as _runpy
from pathlib import Path

import layout

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True        # the fgbooks template sets #quote as a block, no marks
SMALLCAPS = "smallcaps"
DROP_CAP_CASE = True      # "THE Prophet", "TO prevent": the print's drop capitals
EXPAND_ETC = True         # "&c." -> "etc.", as on the rest of the shelf
ITALIC_SENTENCE_QUIRK = False
TYPST_ENUM = None
OUTLINE_MARKS = True      # the outline marks layout (EDITION-RULES 4)
CLOSER_PLAIN = True       # the valediction and the name, "Yours Honors ... Richard Sibbes.", set right as one
MODERNIZE_NOTES = True    # margin notes in the reading spelling, as the body (the editor, 2026-12-01)
LATIN_RUNS = True         # Latin notes and runs left as printed

# The title page (the 1632 one: the 1635 film lacks it) and the printed table of contents are
# the print's, not the edition's (EDITION-RULES 6).
SKIP_DIVISIONS = {"title_page", "table_of_contents"}

_here = Path(__file__).parent
for _name, _file in (("LOWERCASE_COMMON_NOUNS", "nouns.py"), ("SPELLING", "spelling_book.py")):
    if (_here / _file).exists():
        globals()[_name] = _runpy.run_path(str(_here / _file))[_name]

# Lines over a vowel that stand for m (build_tei.py --list); every other one is n. Decided by
# the word each makes (comfort, pompous, them), "thē" by its sentence (them / then).
MACRON_M = {8, 11, 15, 16, 23, 24, 25, 29, 30, 31, 34, 36, 38, 42, 43, 47, 53, 56, 57, 58, 59, 61, 63, 67, 68, 71, 72, 83, 87, 93, 98, 99, 100, 108, 109, 110, 115, 117, 120, 121, 122, 124, 129, 130, 133, 136, 142, 143, 144, 146, 148, 149, 153, 156, 157}

PART_1 = "Part I: Christ Will Not Break the Bruised Reed"
PART_2 = "Part II: Nor Quench the Smoking Flax"
PART_3 = "Part III: Until He Send Forth Judgment unto Victory"

# Each chapter: its file, its title (the words of Sibbes's table of contents), its part, and
# the printed opening of its first paragraph (None: the start of its printed division).
FILES = [
    ("ch01-those-christ-hath-to-deal-withal-are-bruised.typ",
     "Those That Christ Hath to Deal Withal Are Bruised", PART_1, None),
    ("ch02-christ-will-not-break-the-bruised-reed.typ",
     "Christ Will Not Break the Bruised Reed", None,
     "The second point is, That Christ will not breake"),
    ("ch03-grace-is-little-at-the-first.typ", "Grace Is Little at the First", PART_2,
     "For the second branch, God will not quench"),
    ("ch04-grace-is-mingled-with-corruption.typ", "Grace Is Mingled with Corruption", None,
     "But grace is not only little, but mingled with corruption"),
    ("ch05-christ-will-not-quench-small-beginnings.typ",
     "Christ Will Not Quench Small and Weak Beginnings", None,
     "Now for the second observation, Christ will not quench"),
    ("ch06-examine-whether-we-be-such.typ",
     "Examine Whether We Be Such as Christ Will Not Quench", None,
     "For tryall, to let us see whether wee bee this smoking Flax"),
    ("ch07-some-scruples-of-heart-answered.typ", "Some Scruples of Heart Answered", None,
     "From the meditation of these rules and signes"),
    ("ch08-encouraged-to-set-upon-duties.typ",
     "We Are Encouraged to Set upon Duties Notwithstanding Our Weaknesses", None,
     "Here is an use of incouragement to duty"),
    ("ch09-a-case-about-indisposition-to-duty.typ",
     "A Case About Indisposition to Duty Resolved", None,
     "From what hath beene spoken, (with some little addition)"),
    ("ch10-not-believe-satans-representations.typ",
     "Let Us Not Believe Satan’s Representations of Christ", None,
     "Since Christ is thus comfortably set out unto us"),
    ("ch11-reproof-of-such-as-sin-against-this-mercy.typ",
     "Reproof of Such as Sin Against This Merciful Disposition in Christ", None,
     "We are now to take notice of divers sorts of men"),
    ("ch12-the-matter-drawn-out-into-six-conclusions.typ",
     "The Matter Drawn Out into Six Conclusions", PART_3, None),
    ("ch13-christ-is-so-mild-that-yet-he-will-rule.typ",
     "Christ Is So Mild That Yet He Will Rule", None,
     "The first conclusion from the connexion"),
    ("ch14-government-joined-with-judgment-and-wisdom.typ",
     "The Spiritual Government of Christ Is Joined with Judgment and Wisdom", None,
     "The 2 conclusion is"),
    ("ch15-christs-government-is-victorious.typ", "Christ’s Government Is Victorious", None,
     "The third conclusion is, that this government is victorious"),
    ("ch16-it-shall-openly-appear.typ",
     "Christ’s Government Shall Openly Appear", None,
     "It is not only said, judgement shall be victorious"),
    ("ch17-set-up-by-christ-alone.typ",
     "This Government Is Advanced and Set Up by Christ Alone", None,
     "The fift conclusion is"),
    ("ch18-not-without-fighting.typ",
     "This Prevailing and Victory Shall Not Be Without Fighting", None,
     "The sixt conclusion is"),
    ("ch19-conclusion-and-general-application.typ",
     "Conclusion and General Application", None,
     "For conclusion &"),
]


def _text(el):
    return " ".join(layout.printed_text(el).split())


def SKIP_BLOCKS(root):
    """The printed "FINIS." at the end."""
    return list(root.iter(f"{T}trailer"))


def LAYOUT(root):
    """The epistle dedicatory, the address to the reader, then the treatise cut at the openings
    above. The text (Matt 12:20), printed under the treatise's title, is set as the first
    chapter's epigraph; the third part's printed head ("The third part.") under its first
    chapter's title."""
    divs = layout.top_divs(root)
    ded = next(d for d in divs if d.get("type") == "dedication")
    reader = next(d for d in divs if d.get("type") == "to_the_reader")
    text = next(d for d in divs if d.get("type") == "text")
    part3 = next(d for d in text if layout.local(d) == "div")
    epigraph = text.find(f"{T}epigraph")
    flat = [b for b in layout.sections(text) if b is not part3 and layout.local(b) not in ("head", "epigraph")]
    p3 = [b for b in layout.sections(part3) if layout.local(b) != "head"]
    starts = {0: 0, 11: len(flat)}
    flat = flat + p3
    for k, (_, _, _, opening) in enumerate(FILES):
        if opening is not None:
            hits = [i for i, b in enumerate(flat) if _text(b).startswith(opening)]
            assert len(hits) == 1, (opening, hits)
            starts[k] = hits[0]
    at = [starts[k] for k in range(len(FILES))]
    assert at == sorted(at), at
    files = [{"file": "epistle-dedicatory.typ", "title": "The Epistle Dedicatory",
              "parts": layout.sections(ded)},
             {"file": "to-the-reader.typ", "title": "To the Christian Reader",
              "parts": layout.sections(reader)}]
    for k, (name, title, part, _) in enumerate(FILES):
        files.append({"file": name, "title": title, "part": part,
                      "parts": flat[at[k]:at[k + 1] if k + 1 < len(at) else len(flat)]})
    files[2]["parts"] = [epigraph] + files[2]["parts"]
    files[13]["subtitle"] = part3.find(f"{T}head")
    return files


REPORT_NOTES = []

# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "The Bruised Reed and Smoking Flax", "author": "Richard Sibbes",
        "file": "the-bruised-reed.epub", "front": "ebook-front.html",
        "cover": "cover.typ",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "the-bruised-reed-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["the-bruised-reed.typ", "the-bruised-reed-modern.typ"]
