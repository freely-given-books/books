"""Morning and Evening: Spurgeon's capital runs as SMALLCAPS_PHRASES entries (../smallcaps.json).

    colophon/.venv/bin/python -I capruns.py      # from anywhere; reads ../morning-and-evening.thml.xml

A capital run is a run of capital words ("IF ANY MAN THIRST", "the great I AM") with 2+ letters in all: not a lone I or A,
not a roman numeral (the rule of layout-test/day.typ's caps(), approved 2026-12-06). Each becomes
an entry (division xml:id, "context [RUN] context"), the context grown word by word until the
phrase is found once in its division, in the innermost block that holds the run (its paragraph,
verse line, or italic run), so colophon's smallcaps_phrases (teibuild/marking.py) wraps exactly
that run in seg[@rend="smallcaps"][@ana="#edition-only"]. A run that is part italic is listed
and left out. The capitals that open each reading after its drop cap ("ISRAEL’S weary") are a
printer's convention, not Spurgeon's emphasis: they are no entry (editorial.py DROP_CAP_CASE
sets them in ordinary case, EDITION-RULES "drop-cap words"). The orig layer keeps the capitals as printed; only the reading edition sets them
in small capitals.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK_SRC = HERE.parent
COLOPHON = BOOK_SRC.parents[3] / "colophon"
sys.path.insert(0, str(COLOPHON))
import thml_to_tei  # noqa: E402
from teibuild.marking import SC_CONTAINERS, SC_SILENT, SC_READING  # noqa: E402

T = "{http://www.tei-c.org/ns/1.0}"
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"
ROMAN = re.compile(r"^M*(C[MD]|D?C{0,3})(X[CL]|L?X{0,3})(I[XV]|V?I{0,3})$")
WORD = r"[A-Z](?:[A-Z]|[’'-][A-Z])*"
RUN = re.compile(rf"(?<![\w’'-]){WORD}(?:\s+{WORD})*(?![\w’'-]*[a-z])(?![\w])")


def local(el):
    return el.tag.split("}")[-1] if isinstance(el.tag, str) else None


def chars(el, owner, out):
    """The printed text of el as [(char, innermost container)], as marking.printed reads it."""
    if not isinstance(el.tag, str) or local(el) in SC_SILENT:
        return
    if local(el) == "choice":
        for c in el:
            if local(c) not in SC_READING:
                chars(c, owner, out)
        return
    own = el if local(el) in SC_CONTAINERS else owner
    out += [(ch, own) for ch in el.text or ""]
    for c in el:
        chars(c, own, out)
        out += [(ch, own) for ch in c.tail or ""]


def norm(s):
    return " ".join(s.lower().split())


def printed(el):
    out = []
    chars(el, el, out)
    return "".join(c for c, _ in out)


def entry_text(before, words, after, at_start, at_end):
    return ("^" if at_start else "") + before + "[" + words + "]" + after + ("$" if at_end else "")


def pattern(before, words, after, at_start, at_end):
    """The string marking.smallcaps_phrases looks for (its normalisation of an entry)."""
    b, w, a = norm(before), norm(words), norm(after)
    b = b + " " if before.endswith(" ") and b else b
    a = " " + a if after.startswith(" ") and a else a
    if at_start:
        b = "\x02" + b
    if at_end:
        a = a + "\x03"
    return b + w + a


def count(texts, pat):
    n = 0
    for t in texts:
        k = t.find(pat)
        while k >= 0:
            n += 1
            k = t.find(pat, k + 1)
    return n


def opening_p(div):
    """The reading's first paragraph after its scripture texts (a preface's first paragraph),
    whose opening capitals are the drop cap's: editorial.py's DROP_CAP_CASE = "opening" sets
    them in ordinary case, so they are no small capitals."""
    kids = [c for c in div if isinstance(c.tag, str) and local(c) not in ("head", "pb")]
    k = 0
    while k + 1 < len(kids) and local(kids[k]) == "p" and kids[k].get("rend") is None \
            and local(kids[k + 1]) == "p" and kids[k + 1].get("rend") == "center":
        k += 2
    return kids[k] if k < len(kids) and local(kids[k]) == "p" else None


def main():
    tree = thml_to_tei.convert(BOOK_SRC / "morning-and-evening.thml.xml")
    body = tree.getroot().find(f".//{T}body")
    entries, skipped, seen, openings, fallback = [], [], 0, 0, []
    for div in body.findall(f"{T}div"):
        ident = div.get(XML_ID)
        containers = [el for el in div.iter(*[T + n for n in SC_CONTAINERS])]
        texts = ["\x02" + norm(printed(el)) + "\x03" for el in containers]
        opening = opening_p(div)
        for block in div:
            if local(block) not in ("p", "quote") or block.get("rend") == "center":
                continue
            for line in ([block] if local(block) == "p" else block.iter(f"{T}l")):
                cs = []
                chars(line, line, cs)
                raw = "".join(c for c, _ in cs)
                for m in RUN.finditer(raw):
                    w = m.group()
                    letters = re.sub(r"[^A-Z]", "", w)
                    if len(letters) < 2 or ROMAN.match(w.replace(" ", "")):
                        continue
                    seen += 1
                    if block is opening and not re.sub(r"[\s“‘\"'(]", "", raw[:m.start()]):
                        openings += 1
                        continue
                    owners = {o for _, o in cs[m.start():m.end()]}
                    if len(owners) != 1:
                        skipped.append((ident, w, "part italic"))
                        continue
                    own = owners.pop()
                    ocs = []
                    chars(own, own, ocs)
                    otext = "".join(c for c, _ in ocs)
                    # the run's place in its container
                    start = sum(1 for _, o in cs[:m.start()]
                                if o is own or own in o.iterancestors())
                    assert otext[start:start + len(w)] == w, (ident, w)
                    end = start + len(w)
                    left = otext[:start]
                    right = otext[end:]
                    lw = re.findall(r"\S+\s*", left)       # words with their spaces
                    rw = re.findall(r"\s*\S+", right)
                    nl = nr = 0
                    found = None
                    for step in range(60):
                        before = "".join(lw[len(lw) - nl:]) if nl else ""
                        after = "".join(rw[:nr])
                        at_start = nl == len(lw)
                        at_end = nr == len(rw)
                        pat = pattern(before, w, after, at_start, at_end)
                        if count(texts, pat) == 1 and pat in "\x02" + norm(otext) + "\x03":
                            found = entry_text(before, w, after, at_start, at_end)
                            break
                        if step % 2 == 0 and nr < len(rw):
                            nr += 1
                        elif nl < len(lw):
                            nl += 1
                        elif nr < len(rw):
                            nr += 1
                        else:
                            break
                    if found is None:
                        # printed alike elsewhere but for case, or the same words in a block
                        # and an italic run inside it: the whole block, which colophon's
                        # smallcaps_phrases settles (the innermost; the one in this case)
                        found = entry_text(left, w, right, True, True)
                        fallback.append((ident, w))
                    entries.append([ident, found])
    (BOOK_SRC / "smallcaps.json").write_text(
        json.dumps(entries, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    print(f"{seen} capital runs: {openings} drop-cap openings (ordinary case, not small "
          f"capitals), {len(entries)} entries ({len(fallback)} by their whole block), "
          f"{len(skipped)} left out")
    for f in fallback:
        print("  whole block:", *f)
    for s in skipped:
        print("  left out:", *s)


if __name__ == "__main__":
    main()
