# Editorial settings for Jonathan Edwards, A Divine and Supernatural Light, Immediately Imparted
# to the Soul by the Spirit of God, Shown to be both a Scriptural, and Rational Doctrine (Boston,
# 1734), a sermon preached at Northampton on Matt 16:17, with his preface to the people of his
# church. Read by build_tei.py, tei_extract.py and ./fgb.
#
# The orig layer is the only printing in Edwards's lifetime (Boston: S. Kneeland and T. Green,
# 1734; Evans 3768) as Evans-TCP N03122 keys it, kept untouched in N03122.tcp.xml (EDITION-RULES
# 1). No free scan of the 1734 printing was found (the Evans images are Readex's); the best early
# printing with a free scan is the posthumous Boston reprint by Manning & Loring [c.1795], which
# has the sermon but not the preface or the hymn. Its page images settle the sermon's gaps.

import layout
import runpy as _runpy
from pathlib import Path

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"
# the opening word in small capitals, numerals not
OPENING_SMALLCAPS = "words"
# a decorated initial and its word printed in capitals ("CHRIST says") set as a word
DROP_CAP_CASE = True
# Edwards's capitalized nouns (Religious Affections' and God Glorified's list) and this sermon's own
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(Path(__file__).parent / "nouns.py"))["LOWERCASE_COMMON_NOUNS"] | {
    # this sermon's own capitalized nouns, read 2026-11-21
    "acts", "agreement", "arguings", "author", "believeth", "blessing", "capacities", "candour", "close",
    "common", "deluge", "edification", "embroidering", "eternal", "experienced", "faculties", "fairy",
    "fishermen", "force", "glorious", "gloriousness", "godlike", "gradation", "indirectly", "inference",
    "inferring", "intenseness", "invention", "inventors", "joyful", "judging", "knowlege", "knowledge",
    "light", "lot", "mode", "mothers", "orders", "oversight", "pieces", "prejudices", "print", "province",
    "prudence", "ratiocination", "ratiociation", "readers", "reason", "remarkable", "resort", "reveal",
    "romance", "sciences", "sea", "stage", "stories", "studies", "supernatural", "symphonize", "taste",
    "unfashionableness", "weather", "whimsy", "writing"}
# A quotation's first word (an italic run of 5 words or more) keeps its printed capital.
QUOTE_START_CASE = True
ITALIC_SENTENCE_QUIRK = False
# The title page is the print's (EDITION-RULES 6). The hymn on the last page ("Taken from the
# Excellent Dr. Watts's Hymns", Luke 10:21-22) is the printer's filler, Watts's not Edwards's, and
# no later printing carries it: left out of the draft, a question for the editor (Vikunja).
SKIP_DIVISIONS = {"title_page", "poem"}


def LAYOUT(root):
    """Edwards's preface, then the sermon in one file."""
    divs = {d.get("type"): d for d in root.iter(f"{T}div")}
    return [{"file": "preface.typ", "title": "The Preface",
             "parts": layout.sections(divs["preface"])},
            {"file": "sermon.typ", "title": "A Divine and Supernatural Light",
             "parts": layout.sections(divs["sermon"])}]


# the four parts Edwards announces (I., II., III., the improvement) as edition headings, in his
# words, so the outline under each stays within four levels (EDITION-RULES 4)
EDITION_HEADINGS = True
OUTLINE_MARKS = True

EPUB = {"title": "A Divine and Supernatural Light", "author": "Jonathan Edwards",
        "file": "a-divine-and-supernatural-light.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "a-divine-and-supernatural-light-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["a-divine-and-supernatural-light.typ", "a-divine-and-supernatural-light-modern.typ"]

# Every gap of the TCP, read from page images (EDITION-RULES 2). No free scan of the 1734
# printing exists, so the sermon's gaps (27-99) were read on the best early printing with a free
# scan, the Manning & Loring Boston reprint [c.1795] (work/divine-and-supernatural-light/scan-1795),
# by two independent full reads that agree on every gap. The preface (1-26) is not in that reprint
# nor in any later text found: its gaps are filled by sense, medium or low certainty, for the
# editor to check against a copy of the 1734 (Vikunja). Gap 0 is on the title page (not printed).
GAP_FIXES = {
    1: ('m', 'high', 'I Am sensible (the decorated initial I, then A·m); read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    2: ('m', 'high', 'my consenting; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    3: ('n', 'high', 'consenting; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    4: ('nt', 'high', 'consenting (the gap marks one letter; the word needs two); read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    5: ('', 'high', 'fol-lowing: the mark is the line-end hyphen, no letter lost; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    6: ('mine should', 'high', 'the following Discourse of mine should be published; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    7: ('n', 'high', 'needs Excuse; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    8: ("don't", 'high', "yet don't think it worth the while; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)", '#editor'),
    9: ('m', 'high', 'for me; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    10: ('here,', 'high', 'for me, here, to excuse my self; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    11: ('h', 'high', 'how much I was urged; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    12: ("prevail'd", 'high', "I was prevail'd with; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)", '#editor'),
    13: ('from an Aim', 'high', 'and from an Aim at promoting; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    14: ('n', 'high', 'Religion; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    15: ('I apprehend', 'high', 'for such things, I apprehend, ordinarily; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    16: ('R', 'high', 'Readers; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    17: ('Design', 'high', 'the Author, and his Design; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    18: ('s', 'high', 'this Sermon is printed; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    19: ('t', 'high', 'to read it; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    20: ('u', 'high', 'upon; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    21: ('u', 'high', 'Candour; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    22: ('l', 'high', 'Flock; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    23: ('o', 'high', 'out of Mode; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    24: ('t', 'high', 'has cast my Lot; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    25: ('w', 'high', "own'd; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)", '#editor'),
    26: ('t', 'high', 'that I have had; read in the University of Nebraska edition (Electronic Texts in American Studies 57, ed. Smolinski), set from the 1734 first edition (2027-01-02)', '#editor'),
    27: ('had ', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-03); two independent reads agree', '#editor'),
    28: ('t', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-03); two independent reads agree', '#editor'),
    29: ('he', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-03); two independent reads agree', '#editor'),
    30: ('he', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-03); two independent reads agree', '#editor'),
    31: ('r', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-03); two independent reads agree', '#editor'),
    32: ('Simon', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-04); two independent reads agree', '#editor'),
    33: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-04); two independent reads agree', '#editor'),
    34: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-05); two independent reads agree', '#editor'),
    35: ('t', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-05); two independent reads agree', '#editor'),
    36: ('r', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-06); two independent reads agree', '#editor'),
    37: ('abit', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-06); two independent reads agree', '#editor'),
    38: ('xer', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-06); two independent reads agree', '#editor'),
    39: ('Principle', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-06); two independent reads agree', '#editor'),
    40: ('i', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-06); two independent reads agree', '#editor'),
    41: ('ples', 'high', "read on the Manning & Loring reprint [c.1795] (work scan-1795 s-06); two independent reads agree; 'Principles' (3 marks, 4 letters)", '#editor'),
    42: ('assisted', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-06); two independent reads agree', '#editor'),
    43: ('and fully,', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-06); two independent reads agree', '#editor'),
    44: ('a', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-06); two independent reads agree', '#editor'),
    45: ('.', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-06); two independent reads agree', '#editor'),
    46: ('int', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-06); two independent reads agree', '#editor'),
    47: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-09); two independent reads agree', '#editor'),
    48: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-09); two independent reads agree', '#editor'),
    49: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-09); two independent reads agree', '#editor'),
    50: ('sense', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-09); two independent reads agree', '#editor'),
    51: ('Former', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-09); two independent reads agree', '#editor'),
    52: ('a', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-09); two independent reads agree', '#editor'),
    53: ('t', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-09); two independent reads agree', '#editor'),
    54: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-09); two independent reads agree', '#editor'),
    55: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-09); two independent reads agree', '#editor'),
    56: ('due', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-10); two independent reads agree', '#editor'),
    57: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-10); two independent reads agree', '#editor'),
    58: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-10); two independent reads agree', '#editor'),
    59: ('ri', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-10); two independent reads agree', '#editor'),
    60: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-10); two independent reads agree', '#editor'),
    61: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-10); two independent reads agree', '#editor'),
    62: ('th', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-10); two independent reads agree', '#editor'),
    63: ('c', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-10); two independent reads agree', '#editor'),
    64: ('d', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-10); two independent reads agree', '#editor'),
    65: ('t', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-12); two independent reads agree', '#editor'),
    66: ('a', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-13); two independent reads agree', '#editor'),
    67: ('e', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-13); two independent reads agree', '#editor'),
    68: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-13); two independent reads agree', '#editor'),
    69: ('e', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-13); two independent reads agree', '#editor'),
    70: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-14); two independent reads agree', '#editor'),
    71: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-14); two independent reads agree', '#editor'),
    72: ('d', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-14); two independent reads agree', '#editor'),
    73: ('H', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-14); two independent reads agree', '#editor'),
    74: ('I am come', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-14); two independent reads agree', '#editor'),
    75: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-14); two independent reads agree', '#editor'),
    76: ('could', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-15); two independent reads agree', '#editor'),
    77: ('es', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-15); two independent reads agree', '#editor'),
    78: ('adds', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-15); two independent reads agree', '#editor'),
    79: ('ye', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-15); two independent reads agree', '#editor'),
    80: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-15); two independent reads agree', '#editor'),
    81: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-15); two independent reads agree', '#editor'),
    82: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-15); two independent reads agree', '#editor'),
    83: ('i', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-15); two independent reads agree', '#editor'),
    84: ('Glory', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-16); two independent reads agree', '#editor'),
    85: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-17); two independent reads agree', '#editor'),
    86: ('ei', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-17); two independent reads agree', '#editor'),
    87: ('les', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-18); two independent reads agree', '#editor'),
    88: ('Gift', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-18); two independent reads agree', '#editor'),
    89: ('t', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-18); two independent reads agree', '#editor'),
    90: ('m', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-18); two independent reads agree', '#editor'),
    91: ('t', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-18); two independent reads agree', '#editor'),
    92: ('as', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-19); two independent reads agree', '#editor'),
    93: ('ned', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-19); two independent reads agree', '#editor'),
    94: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-19); two independent reads agree', '#editor'),
    95: ('I', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-19); two independent reads agree', '#editor'),
    96: ('r', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-20); two independent reads agree', '#editor'),
    97: ('ll', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-20); two independent reads agree', '#editor'),
    98: ('a', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-20); two independent reads agree', '#editor'),
    99: ('o', 'high', 'read on the Manning & Loring reprint [c.1795] (work scan-1795 s-20); two independent reads agree', '#editor'),
}

# Slips of the TCP text corrected in the reading edition, found by two full reads against the
# c.1795 reprint (work/divine-and-supernatural-light/read): recorded as emendations, not
# spellings (colophon EMENDATION_PAIRS). Without the 1734 images it is not known whether each is
# the 1734 printer's or the transcriber's, so the as-printed layer keeps the TCP's reading.
EMENDATION_PAIRS = {("be", "he"), ("sew", "few"), ("then", "thou"), ("his", "this"), ("pen", "open"),
                    ("sorth", "forth"), ("ratiociation", "ratiocination")}
