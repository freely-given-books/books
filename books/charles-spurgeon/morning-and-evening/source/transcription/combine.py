"""Morning and Evening: our two first-text transcriptions as one ThML book, in day order.

    python3 -I combine.py      # writes ../morning-and-evening.thml.xml

Inputs, beside this script (made in work/morning-and-evening/, stages 1 and 2, and kept here
untouched):
  morning-1866.thml.xml   Morning by Morning, New York: Sheldon and Company, 1866, with London
                          1866's wording where it differs (366 readings, the preface)
  evening-1868.thml.xml   Evening by Evening, New York: Robert Carter and Brothers, 1868, with
                          London 1868's wording where it differs (366 readings, the preface)

Output: the two prefaces (div1 each), then one div1 of type "Work" holding the 732 readings as
div2s in day order: January 1 Morning, January 1 Evening, January 2 Morning, ... December 31
Evening (colophon's thml_to_tei makes each a chapter). Nothing in the text changes: every reading
is copied whole; only the prefaces' ids (both "preface") are made distinct.
"""
import copy
import re
import sys
from pathlib import Path

from lxml import etree

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "morning-and-evening.thml.xml"

HEAD = """<ThML.head>
<generalInfo>
  <description>C. H. Spurgeon's Morning by Morning and Evening by Evening, transcribed from the first New York printings for Freely Given Books, in one book, day by day.</description>
  <pubHistory>Morning by Morning: London, Passmore and Alabaster, 1866; New York, Sheldon and Company, 1866. Evening by Evening: London, Passmore and Alabaster, 1868; New York, Robert Carter and Brothers, 1868.</pubHistory>
  <comments>Transcribed from the archive.org scans of the New York printings (morningbymorning01spur, eveningbyevenin00spur): Kraken's OCR of every page, voted on with Tesseract, the other archive.org copies, the London printings' Google Books text and CCEL's text, the disagreements read on the page images; London's wording where it differs from New York's (two places whole: Morning November 5, Evening November 22). The prefaces and readings are as printed; work/morning-and-evening/transcription*/REPORT.md give the method and every decision. The two volumes are combined by source/transcription/combine.py.</comments>
</generalInfo>
<printSourceInfo>
  <published>Morning by Morning: or, Daily Readings for the Family or the Closet, by C. H. Spurgeon (New York: Sheldon and Company, 1866); Evening by Evening: or, Readings at Eventide for the Family or the Closet, by C. H. Spurgeon (New York: Robert Carter and Brothers, 1868).</published>
</printSourceInfo>
<electronicEdInfo>
  <publisherID>fgb</publisherID>
  <authorID>spurgeon</authorID>
  <bookID>morning-and-evening</bookID>
  <DC>
    <DC.Title>Morning and Evening</DC.Title>
    <DC.Creator sub="Author">C. H. Spurgeon</DC.Creator>
    <DC.Creator sub="Author" scheme="file-as">Spurgeon, Charles Haddon (1834-1892)</DC.Creator>
    <DC.Publisher>Freely Given Books</DC.Publisher>
    <DC.Date sub="Created">2026-12-06</DC.Date>
    <DC.Source>Morning by Morning (New York: Sheldon and Company, 1866), archive.org morningbymorning01spur; Evening by Evening (New York: Robert Carter and Brothers, 1868), archive.org eveningbyevenin00spur; London 1866 and 1868 for wording.</DC.Source>
    <DC.Language scheme="ISO639-3">eng</DC.Language>
    <DC.Rights>Public Domain (CC0 1.0 for this transcription)</DC.Rights>
  </DC>
</electronicEdInfo>
</ThML.head>"""

parser = etree.XMLParser(load_dtd=False, resolve_entities=False, no_network=True)


def load(name):
    return etree.parse(str(HERE / name), parser).getroot()


def parts(root, which):
    """(preface div1, [reading div2 ...]) of one volume."""
    body = root.find("ThML.body")
    divs = [d for d in body if d.tag == "div1"]
    pre = next(d for d in divs if d.get("id") == "preface")
    vol = next(d for d in divs if d.get("id") == which)
    readings = [d for d in vol if d.tag == "div2"]
    return pre, readings


def main():
    am_pre, am = parts(load("morning-1866.thml.xml"), "morning")
    pm_pre, pm = parts(load("evening-1868.thml.xml"), "evening")
    if len(am) != 366 or len(pm) != 366:
        sys.exit(f"expected 366 readings each: {len(am)}, {len(pm)}")
    out = etree.Element("ThML")
    out.text = "\n"
    head = etree.fromstring(HEAD)
    head.tail = "\n"
    out.append(head)
    body = etree.SubElement(out, "ThML.body")
    body.text = "\n"
    body.tail = "\n"
    for pre, ident, title in ((am_pre, "preface-morning", "Preface to Morning by Morning"),
                              (pm_pre, "preface-evening", "Preface to Evening by Evening")):
        d = copy.deepcopy(pre)
        d.set("id", ident)
        d.set("title", title)
        d.tail = "\n"
        body.append(d)
    work = etree.SubElement(body, "div1", title="Morning and Evening", type="Work", id="readings")
    work.text = "\n"
    work.tail = "\n"
    for a, b in zip(am, pm):
        da, db = a.get("id"), b.get("id")
        if not (re.fullmatch(r"d\d{4}am", da) and db == da[:-2] + "pm"):
            sys.exit(f"days out of step: {da} {db}")
        for d in (a, b):
            d = copy.deepcopy(d)
            d.tail = "\n"
            work.append(d)
    xml = etree.tostring(out, encoding="unicode")
    OUT.write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                   "<!-- Freely Given Books: Morning by Morning (New York 1866) and Evening by Evening "
                   "(New York 1868), our transcriptions,\n     in one book day by day. Made by "
                   "source/transcription/combine.py; do not edit by hand. -->\n" + xml + "\n",
                   encoding="utf-8")
    print(f"wrote {OUT.name}: 2 prefaces, {len(am) + len(pm)} readings")


if __name__ == "__main__":
    main()
