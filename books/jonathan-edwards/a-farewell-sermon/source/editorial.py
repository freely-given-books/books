# Editorial settings for Jonathan Edwards, A Farewell Sermon (Boston: S. Kneeland, 1751), preached
# at Northampton on 2 Cor 1:14, June 22, 1750, with his own preface. Read by build_tei.py,
# tei_extract.py and ./fgb.
import layout
import runpy as _runpy
from pathlib import Path

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"
OPENING_SMALLCAPS = "words"
DROP_CAP_CASE = True
KEEP_DOUBLED_ETH = True
# Edwards's capitalized nouns (the other sermons' list) and this sermon's own
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(Path(__file__).parent / "nouns.py"))["LOWERCASE_COMMON_NOUNS"] | {
    "acts", "administrations", "admision", "admission", "admonition", "adorning", "adult", "advice", "aims",
    "aliens", "approach", "article", "assembly", "assessors", "attendance", "bellows", "betrustment", "burdens",
    "candidate", "candidates", "candour", "capacities", "captives", "carelessness", "cavil", "censures", "chariots",
    "christless", "church's", "compleatness", "concerns", "conditions", "confusions", "congregations",
    "consummation", "contentions", "contests", "council", "countries", "debate", "decision", "decorum",
    "discharge", "disorder", "dispute", "disputes", "dissentions", "doctrinal", "draughts", "empires",
    "encroachments", "equity", "errand", "explications", "extract", "farewel-sermon", "felicity", "fidelity",
    "firmament", "founder", "frolicking", "gap", "generations", "gentlemen", "graceless", "guide", "helps",
    "horsemen", "impartiality", "impurity", "inattentiveness", "individual", "infallible", "infection", "injury",
    "interviews", "leave", "levity", "liberties", "maintenance", "measures", "meeting", "meetings",
    "meeting-house", "memory", "messages", "ministrations", "misrepresentation", "misrepresentations", "monarchs",
    "morals", "motives", "negotiation", "nought", "nurture", "offence", "orders", "painfulness", "parent",
    "parting", "people's", "pieces", "possibility", "prime", "prisoners", "proceeding", "proceedings", "professour",
    "professours", "prophet's", "prudence", "punishments", "pupil", "quick", "rashness", "readers", "reflections",
    "regardlesness", "regulation", "relief", "reserves", "revolutions", "saintship", "sedateness", "sermon",
    "sett", "settlement", "snares", "societies", "solicitude", "space", "standing", "stead", "stewardship",
    "support", "teeth", "tenets", "tenour", "term", "torrent", "towns", "transactions", "treatment", "tribunal",
    "vainglory", "wedding", "writ", "writing",
    # the modern spelling of a word SPELLING changes first
    "behavior", "completeness", "dissensions", "drafts", "endeavors", "falsehood", "favor", "honor", "inquiry",
    "inquiries", "labor", "labors", "neighbors", "offense", "pretenses", "regardlessness", "savor", "set"}
# old spellings and elided forms in their plain modern American form (EDITION-RULES 3)
SPELLING = {
    "thô": "though", "althô": "although", "tho'": "though", "altho'": "although", "thro'": "through",
    "thoro'ly": "thoroughly", "publick": "public", "publickly": "publicly", "agreable": "agreeable",
    "alass": "alas", "admision": "admission", "compleatness": "completeness",
    "compleatly": "completely", "compleat": "complete", "dissentions": "dissensions", "draughts": "drafts",
    "earnesty": "earnestly", "exceding": "exceeding", "excell": "excel", "farewel-sermon": "farewell sermon",
    "falshood": "falsehood", "grevious": "grievous", "holyness": "holiness", "melancholly": "melancholy",
    "meerly": "merely", "partiticularly": "particularly", "perswade": "persuade", "perswaded": "persuaded",
    "preceeding": "preceding", "priviledges": "privileges", "professour": "professor", "professours": "professors",
    "regardlesness": "regardlessness", "rejoyce": "rejoice", "rejoycing": "rejoicing", "sett": "set",
    "surprizing": "surprising", "tenour": "tenor", "wandring": "wandering", "threatning": "threatening",
    "threatnings": "threatenings", "extream": "extreme", "enquiry": "inquiry", "enquire": "inquire",
    "enquiries": "inquiries", "loth": "loath", "behaviour": "behavior", "behaviours": "behaviors", "candour": "candor",
    "endeavour": "endeavor", "endeavours": "endeavors", "endeavoured": "endeavored", "errours": "errors",
    "errour": "error", "favour": "favor", "honour": "honor", "neighbours": "neighbors", "labour": "labor",
    "labours": "labors", "laboured": "labored", "labouring": "laboring", "saviour": "Savior", "savour": "savor",
    "offence": "offense", "pretences": "pretenses", "skilful": "skillful", "skilfully": "skillfully",
    "thoroly": "thoroughly", "judgement": "judgment", "inferiour": "inferior", "vertue": "virtue",
    "remembring": "remembering", "administred": "administered", "foremention'd": "forementioned",
    "accomplish'd": "accomplished", "administer'd": "administered", "aim'd": "aimed", "appear'd": "appeared",
    "counsel'd": "counseled", "determin'd": "determined", "endeavour'd": "endeavored",
    "enlighten'd": "enlightened", "entertain'd": "entertained", "establish'd": "established",
    "esteem'd": "esteemed", "express'd": "expressed", "fear'd": "feared", "finish'd": "finished",
    "join'd": "joined", "maintain'd": "maintained", "occasion'd": "occasioned", "open'd": "opened",
    "pass'd": "passed", "preach'd": "preached", "publish'd": "published", "receiv'd": "received",
    "remember'd": "remembered", "seal'd": "sealed", "seem'd": "seemed", "sweeten'd": "sweetened",
    "new-england": "New England", "new-testament": "New Testament", "salem-village": "Salem Village"}
QUOTE_START_CASE = True
ITALIC_SENTENCE_QUIRK = False
# The half-title and title page are the print's (EDITION-RULES 6); the leaf's "Advertisement" is
# the bookseller's notice of An Humble Inquiry, not part of Edwards's text.
SKIP_DIVISIONS = {"half_title", "title_page", "publishers_advertisement"}


def _opened(part):
    """The letter to Mr. Clark (a floatingText) part by part, so that its date line stands on a
    line of its own, as printed (p. v)."""
    body = part.find(f"{T}body") if part.tag == f"{T}floatingText" else None
    return [part] if body is None else [x for x in body if isinstance(x.tag, str)]


def LAYOUT(root):
    """Edwards's preface, then the sermon in one file."""
    divs = {d.get("type"): d for d in root.iter(f"{T}div")}
    return [{"file": "preface.typ", "title": "The Preface",
             "parts": [x for p in layout.sections(divs["preface"]) for x in _opened(p)]},
            {"file": "sermon.typ", "title": "A Farewell Sermon",
             "parts": [b for b in layout.sections(divs["sermon"]) if b not in SKIP_BLOCKS(root)]}]


def SKIP_BLOCKS(root):
    """The printed word APPLICATION on its own line: the edition's heading there carries it."""
    return [p for p in root.iter(f"{T}p") if "".join(p.itertext()).strip() == "APPLICATION."]


# the main parts Edwards announces, as edition headings in his words: the outline under them runs
# three levels deep (EDITION-RULES 4)
EDITION_HEADINGS = True
OUTLINE_MARKS = True

EPUB = {"title": "A Farewell Sermon", "author": "Jonathan Edwards",
        "file": "a-farewell-sermon.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "a-farewell-sermon-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["a-farewell-sermon.typ", "a-farewell-sermon-modern.typ"]

# The TCP's one illegible place, read on the page image of the same printing.
GAP_FIXES = {
    0: ("5", "high", "p. 24 (scan 1751 p. 34): '1 Cor. iv. 15.' plain on the page; the words quoted are 1 Cor 4:15", "#editor"),
}
