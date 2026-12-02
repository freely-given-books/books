# Editorial settings for John Bunyan, The Resurrection of the Dead, and Eternal Judgement
# (London: Francis Smith, [1665]; Wing B5581), the first edition and the only one printed in
# Bunyan's lifetime. Read by build_tei.py, tei_extract.py, tcp_structure.py and ./fgb.
#
# The 1665 printing is the base and decides everything (the editor, 2026-12-01). EEBO-TCP
# A30200 (A30200.tcp.xml, untouched) is our transcription of it; where it and the page images
# differ, the page is followed (A30200.supplied.xml, <corrections>). The 1850 Philadelphia
# reprint, Offor's Works (1853-5) and Monergism's ebook are witnesses only, used to find places
# to look, never to take a reading (source/SOURCES.md). Page images: archive.org
# bim_early-english-books-1641-1700_the-resurrection-of-the-_bunyan-john_1665 (one printed page
# per image; work/resurrection-of-the-dead/scan-1665).
#
# The print is one treatise in three printed divisions: the text opened and the truth of the
# resurrection (pp. 1-25), "The manner of the Resurrection of the Dead: And first of the Just"
# (pp. 25-103, the wicked's resurrection and the judgement set included), and "And the Books
# were opened" (pp. 103-190). The edition cuts it into chapters at Bunyan's own turns ("Having
# thus in few words ...", "The second Book that will be opened ..."), titled in his words.

import runpy as _runpy
from pathlib import Path

import layout

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True        # the fgbooks template sets #quote as a block, no marks
SMALLCAPS = "smallcaps"
DROP_CAP_CASE = True      # "MY Discourse", "THE Apostle", "THough": the print's drop capitals
EXPAND_ETC = True         # "&c." -> "etc.", as on the rest of the shelf
ITALIC_SENTENCE_QUIRK = False
TYPST_ENUM = None
OUTLINE_MARKS = True     # the outline marks layout (EDITION-RULES 4)

# The title page is the print's, not the edition's (EDITION-RULES 6).
SKIP_DIVISIONS = {"title_page"}

_here = Path(__file__).parent
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(_here / "nouns.py"))["LOWERCASE_COMMON_NOUNS"]
GAP_FIXES = _runpy.run_path(str(_here / "gap_fixes.py"))["GAP_FIXES"]
SPELLING = _runpy.run_path(str(_here / "spelling_book.py"))["SPELLING"]

# Each chapter: its file, its title (Bunyan's words where he names the matter), and the
# printed opening of its first paragraph (None: the start of its printed division).
FILES = [
    ("ch01-the-text-opened.typ", "The Text Opened", None),
    ("ch02-the-truth-of-the-resurrection.typ", "The Truth of the Resurrection of the Just",
     "Having thus in few words opened this Scripture"),
    ("ch03-the-manner-of-the-resurrection-of-the-just.typ",
     "The Manner of the Resurrection of the Just", None),
    ("ch04-the-saints-account.typ", "The Saints Give Their Account",
     "Now when the Saints are raised, as ye have heard"),
    ("ch05-the-saints-reward.typ", "The Reward of the Saints",
     "Having thus in brief shewed you something concerning the Resurrection of the Saints"),
    ("ch06-the-resurrection-of-the-wicked.typ", "The Resurrection of the Wicked",
     "Having gone thus far, I shall now come to the second part of the Text"),
    ("ch07-the-manner-of-the-resurrection-of-the-wicked.typ",
     "The Manner of the Resurrection of the Wicked",
     "Having in the first place shewed you, that the wicked must arise"),
    ("ch08-the-book-of-the-creatures.typ", "The Book of the Creatures", None),
    ("ch09-the-book-of-gods-remembrance.typ", "The Book of God’s Remembrance",
     "The second Book that will be opened at this day"),
    ("ch10-the-book-of-the-law.typ", "The Book of the Law",
     "The third Book that will at this day be opened"),
    ("ch11-the-witnesses.typ", "The Witnesses",
     "Now when these three Books are thus opened"),
    ("ch12-the-book-of-life.typ", "The Book of Life",
     "But now to take away al"),
    ("ch13-the-sentence.typ", "The Sentence",
     "Thus then the Books being opened, the Laws read"),
    ("ch14-the-final-conclusion.typ", "The Final Conclusion of the Whole World",
     "Thus then, the judgement being over"),
]


def _text(el):
    return " ".join(layout.printed_text(el).split())


def _duplicates(root):
    """Pages the microfilm photographed twice; the TCP marks the second copy as a gap."""
    return root.findall(f".//{T}body//{T}gap[@reason='duplicate']")


def SKIP_BLOCKS(root):
    return _duplicates(root)


def LAYOUT(root):
    """Bunyan's address to the reader, then the treatise's three printed divisions run together
    and cut at the openings above. The text (Acts 24:14-15), printed under the treatise's title,
    is set off under the first chapter's title; "And the Books were opened.", the third
    division's printed head, under the eighth's."""
    divs = layout.top_divs(root)
    ded = next(d for d in divs if d.get("type") == "dedication")
    text = next(d for d in divs if d.get("type") == "text")
    part = next(d for d in text if layout.local(d) == "div")
    section = next(d for d in part if layout.local(d) == "div")
    flat = ([b for b in layout.sections(text) if b is not part]
            + [b for b in layout.sections(part) if b is not section]
            + layout.sections(section))
    starts = {0: 0, 2: flat.index(layout.sections(part)[0]),
              7: flat.index(layout.sections(section)[0])}
    for k, (_, _, opening) in enumerate(FILES):
        if opening is not None:
            hits = [i for i, b in enumerate(flat) if _text(b).startswith(opening)]
            assert len(hits) == 1, (opening, hits)
            starts[k] = hits[0]
    at = [starts[k] for k in range(len(FILES))]
    assert at == sorted(at), at
    files = [{"file": "to-the-reader.typ", "title": "To the Reader", "parts": layout.sections(ded)}]
    for k, (name, title, _) in enumerate(FILES):
        files.append({"file": name, "title": title,
                      "parts": flat[at[k]:at[k + 1] if k + 1 < len(at) else len(flat)]})
    files[1]["subtitle"] = next(h for h in text.findall(f"{T}head") if h.get("type") == "sub")
    files[1]["subtitle_rend"] = "inset"
    files[8]["subtitle"] = section.find(f"{T}head")
    return files


REPORT_NOTES = []

# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "The Resurrection of the Dead and Eternal Judgment", "author": "John Bunyan",
        "file": "the-resurrection-of-the-dead.epub", "front": "ebook-front.html",
        "cover": "cover.typ",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "the-resurrection-of-the-dead-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["the-resurrection-of-the-dead.typ", "the-resurrection-of-the-dead-modern.typ"]
