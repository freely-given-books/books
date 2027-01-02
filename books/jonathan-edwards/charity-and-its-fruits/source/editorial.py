# Editorial settings for Jonathan Edwards, Charity and Its Fruits; or, Christian Love as Manifested in the
# Heart and Life. Read by build_tei.py, tei_extract.py and ./fgb.
#
# The orig layer is the first edition (New York: Robert Carter & Brothers, 1852), edited by Tryon Edwards from
# the manuscripts of the lectures Edwards preached at Northampton in 1738. No TCP or Evans text exists: the
# transcription is our own, CF1852.tcp.xml (source/transcription/README.md). The print's slips stand in it
# (transcription/print-slips.tsv) and are corrected in chapters/typ. Page images: source/SOURCES.md.

import layout

QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"
DROP_CAP_CASE = True
KEEP_DOUBLED_ETH = True   # stirreth, shutteth
EXPAND_ETC = True
QUOTE_START_CASE = True
ITALIC_SENTENCE_QUIRK = False
OUTLINE_MARKS = True
# The 1852 text is in modern American spelling already; these few words are not. "unevennesses" is the print's.
SPELLING = {
    "blest": "blessed", "counselling": "counseling", "levelling": "leveling", "revellings": "revelings",
    "defence": "defense", "self-defence": "self-defense", "dulness": "dullness", "fulfil": "fulfill",
    "fulness": "fullness", "loth": "loath", "marvellous": "marvelous", "moulded": "molded", "offence": "offense",
    "offences": "offenses", "practise": "practice", "practised": "practiced", "pretence": "pretense", "saviour": "savior", "saviour’s": "savior’s",
    "subtilty": "subtlety", "travelling": "traveling", "unevennesses": "unevennesses", "wilful": "willful", "wilfulness": "willfulness",
    "worshipped": "worshiped", "worshippers": "worshipers"}

# The print's title page, imprint and contents are not reproduced (EDITION-RULES 6).
SKIP_DIVISIONS = {"title_page", "imprint", "table_of_contents"}

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI"]
# The titles are those printed over the lectures (the 1852 contents list words them differently). The short
# form, for the running head, is the edition's, in the print's words.
LECTURES = [
    ("Charity, or Love, the Sum of All Virtue", None),
    ("Charity More Excellent than the Extraordinary Gifts of the Spirit", "More Excellent than Extraordinary Gifts"),
    ("The Greatest Performances or Sufferings in Vain Without Charity", "All in Vain Without Charity"),
    ("Charity Disposes Us Meekly to Bear the Injuries Received from Others", "Charity Meekly Bears Injuries"),
    ("Charity Disposes Us to Do Good", None),
    ("Charity Inconsistent with an Envious Spirit", None),
    ("The Spirit of Charity Is an Humble Spirit", None),
    ("The Spirit of Charity the Opposite of a Selfish Spirit", "The Opposite of a Selfish Spirit"),
    ("The Spirit of Charity the Opposite of an Angry or Wrathful Spirit", "The Opposite of an Angry Spirit"),
    ("The Spirit of Charity the Opposite of a Censorious Spirit", "The Opposite of a Censorious Spirit"),
    ("All True Grace in the Heart Tends to Holy Practice in the Life", "True Grace Tends to Holy Practice"),
    ("Charity or a Christian Spirit Willing to Undergo All Sufferings in the Way of Duty", "Willing to Undergo All Sufferings"),
    ("All the Graces of Christianity Connected", None),
    ("Charity, or True Grace, Not to Be Overthrown by Opposition", "Charity Not to Be Overthrown"),
    ("The Holy Spirit Forever to Be Communicated to the Saints, in the Grace of Charity, or Divine Love",
     "The Spirit Forever Communicated"),
    ("Heaven, a World of Charity, or Love", None),
]


def LAYOUT(root):
    """Tryon Edwards's introduction of 1851, then the sixteen lectures, a file each."""
    files = []
    for d in layout.top_divs(root):
        if d.get("type") in SKIP_DIVISIONS:
            continue
        if d.get("type") == "introduction":
            files.append({"file": "introduction.typ", "title": "Introduction to the 1852 Edition", "parts": layout.sections(d)})
            continue
        n = int(d.get("n"))
        title, short = LECTURES[n - 1]
        files.append({"file": f"lecture-{n:02d}.typ", "title": f"Lecture {ROMAN[n - 1]}. {title}",
                      "short": short or title, "parts": layout.sections(d)})
    return files


EPUB = {"title": "Charity and Its Fruits", "author": "Jonathan Edwards", "file": "charity-and-its-fruits.epub",
        "front": "ebook-front.html", "cover": "cover.typ", "css": ["../../resources/css/ebook.css", "ebook-override.css"],
        "modern": {"chapters": "chapters/modern", "file": "charity-and-its-fruits-modern.epub",
                   "cover": "cover-modern.typ", "front": "ebook-front-modern.html"}}
PRINT = ["charity-and-its-fruits.typ", "charity-and-its-fruits-modern.typ"]
