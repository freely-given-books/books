"""make.py: the print text of Jerome's commentaries, text/<book>.typ, from their masters
(../commentaries/<book>/source/<book>.tei.xml). text/ is generated, never edited by hand.

  python3 make.py           write text/
  python3 make.py --check   say whether text/ is what the masters give (exit 1 if not)

fit.json: paragraphs set a hair wider or closer (letter spacing in em, by the paragraph's id), so that a
note stands on the page of its marker.
"""
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
N, X = "{http://www.tei-c.org/ns/1.0}", "{http://www.w3.org/XML/1998/namespace}"
FIT = json.loads((HERE / "fit.json").read_text()) if (HERE / "fit.json").exists() else {}
BOOKS = "hosea joel amos obadiah jonah micah nahum habakkuk zephaniah haggai zechariah malachi".split()
# where a later Book of a commentary begins: its preface stands inside a passage of the print, from
# this paragraph on (Micah: up to the second one, where the comment on 4:8-9 itself begins)
PARTS = {"Hos.5.6-7-p10": ("Two", None), "Hos.10.3-4-p7": ("Three", None),
         "Amos.3.13-15-p9": ("Two", None), "Amos.6.1-p8": ("Three", None),
         "Mic.4.8-9-p1": ("Two", "Mic.4.8-9-p4"),
         "Zech.6.1-8-p12": ("Two", None), "Zech.10.11-12-p10": ("Three", None)}
IN_BOOKS = {"hosea", "amos", "micah", "zechariah"}      # those in more than one Book

# the Bible in the order of English Bibles, the Apocrypha after it: abbreviations of the notes, names of the index
BIBLE = """Gen=Genesis Exod=Exodus Lev=Leviticus Num=Numbers Deut=Deuteronomy Josh=Joshua Judg=Judges Ruth=Ruth 1_Sam=1_Samuel
2_Sam=2_Samuel 1_Kgs=1_Kings 2_Kgs=2_Kings 1_Chr=1_Chronicles 2_Chr=2_Chronicles Ezra=Ezra Neh=Nehemiah Esth=Esther Job=Job
Ps=Psalms Prov=Proverbs Eccl=Ecclesiastes Song=Song_of_Songs Isa=Isaiah Jer=Jeremiah Lam=Lamentations Ezek=Ezekiel
Dan=Daniel Hos=Hosea Joel=Joel Amos=Amos Obad=Obadiah Jonah=Jonah Mic=Micah Nah=Nahum Hab=Habakkuk Zeph=Zephaniah
Hag=Haggai Zech=Zechariah Mal=Malachi Matt=Matthew Mark=Mark Luke=Luke John=John Acts=Acts Rom=Romans
1_Cor=1_Corinthians 2_Cor=2_Corinthians Gal=Galatians Eph=Ephesians Phil=Philippians Col=Colossians
1_Thess=1_Thessalonians 2_Thess=2_Thessalonians 1_Tim=1_Timothy 2_Tim=2_Timothy Titus=Titus Phlm=Philemon Heb=Hebrews
Jas=James 1_Pet=1_Peter 2_Pet=2_Peter 1_John=1_John 2_John=2_John 3_John=3_John Jude=Jude Rev=Revelation
Tob=Tobit Jdt=Judith Wis=Wisdom Sir=Sirach Bar=Baruch 1_Macc=1_Maccabees 2_Macc=2_Maccabees"""
NAMES = [tuple(p.replace("_", " ").split("=")) for p in BIBLE.split()]
ORDER = {k: i for i, p in enumerate(NAMES) for k in p}
ORDER["Psalm"] = ORDER["Ps"]
ONE_CHAPTER = {ORDER[k] for k in ("Obad", "Phlm", "2 John", "3 John", "Jude")}
NAME = "|".join(sorted(map(re.escape, ORDER), key=len, reverse=True))
# a list of places ends where the next book is named: "Matt 5:3, 1 Cor 2:3"
REF = re.compile(rf"(?<!\w)({NAME}) (\d[\d:–]*(?:[;,] (?!(?:{NAME})\b)\d[\d:–]*)*)(?!\w)")


def places(note):
    """The Bible places a note names, each (book, chapter, verse, last verse, "3:16"), for the index."""
    out = []
    for m in REF.finditer(note):
        b, ch = ORDER[m[1]], None
        if m[1] == "Psalm" and ":" not in m[2]:     # "Psalm 72 in the Greek and Latin numbering"
            continue
        for sep, p in re.findall(r"([;,]?) ?([\d:–]+)", m[2]):
            r = re.fullmatch(r"(?:(\d+):)?(\d+)(?:–(?:(\d+):)?(\d+))?", p)
            if not r:
                raise SystemExit(f"a reference not read: {m[0]!r} in {note!r}")
            c, v, c2, v2 = r.groups()
            if sep == ";" and not c:    # "Ps 19:7–9; 119": a new chapter, not a verse
                ch = None
            if c:
                ch = int(c)
            elif ch is None:            # a whole chapter, or a book of one chapter
                if b in ONE_CHAPTER:
                    ch = 1
                else:
                    out.append((b, int(v), 0, 0, p))
                    continue
            out.append((b, ch, int(v), (int(c2 or ch) - ch) * 1000 + int(v2 or v),
                        p if c else f"{ch}:{p}"))
    return out


def esc(s):
    return re.sub(r"([\\#$*_`<>@\[\]~=/\"'+-])", r"\\\1", s)


def text(s):
    return esc(re.sub(r"\s+", " ", s)).replace("⁺", "#pl;")


def inline(e):
    o = text(e.text or "")
    for c in e:
        tag, tail = c.tag.replace(N, ""), c.tail or ""
        if tag == "note":
            marks = "".join(f'#sr({b},{c1},{v},{w},"{p}");' for b, c1, v, w, p in places("".join(c.itertext())))
            o = o.rstrip() + "#footnote[" + inline(c).strip() + marks + "]"
            o += " " if tail[:1].isspace() else "#none;" if tail[:1] in tuple("([;.") else ""
        elif tag == "foreign":
            o += "#emph[" + inline(c) + "]#none;"
        elif tag in ("seg", "ref"):
            o += inline(c)
        else:
            raise SystemExit(f"an element not known in the English: {tag}")
        o += text(tail)
    return re.sub(r"  +", " ", o)


def book(slug, fit=None):
    fit = FIT if fit is None else fit
    root = ET.parse(HERE.parent / "commentaries" / slug / "source" / f"{slug}.tei.xml").getroot()
    out = ["// written by make.py from the master: do not edit", '#import "../jerome-print.typ": *']
    if slug in IN_BOOKS:
        out.append("#part[Book One]")
    for ch in root.find(f".//{N}body"):
        first = True
        for d in ch:
            en = [c for c in d if c.get(X + "lang") == "en"]
            head = inline(en[0]).strip()
            assert en[0].tag == N + "head", d.get("n")
            if d.get("type") == "preface":
                out.append(f"#prologue[{head}]")
                opened = True
            else:
                if first:
                    out.append(f'#chapter({ch.get("n").split(".")[-1]})')
                    first = False
                passage = [f'#sec("{".".join(d.get("n").split(".")[1:])}")#passage[{head}]']
                opened = en[1].get(X + "id")[:-3] in PARTS     # a preface before the passage's own words
                if not opened:
                    out += passage
            until = None
            for c in en[1:]:
                k = c.get(X + "id")[:-3]
                if k in PARTS:
                    n, until = PARTS[k]
                    out += [f"#part[Book {n}]", "#prologue[Preface]"]
                if k == until:
                    out += passage
                body = inline(c).strip()
                if k in fit:
                    body = f"#fit({fit[k]}em)[{body}]"
                out.append(f"// {k}\n" + (f'#lemma("{c.get("subtype")}")[{body}]' if c.tag == N + "ab" else body))
    return "\n\n".join(out) + "\n"


if __name__ == "__main__":
    stale = []
    for b in BOOKS:
        f, new = HERE / "text" / f"{b}.typ", book(b)
        if "--check" in sys.argv[1:]:
            if not f.exists() or f.read_text(encoding="utf-8") != new:
                stale.append(f.name)
        else:
            f.parent.mkdir(exist_ok=True)
            f.write_text(new, encoding="utf-8")
    if stale:
        sys.exit("text/ is not what the masters give (python3 make.py): " + ", ".join(stale))
    print("text/ is what the masters give" if "--check" in sys.argv[1:] else f"wrote text/: {len(BOOKS)} books")
