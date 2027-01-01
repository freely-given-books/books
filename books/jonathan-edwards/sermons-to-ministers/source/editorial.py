# Editorial settings for four sermons of Jonathan Edwards to and about ministers, 1743-1750:
# The Great Concern of a Watchman for Souls (1743, with the Charge given by Mr. Hopkins that was
# printed after it), The True Excellency of a Minister of the Gospel (1744), The Church's Marriage
# to Her Sons, and to Her God (1746) and Christ the Great Example of Gospel Ministers (1750).
# N05154 (1750) is the base file; the others are added beside it (N05154.supplied.xml). Read by
# build_tei.py, tei_extract.py and ./fgb.
import layout
import runpy as _runpy
from pathlib import Path

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"
OPENING_SMALLCAPS = "words"
DROP_CAP_CASE = True
KEEP_DOUBLED_ETH = True
QUOTE_START_CASE = True
ITALIC_SENTENCE_QUIRK = False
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
# and the other nouns these four sermons capitalize
LOWERCASE_COMMON_NOUNS |= {
    "accommodations", "account", "adoration", "adulteress", "alacrity", "alien", "altar", "ambassador",
    "ambassadors", "amusements", "apostasies", "applauses", "ardor", "armor", "astonishment", "atonement",
    "attorneys", "auditory", "avenger", "axe", "back-parts", "backwardness", "bag", "barns", "beginning",
    "beholders", "bishop", "bishops", "blemish", "bowl", "bracelets", "bridegroom", "bridegroom's",
    "brotherly-kindness", "builder", "burning", "callings", "calmness", "captive", "carcasses", "cares",
    "charge", "charges", "cheerfulness", "childhood", "chosen", "cleansing", "clothing", "co-worker",
    "co-workers", "coal", "coasts", "coats", "composures", "concomitant", "condescension", "conflicts",
    "conquerors", "constellation", "constraint", "consumption", "correction", "couple", "coworkers", "crowns",
    "crucifixion", "cruelty", "custody", "damsel", "debasement", "descent", "dew", "dirt", "disaster",
    "disciple's", "discipline", "disposal", "disrespect", "distraction", "drops", "dullness", "dust", "duty",
    "earthen", "embassy", "embraces", "employment", "employments", "emulation", "encouragements", "endeavor",
    "enemy's", "ensamples", "entertainments", "espousal", "espousal's", "eternal", "example", "excellency",
    "exchange", "exhortation", "expense", "fan", "fatuus", "fermentation", "fervency", "fervor", "figure",
    "floods", "floor", "fold", "follower", "forces", "forerunner", "fulfillment", "function", "furniture",
    "gainsayer", "gainsayers", "garden", "gems", "glorification", "gospel", "gospel's", "gravity", "grudges",
    "handling", "harbinger", "harm", "harvest", "heaved", "heavenly", "heavenly-mindedness", "helpfulness",
    "heretic", "hire", "honorableness", "householder", "husband", "husbandmen", "idolatries", "ignominy",
    "importunity", "imposition", "inadvertence", "indigencies", "inducement", "infusion", "innocence",
    "intelligence", "isles", "jailor", "jewel", "keeper", "keeping", "keys", "kindred", "king", "kingdom",
    "laborer", "lady", "lamb-like", "laughter", "laymen", "lieu", "life", "light", "lilies", "lily",
    "limitation", "linen", "linnen", "lodging", "long-suffering", "loves", "lucre", "luminaries", "luminary",
    "lumps", "man", "manners", "marriage", "mediators", "message", "messengers", "metonymy", "midst",
    "minister", "minister's", "ministers", "ministres", "minority", "miseries", "morn", "motive", "myrrh",
    "needle-work", "nostrils", "nourishment", "novice", "observance", "odor", "odors", "offerings",
    "officers", "offices", "offspring", "omnipotent", "onyx", "oracles", "ornaments", "overseer", "oversight",
    "owner", "oxen", "paradox", "participation", "pastor's", "pastoral", "penmen", "penuriousness",
    "perdition", "permission", "persuasives", "petition", "plants", "plenty", "plots", "plowmen", "pool",
    "posterity", "prayerfulness", "preaching", "preparations", "preservation", "presses", "pretense",
    "prison", "procurement", "produce", "pronoun", "prophet", "prophetical", "proxy", "purses", "queen",
    "raiment", "ransom", "rates", "readiness", "receivers", "regions", "relation", "remainder", "reproaches",
    "reproof", "requests", "resort", "rivals", "rose", "ruler", "sackcloth", "sailors", "sake", "sapphire",
    "saviors", "scandal", "scarcity", "scent", "scribe", "scribes", "scrip", "sea", "seats", "seraphims",
    "ships", "siege", "sinner's", "sobriety", "solemnities", "sons", "sort", "spears", "spice", "spouse",
    "stars", "statesmen", "staves", "steward", "steward's", "stewards", "store-house", "stores", "strangers",
    "strifes", "string", "studies", "subordination", "subsistence", "successor", "sucklings", "synagogues",
    "system", "teacher", "tithes", "travel", "treasury", "treaty", "tribute", "uncorruptness", "undertaking",
    "unfaithfulness", "unkindness", "unsuccessfulness", "valleys", "vehicle", "vehicles", "vigilance",
    "vindication", "vine-dressers", "vineyard", "virgin", "wages", "warning", "watchman", "watchmen",
    "weapon", "weeping", "willingly", "windows", "withdraw", "work's", "workman", "wrinkle"}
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
    "new-england": "New England", "new-testament": "New Testament", "salem-village": "Salem Village",
    "abhor'd": "abhorred", "antient": "ancient", "antients": "ancients", "apostacies": "apostasies", "ardour":
    "ardor", "armour": "armor", "ax": "axe", "back-parts": "back parts", "bro't": "brought",
    "brotherly-kindness": "brotherly kindness", "call'd": "called", "chearful": "cheerful", "chearfully":
    "cheerfully", "chearfulness": "cheerfulness", "chuses": "chooses", "cloathing": "clothing", "compar'd":
    "compared", "condescention": "condescension", "counselling": "counseling", "coveteous": "covetous",
    "deliver'd": "delivered", "dependant": "dependent", "disheartned": "disheartened", "disrepect":
    "disrespect", "drain'd": "drained", "duely": "duly", "encompass'd": "encompassed", "encounter'd":
    "encountered", "encreaseth": "increaseth", "endeavouring": "endeavoring", "enflamed": "inflamed",
    "enjoin'd": "enjoined", "enkindl'd": "enkindled", "enlightned": "enlightened", "enquired": "inquired",
    "envolved": "involved", "expence": "expense", "explain'd": "explained", "fail'd": "failed", "falslely":
    "falsely", "fervour": "fervor", "fill'd": "filled", "fir'd": "fired", "forborn": "forborne", "fulfil":
    "fulfill", "fulfil'd": "fulfilled", "fulfill'd": "fulfilled", "fulfilment": "fulfillment", "fulness":
    "fullness", "govern'd": "governed", "heretick": "heretic", "himseif": "himself", "honourable": "honorable",
    "honourableness": "honorableness", "honoured": "honored", "honouring": "honoring", "immensly": "immensely",
    "impowred": "empowered", "inexcuseable": "inexcusable", "inkindled": "enkindled", "intrusted": "entrusted",
    "jezabel": "Jezebel", "labourer": "laborer", "labourers": "laborers", "levelled": "leveled", "lightsom":
    "lightsome", "lillies": "lilies", "linnen": "linen", "marvellous": "marvelous", "meer": "mere", "mention'd":
    "mentioned", "needle-work": "needlework", "nought": "naught", "observ'd": "observed", "odour": "odor",
    "odours": "odors", "perswasives": "persuasives", "pocurement": "procurement", "pour'd": "poured",
    "practised": "practiced", "pretence": "pretense", "priviledge": "privilege", "prophecied": "prophesied",
    "prophesyed": "prophesied", "putrifying": "putrefying", "quarrelling": "quarreling", "rebeckah": "Rebekah",
    "reckon'd": "reckoned", "refer'd": "referred", "rejoyced": "rejoiced", "rejoyces": "rejoices", "rejoyceth":
    "rejoiceth", "render'd": "rendered", "repay'd": "repaid", "saviours": "saviors", "shou'd": "should",
    "store-house": "storehouse", "straitn'd": "straitened", "subtil": "subtle", "suffer'd": "suffered",
    "supream": "supreme", "temper'd": "tempered", "their's": "theirs", "thro'ly": "thoroughly", "thundrings":
    "thunderings", "tortur'd": "tortured", "transcendant": "transcendent", "traveller": "traveler",
    "travelling": "traveling", "tydings": "tidings", "tythes": "tithes", "unparallel'd": "unparalleled",
    "unskilful": "unskillful", "warm'd": "warmed", "whomsover": "whomsoever", "withold": "withhold", "woo'd":
    "wooed", "yeiding": "yielding"}
SKIP_DIVISIONS = {"half_title", "title_page"}
DIV_LEVELS = {"application": 3}

# the titles on the four title pages: the parts of the volume
WATCHMAN = "The Great Concern of a Watchman for Souls"
EXCELLENCY = "The True Excellency of a Minister of the Gospel"
MARRIAGE = "The Church’s Marriage to Her Sons, and to Her God"
EXAMPLE = "Christ the Great Example of Gospel Ministers"


def LAYOUT(root):
    """The four sermons in the order of their dates, one file each; the Charge printed with the first
    is a file of its own. The base file's sermon (1750) comes first in the TEI, the added ones after."""
    body = root.find(f".//{T}body")
    example, watchman, charge, excellency, marriage = [d for d in body if d.tag == f"{T}div"]
    return [
        {"file": "watchman.typ", "part": WATCHMAN, "title": "The Watchman’s Duty and Account",
         "parts": layout.sections(watchman)},
        {"file": "charge.typ", "title": "The Charge Given by the Rev. Mr. Hopkins of Springfield",
         "short": "The Charge Given by Mr. Hopkins", "parts": layout.sections(charge)},
        {"file": "excellency.typ", "part": EXCELLENCY, "title": "The True Excellency of a Gospel Minister",
         "parts": layout.sections(excellency)},
        {"file": "marriage.typ", "part": MARRIAGE, "title": MARRIAGE, "parts": layout.sections(marriage)},
        {"file": "example.typ", "part": EXAMPLE, "title": "Christ the Example of Ministers",
         "parts": layout.sections(example)},
    ]


def SKIP_BLOCKS(root):
    """The printed FINIS. after each sermon."""
    return [t for t in root.iter(f"{T}trailer")]


EDITION_HEADINGS = True
OUTLINE_MARKS = True

EPUB = {"title": "Sermons to Ministers", "author": "Jonathan Edwards",
        "file": "sermons-to-ministers.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "sermons-to-ministers-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["sermons-to-ministers.typ", "sermons-to-ministers-modern.typ"]

# The places the transcriptions could not read. Only the 1750 sermon has a free scan of its own
# printing; the other three are filled from the first collected editions that reprint them, in the
# first printing's spelling: D = Works, ed. Dwight (New York, 1830), vol. 7 (the 1743 sermon); W = Works
# (Worcester, 1809), vol. 8, and L = Works, ed. Williams and Parsons (Leeds, 1806), vol. 8 (the 1746
# sermon). Neither reprints Mr. Hopkins's Charge: its gaps rest on the verses it quotes, or stay open.
_P = "read on the page image of the same printing"
GAP_FIXES = {
    0: ("in", "high", f"p. 17, {_P}: 'Stars in Christ's Hand'", "#editor"),
    1: ("litt", "high", f"p. 26, {_P}: 'a little of your worldly Substance'", "#editor"),
    2: ("Minister", "high", f"p. 27, {_P}: 'well to support your Minister'", "#editor"),
    3: ("d", "high", f"p. 27, {_P}: 'and each one'", "#editor"),
    4: (" ea", "high", f"p. 27, {_P}: 'and each one'", "#editor"),
}


def _later(first, pages, witness, fills, low=()):
    """Gaps first, first+1, ... filled with the words of a later printing."""
    for i, letters in enumerate(fills, first):
        if letters is None:
            continue
        whole = len(letters) > 3 or " " in letters
        cert = "medium" if i in low else "high"
        why = (f"{witness}{pages.get(i, '')}" if whole or i in low else f"the letters missing from a word; the same word in {witness}{pages.get(i, '')}")
        GAP_FIXES[i] = (letters, cert, "not the first printing, no free scan of it: " + why, "#editor")


_D = "D (Dwight 1830, vol. 7)"
_later(5, {5: ", p. 179", 6: ", p. 180", 7: ", p. 180", 8: ", p. 180", 9: ", p. 180 and Eccl 12:7", 10: ", p. 180 and Eccl 12:7",
           11: ", p. 180", 12: ", p. 180", 13: ", p. 180", 14: ", p. 182", 15: ", p. 186", 16: ", p. 189", 17: ", p. 189",
           18: ", p. 191 and Matt 16:26", 19: ", pp. 191-192 and Ezek 33:3", 20: ", p. 192", 21: ", p. 193 and 1 Cor 9:13", 22: ", p. 193",
           23: ", p. 194", 24: ", p. 194", 25: ", p. 194", 26: ", p. 194 and Mal 3:9", 27: ", p. 195", 28: ", p. 196 and John 4:36"}, _D,
       ["t", "h", "from", "Body", "shall the Dust return to", "shall return unto", "Zech. 12. 1.", "he that", "indeed the",
        "the precious", "is", "t", "be!", "ofite", "he blow the", "o", "which", "well", "br", "e", "they had", "even", "rn",
        "unto Life eternal"])
_V = "not reprinted in the later editions; "
GAP_FIXES |= {
    29: ("s", "high", _V + "the word has one letter missing: 'assigns him his Business'", "#editor"),
    30: ("4. 17.", "high", _V + "the verse quoted is Col 4:17", "#editor"),
    31: ("b", "high", _V + "the verse quoted, 2 Tim 4:2: 'be instant'", "#editor"),
    32: ("t", "high", _V + "the verse quoted, 2 Tim 2:24: 'must not strive'", "#editor"),
    33: ("of", "high", _V + "the verse quoted, Eph 4:29: 'good to the use of edifying'", "#editor"),
    34: ("and", "medium", _V + "one word lost between 'Rule' and 'Government'; the Charge says of the same duty 'Authority and Government' (p. 49)", "#editor"),
    35: ("Withdraw your self", "low", _V + "the verse cited, 2 Thess 3:6, 'that ye withdraw yourselves from every brother that walketh disorderly', addressed here to one man; the exact words of the print are not known", "#editor"),
    36: ("disorderly", "medium", _V + "the verse cited, 2 Thess 3:6: 'that walketh disorderly'", "#editor"),
    37: ("co", "high", _V + "the word has two letters missing: 'continues impenitent'", "#editor"),
    38: ("lording", "medium", _V + "the verse quoted, 1 Pet 5:3: 'Neither as being lords over God's heritage'; 'not ... it over' asks for the participle", "#editor"),
    39: ("receive", "high", _V + "the verse quoted, 1 Pet 5:4: 'ye shall receive a crown of glory'", "#editor"),
}
_WL = "W (Worcester 1809, vol. 8) and L (Leeds 1806, vol. 8)"
_pp = {}
for _a, _b, _w, _l in [(40, 46, "315-316", "24-25"), (47, 47, "316", "25"), (48, 51, "318-319", "28"), (52, 56, "320-321", "29-31"),
                       (57, 62, "322-324", "31-33"), (63, 64, "326", "35"), (65, 69, "327-330", "36-38"), (70, 72, "332", "39"),
                       (73, 84, "333-334", "40"), (85, 91, "334-335", "41"), (92, 95, "337", "42"), (96, 99, "337", "42-43"),
                       (100, 107, "337", "43"), (108, 111, "338-340", "44-45"), (112, 117, "340-341", "45-46"), (118, 141, "341-342", "46"),
                       (142, 143, "342", "47"), (144, 145, "344", "48"), (146, 148, "345", "49"), (149, 149, "346", "50"), (150, 152, "347", "51")]:
    for _i in range(_a, _b + 1):
        _pp[_i] = f", W pp. {_w}, L pp. {_l}"
_later(40, _pp, _WL,
       ["Praise", "Alien", "Vine-Dressers", "h", "far", "last", "fill", "alike holy.", "o", "h", "t", "s", "t", "d", "h", "Tongue",
        "marries.", "t", "i", "o", "o", "us", "e", "f", "tion:", "s o", "t", "b", "a", "a", "fills", "ir", "Jailor", "b", "e",
        "fine Linnen", "h", "which", "Christ's last", "o", "Joy", "shining", "holy", "f", "whole elect", "be", "That", "joyful",
        "indeed.", "s", "unin", "terr", "hin", "chief", "being", "spiritual Bridegroom", "self for it", "cleanse it, as by the Washing",
        "Preaching of the", "a glorious", "f", "Mordecai", "Hadassah", "il", "Myrrh", "Abraham's", "as", "-", "o", "y", "e", "ities",
        "himself", "those", None, "my", "S", "f", "Travail", "s", "honour", "Worms", "to pass", "backward", "f", "sent", "his", "that",
        "Baptist", "Joh", "alludes", "t", "on", "is", "some Sort be ours;", "marries a Virgin,", "mystical", "will", "should be his", "t",
        "and", "his dear Spouse,", "sustain", "s", "Hour", "Babes", "a", "f", None, "knit", "Lahai-roi", "Day", None],
       low={42, 72, 88, 97, 98, 138})
GAP_FIXES[114] = ("", "high", "no letter wanting: 'this joy;' in " + _WL + ", W p. 340", "#editor")
GAP_FIXES[148] = ("", "high", "no letter wanting: 'that minister of Christ, who ... is concerned' in " + _WL + ", W p. 345", "#editor")
GAP_FIXES[152] = ("", "medium", "the transcription's 'S' and a mark stand for '&': 'and God's covenant with him' in " + _WL + ", W p. 347", "#editor")
del _later, _pp
