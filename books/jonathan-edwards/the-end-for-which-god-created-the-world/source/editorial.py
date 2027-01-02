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
# the words the print sets in capitals for emphasis
SMALLCAPS_PHRASES = [
    'diffuſe his own [FULNESS], which we',
    'is the Lord, [TO THE GLORY OF GOD THE FATHER]". So God\'s',
    'the adoption of children,—[TO THE PRAISE OF THE GLORY OF HIS GRACE]". And in',
    'we ſhould be [TO THE PRAISE OF HIS GLORY], who firſt',
    'the purchaſed poſſeſſion, [UNTO THE PRAISE OF HIS GLORY]". The ſame',
    'of many, redound [TO THE GLORY OF GOD]',
    'redeemed Jacob, and [GLORIFIED HIMSELF] in Iſrael."',
    'and I will [BE GLORIFIED], ſaith the',
    'in him amen, [TO THE GLORY OF GOD] by us."',
    'be filled with [THE GLORY OF JEHOVAH]. Becauſe all',
    'and I WILL [BE GLORIFIED] in the',
    "ſpeak of God's [PRAISE], in many",
    'providence, was called [PRAISE], with reference',
    "ſpoken of as [THEIR'S]. 1 Cor.",
    'firſt, with the [GLORY OF GOD]',
    'in the phraſe, [THE GLORY OF GOD], as we',
    'and comprehenſively called, [THE GLORY OF GOD;] by which',
]
# the opening word in small capitals, a numeral opening a point not
OPENING_SMALLCAPS = "words"
# a decorated initial and its word printed in capitals ("HAving") set as a word (Having)
DROP_CAP_CASE = True
# This printing hardly capitalizes common nouns; these few are lowered. The other Edwards books' nouns.py
# is not used: it lists he, him, thou. "Being" keeps the print's capital (divine Being, Being in general).
LOWERCASE_COMMON_NOUNS = {"affair", "explanations", "containing", "terms", "position", "positions", "reason",
                          "things", "sermon", "love", "good", "world", "scripture"}
# old spellings and elided forms in their plain modern American form (EDITION-RULES 3); contractions
# ('tis, can't, don't) stay
SPELLING = {
    "administred": "administered", "admiting": "admitting", "agreable": "agreeable", "disagreable": "disagreeable",
    "alledged": "alleged", "altho'": "although", "appostleship": "apostleship", "atchievements": "achievements",
    "behaviour": "behavior", "bro't": "brought", "centering": "centering", "cheif": "chief", "cheifly": "chiefly",
    "chuse": "choose", "chusing": "choosing", "colour": "color", "compleat": "complete", "compleatly": "completely",
    "compleating": "completing", "compleatness": "completeness", "condescention": "condescension",
    "convassing": "canvassing", "desireable": "desirable", "dishonourable": "dishonorable", "encrease": "increase",
    "endeavour": "endeavor", "endeavours": "endeavors", "engagedness": "engagedness", "enquire": "inquire",
    "enquired": "inquired", "enquiries": "inquiries", "enquiry": "inquiry", "enterprize": "enterprise",
    "entring": "entering", "expresly": "expressly", "extream": "extreme", "extreamly": "extremely",
    "favour": "favor", "favourable": "favorable", "fulfil": "fulfill", "fulfilment": "fulfillment",
    "fulness": "fullness", "gratifyed": "gratified", "harrangues": "harangues", "hindred": "hindered",
    "honour": "honor", "honourable": "honorable", "illustrous": "illustrious", "immensly": "immensely",
    "inferiour": "inferior", "injoyment": "enjoyment", "intire": "entire", "intirely": "entirely",
    "labour": "labor", "labours": "labors", "lustre": "luster", "marvellous": "marvelous", "meer": "mere",
    "meerly": "merely", "ministring": "ministering", "ownselves": "own selves", "perfer": "prefer",
    "pharoah": "Pharaoh", "practise": "practice", "practising": "practicing", "preceeding": "preceding",
    "publick": "public", "recompence": "recompense", "reconcileable": "reconcilable", "refered": "referred",
    "rejoyce": "rejoice", "rejoyces": "rejoices", "rejoycing": "rejoicing", "rendred": "rendered",
    "satisfyed": "satisfied", "saviour": "savior", "shew": "show", "shew'd": "showed", "shewed": "showed",
    "shewedst": "showedst", "sheweth": "showeth", "shewing": "showing", "shewn": "shown", "shews": "shows",
    "straitned": "straitened", "straitway": "straightway", "strengthned": "strengthened", "supream": "supreme",
    "supreamly": "supremely", "supreamely": "supremely", "therefere": "therefore", "tho'": "though",
    "thoro'ly": "thoroughly", "tho't": "thought", "thro'": "through", "threatnings": "threatenings",
    "vertue": "virtue", "vertuous": "virtuous", "wherin": "wherein", "offence": "offense", "esaias": "Esaias",
    "ezekiels": "Ezekiel's", "unintelligible": "unintelligible", "shou'd": "should", "wou'd": "would",
    "cou'd": "could", "answer'd": "answered", "attain'd": "attained", "call'd": "called", "conceiv'd": "conceived",
    "concern'd": "concerned", "confin'd": "confined", "conform'd": "conformed", "consider'd": "considered",
    "design'd": "designed", "determin'd": "determined", "displeas'd": "displeased", "esteem'd": "esteemed",
    "express'd": "expressed", "govern'd": "governed", "hinder'd": "hindered", "look'd": "looked",
    "mention'd": "mentioned", "observ'd": "observed", "obtain'd": "obtained", "order'd": "ordered",
    "priz'd": "prized", "profan'd": "profaned", "quicken'd": "quickened", "refer'd": "referred",
    "resolv'd": "resolved", "retain'd": "retained", "reveal'd": "revealed", "seem'd": "seemed",
    "sketch'd": "sketched", "suppos'd": "supposed"}
EXPAND_ETC = True
QUOTE_START_CASE = True
ITALIC_SENTENCE_QUIRK = False
GAP_FIXES = _runpy.run_path(str(_here / "gap_fixes.py"))["GAP_FIXES"]

# The print's own title page and contents are not reproduced (EDITION-RULES 6); its errata are
# applied in the reading text.
SKIP_DIVISIONS = {"title_page", "errata", "table_of_contents"}

# The headings are the 1765 printing's own: the title over each section, which its contents list repeats
# (Chapter I, Section II stands longer over the section than in the list; the longer form is kept). The
# short form, for the running head and the contents, is the edition's, in Edwards's words.
SECTIONS = {
    1: [("Some things observed in general, which reason dictates", "What Reason Dictates in General"),
        ("Some farther observations concerning those things which reason leads us to suppose God aimed at in the "
         "creation of the world, showing particularly what things that are absolutely good, are actually the "
         "consequence of the creation of the world", "What Reason Supposes God Aimed At"),
        ("Wherein it is considered how, on the supposition of God’s making the forementioned things his last end, "
         "he manifests a supreme and ultimate regard to himself in all his works", "God’s Supreme Regard to Himself"),
        ("Some objections considered which may be made against the reasonableness of what has been said of God’s "
         "making himself his last end", "Some Objections Considered")],
    2: [("The scriptures represent God as making himself his own last end in the creation of the world",
         "God Makes Himself His Own Last End"),
        ("Wherein some positions are advanced concerning a just method of arguing in this affair, from what we find "
         "in holy scriptures", "A Just Method of Arguing"),
        ("Particular texts of scripture, that show that God’s glory is an ultimate end of the creation",
         "God’s Glory an Ultimate End"),
        ("Places of scripture that lead us to suppose, that God created the world for his name, to make his "
         "perfections known; and that he made it for his praise", "For His Name and for His Praise"),
        ("Places of scripture from whence it may be argued, that communication of good to the creature, was one "
         "thing which God had in view, as an ultimate end of the creation of the world", "Communication of Good to the Creature"),
        ("Wherein is considered what is meant by the glory of God, and the name of God in scripture, when spoken of "
         "as God’s end in his works", "The Glory and the Name of God"),
        ("Showing that the ultimate end of the creation of the world, is but one, and what that one end is",
         "The Ultimate End Is But One")],
}
CHAPTERS = {1: "Wherein is considered, what reason teaches concerning this affair",
            2: "Wherein it is inquired, what is to be learned from holy scriptures, concerning God’s last end in the "
               "creation of the world"}
# the same titles in the Modern English edition (its print file has them too)
CHAPTERS_MODERN = {1: "In which it is considered what reason teaches concerning this matter",
                   2: "In which it is asked what is to be learned from the holy scriptures concerning God’s last end in "
                      "the creation of the world"}
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII"]


def _dissertations(root):
    return [d for d in layout.top_divs(root) if d.get("type") == "dissertation"]


def _chapters(root):
    return [d for d in _dissertations(root)[0].findall(f"{T}div") if d.get("type") == "chapter"]


def _sections(root):
    """(chapter, section, title, blocks): the printed section title is its second head or its first paragraph."""
    for c, chapter in enumerate(_chapters(root), 1):
        divs = chapter.findall(f"{T}div")
        assert len(divs) == len(SECTIONS[c])
        for n, div in enumerate(divs, 1):
            heads, blocks = div.findall(f"{T}head"), layout.sections(div)
            title = heads[1] if len(heads) > 1 else blocks.pop(0)
            yield c, n, title, blocks


def LAYOUT(root):
    """The 1765 editor's preface; the introduction; the two chapters, one file for each section."""
    preface = next(d for d in layout.top_divs(root) if d.get("type") == "preface")
    intro = next(d for d in _dissertations(root)[0].findall(f"{T}div") if d.get("type") == "introduction")
    files = [{"file": "preface.typ", "title": "The Preface to the Two Dissertations", "parts": layout.sections(preface)},
             {"file": "introduction.typ", "title": "Introduction", "subtitle": intro.findall(f"{T}head")[1],
              "parts": layout.sections(intro)}]
    for c, n, _, blocks in _sections(root):
        long, short = SECTIONS[c][n - 1]
        files.append({"file": f"chapter-{c}/section-{n}.typ", "title": f"Section {ROMAN[n - 1]}. {long}", "short": short,
                      "part": f"Chapter {ROMAN[c - 1]}. {CHAPTERS[c]}" if n == 1 else None,
                      "part_modern": f"Chapter {ROMAN[c - 1]}. {CHAPTERS_MODERN[c]}" if n == 1 else None,
                      "parts": blocks})
    return files


def SKIP_BLOCKS(root):
    """The second dissertation, the printed close of the first, and the section titles printed as a first
    paragraph: the edition's headings carry them, word for word."""
    return [_dissertations(root)[1]] + list(root.iter(f"{T}trailer")) + [t for _, _, t, _ in _sections(root)]


OUTLINE_MARKS = True

EPUB = {"title": "The End for Which God Created the World", "author": "Jonathan Edwards",
        "file": "the-end-for-which-god-created-the-world.epub", "front": "ebook-front.html", "cover": "cover.typ",
        "toc_depth": 3, "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "the-end-for-which-god-created-the-world-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["the-end-for-which-god-created-the-world.typ", "the-end-for-which-god-created-the-world-modern.typ"]
