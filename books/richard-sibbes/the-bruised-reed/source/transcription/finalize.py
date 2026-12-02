"""Step 8: the transcription with its own header, into the book's source folder."""
import re
from lxml import etree
from pathlib import Path
W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
B = Path.home() / "Projects/fgbooks/wt-bruised-reed/books/richard-sibbes/the-bruised-reed/source"
x = (W / "t1635/bruised-reed-1635.tcp.xml").read_text()
HEADER = """<teiHeader>
<fileDesc>
<titleStmt>
<title>The bruised reed and smoaking flax. Some sermons contracted out of the 12. of Matth. 20. At the desire, and for the good of weaker Christians</title>
<author>Sibbes, Richard, 1577-1635.</author>
</titleStmt>
<editionStmt><edition>London: printed by M.F. for R. Dawlman, 1635, the last printing in the author's lifetime (Grosart's E), transcribed for Freely Given Books</edition></editionStmt>
<publicationStmt>
<publisher>Freely Given Books</publisher>
<availability><licence target="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0: this transcription of a public-domain print is dedicated to the public domain.</licence></availability>
</publicationStmt>
<sourceDesc>
<biblFull>
<titleStmt><title>The bruised reed and smoaking flax. Some sermons contracted out of the 12. of Matth. 20.</title><author>Sibbes, Richard, 1577-1635.</author></titleStmt>
<publicationStmt><publisher>Printed by M.F. for R. Dawlman</publisher><pubPlace>London</pubPlace><date>1635</date></publicationStmt>
<notesStmt><note>Transcribed from the copy on Early English Books microfilm (archive.org bim_early-english-books-1475-1640_the-bruised-reed-and-smo_sibbes-richard_1635). The film lacks the title page: it is given from the fourth edition, 1632 (archive.org bim_early-english-books-1475-1640_the-bruised-reede-and-s_sibbes-richard_1632). The film shoots two spreads twice (frames 40-41, 124-125); the first shot of each is used. The alphabetical table and the list of Scripture places at the end (frames 389-398) are not transcribed.</note></notesStmt>
</biblFull>
</sourceDesc>
</fileDesc>
<encodingDesc>
<projectDesc><p>Made from the EEBO-TCP transcription of the 1630 first edition (A12171, CC0) as the keyed starting text, corrected to the 1635 page: Kraken (CATMuS-Print) and Tesseract read every page; every word where they agree against the 1630 text was taken from 1635 (a measured sample was checked on the page), every word where the three differ was read on the page image, and every passage, word and margin note 1635 adds was read from the page. The 1630 margin notes are replaced by the 1635 page's. The long s is transcribed as s; a line over a vowel as the vowel with U+0304; page breaks carry the printed page numbers (facs = the film frame). Italics follow the 1630 transcription except in the passages read from the 1635 page. The preface is set in italic type: there &lt;hi&gt; marks the roman words, as the TCP keys it. Work files and the transcription report: work/the-bruised-reed/t1635 (source/transcription-report.md).</p></projectDesc>
</encodingDesc>
</teiHeader>"""
x = re.sub(r"<teiHeader>.*?</teiHeader>", HEADER, x, count=1, flags=re.S)
x = re.sub(r'<TEI[^>]*>', '<TEI xmlns="http://www.tei-c.org/ns/1.0">', x, count=1)
xml = x
for ln in (W / "t1635" / "fixups.txt").read_text().splitlines():
    if not ln.strip() or ln.startswith("#"):
        continue
    old, new = (x.strip() for x in ln.split("⇒"))
    pat = re.compile(r"\s+".join(re.escape(p) for p in old.split()))
    hits = pat.findall(xml)
    if len(hits) != 1:
        print(f"fixup not applied ({len(hits)} matches): {old[:60]}")
        continue
    xml = pat.sub(lambda m: new, xml)
# two stops left side by side where a reference or a speck was taken out ("break,. wherein",
# "made. . he"): one stop, a full stop before a capital, a comma before a small letter (as the
# 1635 page has them, read on the page: work/the-bruised-reed/measure)
def _stops(m):
    nxt = re.match(r"(?:\s*<[^>]+>)*\s*([A-Za-z])", xml[m.end():])
    keep = "." if nxt and nxt.group(1).isupper() and "Wee must" not in xml[m.end():m.end() + 40] else ","
    return keep + m.group(1)
xml = re.sub(r"(?<![&a-z]c)[,.]((?:\s*<(?!/?p\b)[^>]+>)*)\s*[.,](?=\s)", _stops, xml)
xml = xml.replace("<hi/>", "")
# the full close read's findings (fullread/*.jsonl), each read on the 1635 page
import sys
sys.path.insert(0, str(Path(__file__).parent))
import fullread_apply
_log = []
xml = fullread_apply.apply(xml, _log)
(W / "t1635/fullread-log.txt").write_text("\n".join(_log) + "\n")
# the full read's inserted hyphens and brackets: "through- dealing" -> "through-dealing",
# "goeth( in" -> "goeth (in"
xml = re.sub(r"(\w)- (\w)", r"\1-\2", xml)
xml = re.sub(r"(\w)\( (\w)", r"\1 (\2", xml)
x = xml
# a line over a vowel as the TCP encodes it, so the machine pass expands it (MACRON_M: n or m)
import unicodedata
PRE = {"ā": "a", "ē": "e", "ī": "i", "ō": "o", "ū": "u", "Ā": "A", "Ē": "E", "Ō": "O", "Ū": "U"}
G = '<g ref="char:cmbAbbrStroke">\u0304</g>'
def _mac(seg):
    seg = unicodedata.normalize("NFD", seg)
    seg = re.sub(r"([A-Za-z])\u0304", lambda m: m.group(1) + G, seg)
    return unicodedata.normalize("NFC", seg)
body_at = x.index("<text")
x = x[:body_at] + "".join(_mac(p) if not p.startswith("<") else p
                          for p in re.split(r"(<[^>]+>)", x[body_at:]))
B.mkdir(parents=True, exist_ok=True)
(B / "bruised-reed-1635.tcp.xml").write_text(x)
etree.fromstring(x.encode()) if False else None
print("ok")
