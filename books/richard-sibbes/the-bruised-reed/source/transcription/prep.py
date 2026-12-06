"""Step 1 of the 1635 transcription: the 1630 TCP (A12171) made plain enough to edit word by word.

Out: t1635/a1630-norm.xml. Line-end hyphens joined (the 1635 lines break elsewhere); the macron
mark kept as a combining macron in the word; decorated initials unwrapped; the TCP's duplicate-page
gaps dropped; every illegible gap a placeholder "●" (one per gap) and every foreign gap "⟨G⟩", to be
read from the 1635 page. Nothing else changes.
"""
import re, sys, unicodedata
from pathlib import Path
from lxml import etree

W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
NS = "http://www.tei-c.org/ns/1.0"; T = "{%s}" % NS


def add_text_before(el, s):
    """Put s where el is (el about to be removed): onto the previous sibling's tail or the parent's text."""
    prev = el.getprevious()
    if prev is not None:
        prev.tail = (prev.tail or "") + s
    else:
        par = el.getparent()
        par.text = (par.text or "") + s


def unwrap(el, replacement=None):
    s = (replacement if replacement is not None else "".join(el.itertext())) + (el.tail or "")
    add_text_before(el, s)
    el.getparent().remove(el)


def main():
    tree = etree.parse(str(W / "sources/tcp-A12171/A12171.xml"))
    text = tree.find(f".//{T}text")
    # pretty-print white space between g/gap siblings, or leading one, is not a space (colophon lesson 2)
    atoms = lambda e: isinstance(e.tag, str) and e.tag in (f"{T}g", f"{T}gap")
    for el in list(text.iter(f"{T}g", f"{T}gap")):
        prev = el.getprevious()
        if prev is not None and atoms(prev) and prev.tail and not prev.tail.strip() and "\n" in prev.tail:
            prev.tail = ""
        if prev is None and el.getparent().text and not el.getparent().text.strip() and "\n" in el.getparent().text:
            el.getparent().text = ""
        if el.get("ref") == "char:EOLhyphen" and el.tail and not el.tail.strip() and "\n" in el.tail:
            el.tail = ""
    for g in list(text.iter(f"{T}g")):
        ref = g.get("ref")
        if ref == "char:EOLhyphen":
            # the TCP keeps the line's white space after the hyphen; drop it, the word is one
            tail = g.tail or ""
            if tail[:1].isspace() and re.match(r"\s*\S", tail):
                g.tail = tail.lstrip()
            unwrap(g, "")
        elif ref == "char:cmbAbbrStroke":
            unwrap(g, "̄")
        elif ref == "char:punc":
            unwrap(g, "▪")
    for s in list(text.iter(f"{T}seg")):
        if s.get("rend") == "decorInit":
            unwrap(s)
    for gap in list(text.iter(f"{T}gap")):
        r = gap.get("reason")
        if r == "duplicate":
            gap.getparent().remove(gap) if not gap.tail else unwrap(gap, "")
        elif r == "foreign":
            unwrap(gap, "⟨G⟩")
        else:
            unwrap(gap, "●")
    # an EOL hyphen joined across an element (a note between the halves) leaves "lif<note/>ted": fine.
    for el in text.iter():
        if isinstance(el.tag, str):
            if el.text: el.text = unicodedata.normalize("NFC", el.text)
            if el.tail: el.tail = unicodedata.normalize("NFC", el.tail)
    out = W / "t1635/a1630-norm.xml"
    tree.write(str(out), encoding="utf-8", xml_declaration=True)
    print("wrote", out)


if __name__ == "__main__":
    main()
