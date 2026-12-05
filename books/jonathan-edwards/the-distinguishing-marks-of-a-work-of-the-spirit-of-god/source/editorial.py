# Editorial settings for Jonathan Edwards, The Distinguishing Marks of a Work of the Spirit of God
# (Boston, 1741), the discourse delivered at New Haven on the day after commencement, 10 September
# 1741, on 1 John 4:1, with the Rev. William Cooper's preface "To the Reader". Read by
# build_tei.py, tei_extract.py and ./fgb.
#
# The orig layer is the only printing in Edwards's lifetime (Boston: S. Kneeland and T. Green,
# 1741; Evans 4711) as Evans-TCP N03831 keys it, kept untouched in N03831.tcp.xml (EDITION-RULES
# 1). A free scan of that printing is on archive.org (bim_eighteenth-century_the-distinguishing-
# marks_edwards-jonathan_1741, work/distinguishing-marks/scan-1741) and settles the gaps.

import layout
import runpy as _runpy
from pathlib import Path

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"
OPENING_SMALLCAPS = "words"
DROP_CAP_CASE = True
# this discourse's own capitalized nouns, read 2026-12-04 (the nouns.py list is Edwards's others')
LOWERCASE_COMMON_NOUNS = _runpy.run_path(str(Path(__file__).parent / "nouns.py"))["LOWERCASE_COMMON_NOUNS"] | {
    'vent', 'stir', 'share', 'sure', 'gin', 'pole', 'wish', 'fast', 'close', 'resort', 'horse', 'horses', 'lanthorn',
    'administrations', 'ado', 'aims', 'airs', 'alien', 'allowance', 'allurement', 'amazement',
    'ambassadors', 'anointed', 'anti', 'antichristian', 'apostasy', 'application', 'approach', 'arch',
    'article', 'assiduity', 'astonishment', 'attendance', 'attestation', 'auditories', 'author', 'avenger',
    'babbler', 'battles', 'behavior', 'boasts', 'boisterousness', 'bottles', 'buffetings', 'business',
    'captive', 'carnality', 'censors', 'censures', 'century', 'cities', 'cloth', 'commencement',
    'compellations', 'concerns', 'contentions', 'continent', 'conversations', 'convulsions', 'counselor', 'countries',
    'credulousness', 'damned', 'dance', 'dancing', 'deacons', 'deadness', 'deep', 'defense',
    'deism', 'dejection', 'delinquents', 'demoniacs', 'denominations', 'deserts', 'despisers', 'deviation',
    'dew', 'disaffected', 'disbelievers', 'discipline', 'discredit', 'disposal', 'dissimulation', 'distraction',
    'ecstasy', 'edification', 'effects', 'effusions', 'endeavor', 'ensamples', 'evidences', 'examined',
    'extent', 'extravagancies', 'fasting', 'favor', 'favorites', 'favors', 'flagons', 'fool',
    'formalists', 'foundations', 'fright', 'golden', 'gospel', 'groans', 'guidance', 'guide',
    'gulf', 'harvest', 'haters', 'heathenism', 'heresies', 'heretics', 'honor', 'hundreds',
    'impartiality', 'imprudence', 'imprudences', 'incitements', 'inconsistency', 'infancy', 'influence', 'innovation',
    'inquiry', 'interrogated', 'interruption', 'introduction', 'irregularities', 'irregularity', 'jarring', 'judging',
    'labors', 'labourers', 'languages', 'latitude', 'laughter', 'leaders', 'legal', 'lightness',
    'line', 'loove', 'lot', 'madman', 'malignity', 'manhood', 'mark', 'marvel',
    'master', 'measures', 'meetings', 'memory', 'mention', 'miles', 'minority', 'minute',
    'misconduct', 'misrepresentations', 'mission', 'moisture', 'molestation', 'motive', 'motives', 'narration',
    'obdurate', 'obstinate', 'oddities', 'offense', 'offenses', 'officers', 'omniscient', 'oppositions',
    'outcries', 'owner', 'papers', 'papists', 'paps', 'paradox', 'particular', 'partition',
    'pastor', 'peacocks', 'pearls', 'peculiarities', 'pen', 'penmen', 'people', 'peoples',
    'period', 'perverseness', 'petition', 'pieces', 'pirates', 'politicians', 'popery', 'posture',
    'preacher', 'preachers', 'preference', 'pretense', 'pretenses', 'proceeding', 'prohibition', 'provinces',
    'prudence', 'publication', 'publications', 'quarter', 'rate', 'reader', 'refining', 'reflections',
    'reformers', 'relator', 'remark', 'rent', 'reports', 'restitution', 'rests', 'retraction',
    'ridicule', 'ripeness', 'ruins', 'rule', 'scandals', 'scepter', 'secure', 'seriousness',
    'severity', 'sex', 'shafts', 'sheets', 'shepherd', 'ships', 'showers', 'signatures',
    'sinner', 'smart', 'space', 'spirits', 'spite', 'stead', 'steadiness', 'storm',
    'strange', 'streets', 'super', 'surprize', 'teacher', 'terrible', 'towns', 'unconverted',
    'undertaking', 'unsuccessfulness', 'unusualness', 'usefulness', 'vanities', 'vineyard', 'viper', 'vowels',
    'warning', 'weapon', 'wildness', 'willows', 'windows', 'withdraw', 'wizards', 'wonderfulness',
    'work', 'worldlings', 'wretch', 'younger',}
QUOTE_START_CASE = True
ITALIC_SENTENCE_QUIRK = False
# The title page is the print's (EDITION-RULES 6). The errata are the printer's corrections of
# the print's own slips, carried into the reading text as emendations (not printed).
SKIP_DIVISIONS = {"title_page", "errata"}


def LAYOUT(root):
    """Cooper's preface, then Edwards's discourse in one file."""
    divs = {d.get("type"): d for d in root.iter(f"{T}div")}
    return [{"file": "preface.typ", "title": "To the Reader",
             "parts": layout.sections(divs["to_the_reader"])},
            {"file": "sermon.typ", "title": "The Distinguishing Marks of a Work of the Spirit of God",
             "parts": layout.sections(divs["sermon"])}]


EDITION_HEADINGS = True
OUTLINE_MARKS = True

EPUB = {"title": "The Distinguishing Marks of a Work of the Spirit of God", "author": "Jonathan Edwards",
        "file": "the-distinguishing-marks-of-a-work-of-the-spirit-of-god.epub", "front": "ebook-front.html",
        "cover": "cover.typ", "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "the-distinguishing-marks-of-a-work-of-the-spirit-of-god-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["the-distinguishing-marks-of-a-work-of-the-spirit-of-god.typ", "the-distinguishing-marks-of-a-work-of-the-spirit-of-god-modern.typ"]

SPELLING = _runpy.run_path(str(Path(__file__).parent / "spelling_book.py"))["SPELLING"]

GAP_FIXES = {
    0: ('1', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); scan p.16 footnote: '* Prov. 14. 1. † Math. 12. 25, 26.' (the 1 of 14 is faint)", "#editor"),
    1: ('have we', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); p.10 (scan 30): 'nor on the other Hand, have we any Reason to conclude'", "#editor"),
    2: ('such outward', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); 'from any such outward Appearances,'", "#editor"),
    3: ('are not under the Influence of the Spirit of God, because there is no Rule of Scripture given us to judge of Spirits by,', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); 'that Persons are not under the In-|fluence of the Spirit of God, because there is no|Rule of Scripture given us to judge of Spirits by,|that does, either expreſly or indirectly,'", "#editor"),
    4: ('sl', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); print 'expreſly' (one long s + l), so the word is 'expresly'", "#editor"),
    5: ('indirectly, exclude such Effects on the', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); 'either expreſly or indirectly, exclude|such Effects on the Body ; nor does Reason'", "#editor"),
    6: ('we', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); foot of p.10: 'If we consider human Nature, |we need not wonder'", "#editor"),
    7: ('since', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); p.17 (scan 37): 'any such Thing, since the World stood, as a People in general'", "#editor"),
    8: ('well', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); p.19 (scan 39): 'no Wonder that many Persons don't well diſtin-|guiſh'", "#editor"),
    9: ('yea', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); p.32 (scan 52): 'and even a Degree of Perſecution ; |yea in ſome of the moſt eminent Reformers'", "#editor"),
    10: ('thee', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); p.43 (scan 63): 'Rom. 15. 9. I will confeſs to thee among the Gentiles, and ſing unto thy Name.' (italic)", "#editor"),
    11: ('am', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); same line: 'unto thy Name.'", "#editor"),
    12: ('ach', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); p.80 (scan 100): 'openly oppoſed and reproached the Work of the Spirit of God'", "#editor"),
    13: ('nal', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); p.86 (scan 106): print reads 'such uncommon external Appearances' - see note: TCP's 'exten' should be 'exter', word = external", "#editor"),
    14: ('so', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); p.88 (scan 108): 'when the Lord is going forth ſo gloriouſly againſt his Enemies'", "#editor"),
    15: ('μένει', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); p.96 (scan 116): 'And now abideth ( μένει remaineth) Faith, Hope, Charity' - the Greek glosses 'abideth', NOT νυνὶ δέ; letters μ-ε-ν-ει (ει ligature) clear at 400 dpi, accent over ε not legible in the scan (standard form μένει)", "#editor"),
    16: ('; and', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); p.101 (scan 121): 'thoroughly weighed ; and that it may be conſidered'", "#editor"),
    17: ('a taking', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); 'whether or no a taking it upon us to diſcern the State of the Souls of others'", "#editor"),
    18: ('3', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); p.102 (scan 122): 'Rev. 2. 22, 23.'", "#editor"),
    19: ('r', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); 'God's proper Buſineſs, is forbidden'", "#editor"),
    20: (' Business', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); print 'Buſineſs,' (TCP joined prope• and the gap; fill 'r' + space + 'Business')", "#editor"),
    21: ('that', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); 'Who art thou that judgeſt another Man's Servant?' (italic)", "#editor"),
    22: ('Master he', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); 'to his own Maſter he ſtandeth or falleth.'", "#editor"),
    23: ('or', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); 'he ſtandeth or falleth. Jam. 4. 12.'", "#editor"),
    24: ('5', 'high', "read on the 1741 scan (work/distinguishing-marks/scan-1741, scan page = printed page + 20); p.105 (scan 125): 'the ſame Apoſtle, 1 Cor. 4. 5. ſpeaking there of it's being God's Prerogative'", "#editor"),
}
