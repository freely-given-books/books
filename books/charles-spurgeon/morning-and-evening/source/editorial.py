# Editorial settings for Charles Spurgeon, Morning and Evening: Morning by Morning (New York:
# Sheldon and Company, 1866) and Evening by Evening (New York: Robert Carter and Brothers, 1868),
# from our own transcriptions of the two first New York printings, with the London first
# printings' wording where they differ (work/morning-and-evening/transcription*/REPORT.md).
# source/transcription/combine.py puts the two volumes into one ThML book, day by day
# (morning-and-evening.thml.xml), which the pipeline reads as it reads a CCEL text. CCEL's
# morneve.xml (the revised text, Spurgeon's later rewording) is a witness only
# (morneve.ccel.witness.xml). Read by build_tei.py, tei_extract.py and ./fgb.
#
# One TEI, three books: the ebook (and the web pages) is Morning and Evening, every day's morning
# then its evening; the print edition is two volumes, Morning by Morning (vol-1) and Evening by
# Evening (vol-2), one reading to a page (layout-test/day.typ, approved 2026-12-06), each
# volume's print file including its own half of the chapter files (make_volumes.py).
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

# A modern text: the early-modern spelling and case rules stay off.
MODERNIZE = False
TYPOGRAPHY = True
QUOTE_BLOCK = True          # hymn verses are #quote blocks, set by reading.typ
VERSE_LINEBREAKS = True     # verse line by line, as printed

# Spurgeon's capital runs ("IF ANY MAN THIRST", "the great I AM", "—HE careth") in small
# capitals, the edition's (the editor, 2026-12-06): a run of capital words with 2+ letters in
# all, not a lone I or A, not a roman numeral. smallcaps.json is written by
# source/transcription/capruns.py from the source; reading.typ sets them all-small-caps.
# The capitals that open each reading (and each preface) after the drop cap ("GROW in grace",
# "ISRAEL’S weary", "JESUS CHRIST is") are the printer's convention, not Spurgeon's emphasis:
# ordinary case in the reading text (EDITION-RULES 3, drop-cap words), the orig layer as printed.
DROP_CAP_CASE = "opening"
DROP_CAP_NAMES = ("Christ", "Christian")  # "A CHRISTIAN should" (Feb 11 am)
# another word, not a spelling (card #235, 12-07: Nov 26 pm "O Ziona", a printer's slip for Zion)
EMENDATION_PAIRS = {("ziona", "zion"), ("tarshish", "nineveh")}
SMALLCAPS = "smallcaps"
SMALLCAPS_PHRASES = [tuple(e) if isinstance(e, list) else e
                     for e in json.loads((HERE / "smallcaps.json").read_text(encoding="utf-8"))]

# Each file starts with the shared design: the heading and verse-line macros.
TYPST_PREAMBLE = '#import "../../../reading.typ": chapter, text-line, text-ref'
# title: the ebook's heading ("January 1 ◆ Morning"); short: the print volumes' (the date alone)
TYPST_HEADING = "#chapter[{title}][{short}]"
# the verse line: the text in italics, then "— Reference", one line, never broken (reading.typ);
# two blocks in the chapter file, so each lines up with its printed paragraph
TYPST_EPIGRAPH = "#text-line[{verse}]\n\n#text-ref[{ref}]"

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]
T = "{http://www.tei-c.org/ns/1.0}"
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"


def readings(root):
    """[(month, day, "am" | "pm", div)] in book order, and the two preface divs."""
    out, prefaces = [], {}
    for div in root.find(f".//{T}body").iter(f"{T}div"):
        ident = div.get(XML_ID, "")
        m = re.fullmatch(r"ccel-d(\d\d)(\d\d)(am|pm)", ident)
        if m:
            out.append((int(m.group(1)), int(m.group(2)), m.group(3), div))
        elif ident in ("ccel-preface-morning", "ccel-preface-evening"):
            prefaces[ident[len("ccel-preface-"):]] = div
    return out, prefaces


def split_epigraphs(div):
    """A reading's scripture texts and its body: each text is a passage (its own paragraph, in
    italics) followed by its reference (an h3 in the transcription, a centred paragraph in the
    TEI); one, or several (Morning July 12: three; Evening June 13, August 30: two)."""
    kids = [c for c in div if isinstance(c.tag, str) and c.tag not in (f"{T}head", f"{T}pb")]
    pairs = []
    k = 0
    while k + 1 < len(kids) and kids[k].tag == f"{T}p" and kids[k].get("rend") is None \
            and kids[k + 1].tag == f"{T}p" and kids[k + 1].get("rend") == "center":
        pairs.append((kids[k + 1], kids[k]))          # (reference, verse)
        k += 2
    if not pairs:
        raise ValueError(f"no scripture text at the head of {div.get(XML_ID)}")
    return pairs, kids[k:]


def LAYOUT(root):
    """Two prefaces, then a file per reading, in day order."""
    days, prefaces = readings(root)
    files = []
    for which, title in (("morning", "Preface to Morning by Morning"),
                         ("evening", "Preface to Evening by Evening")):
        div = prefaces[which]
        files.append({"file": f"front/preface-{which}.typ", "title": title, "short": "Preface",
                      "parts": [c for c in div if isinstance(c.tag, str) and c.tag != f"{T}head"]})
    for month, day, half, div in days:
        pairs, body = split_epigraphs(div)
        date = f"{MONTHS[month - 1]} {day}"
        label = "Morning" if half == "am" else "Evening"
        files.append({
            "file": f"readings/{month:02d}{day:02d}-{label.lower()}.typ",
            "title": f"{date} ◆ {label}",
            "short": date,
            # the ebook's contents in months: a part page before each month's first reading
            "part": MONTHS[month - 1] if day == 1 and half == "am" else None,
            "epigraph": pairs,
            "epigraph_after": True,
            "parts": body,
        })
    return files


# ./fgb epub / pdf / build (paths from the book folder)
EPUB = {"title": "Morning and Evening", "author": "Charles Spurgeon",
        "file": "morning-and-evening.epub", "front": "ebook-front.html", "cover": "cover.typ",
        "css": ["../../resources/css/ebook.css", "ebook-override.css"]}
# The Modern English edition is Morning by Morning only for now (the Evening's Modern comes
# later): its EPUB takes only the Morning preface and the 366 mornings, by naming each layout
# file ("files": path prefixes, so a whole name selects one file), its text from chapters/modern.
# When the Evening's Modern is done, drop "files" (and set the title) for the combined book.
MODERN_FILES = ["front/preface-morning"] + [
    f"readings/{m:02d}{d:02d}-morning"
    for m, days in enumerate([31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], 1)
    for d in range(1, days + 1)]
EPUB["modern"] = {"chapters": "chapters/modern", "title": "Morning by Morning",
                  "file": "morning-and-evening-vol-1-modern.epub", "files": MODERN_FILES,
                  "cover": "cover-vol-1-modern.typ", "front": "ebook-front-modern.html"}
# vol-1 Morning by Morning, vol-2 Evening by Evening (written by make_volumes.py); the Modern
# English vol-1 (make_volumes.py too)
PRINT = ["morning-and-evening-vol-1.typ", "morning-and-evening-vol-2.typ",
         "morning-and-evening-vol-1-modern.typ"]
COVERS = ["cover-vol-1.typ", "cover-vol-2.typ", "cover-vol-1-modern.typ"]
