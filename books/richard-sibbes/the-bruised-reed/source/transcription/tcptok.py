"""The 1630 TCP (t1635/a1630-norm.xml) as tokens that point back into the tree, so a word can be
replaced, removed, or have text inserted after it, and a page break set before it.

Token: dict(i, s (the text), kind 'w'|'p' (word or punctuation), stream ('body' or 'note:N'),
node (the element whose .text or .tail holds it), attr ('text'|'tail'), a, b (offsets), sp (white
space before it, in the source), hi (inside an italic hi), div (the top division's type),
block (the enclosing block element: p, head, item, ...)."""
import re
from lxml import etree

NS = "http://www.tei-c.org/ns/1.0"; T = "{%s}" % NS
TOKEN = re.compile(r"[\w●⟨⟩̄'’]+|[^\w\s]", re.U)
BLOCKS = {"p", "head", "item", "bibl", "q", "salute", "signed", "trailer", "label", "closer", "opener"}
SKIP = {"desc"}


def local(e):
    return etree.QName(e).localname if isinstance(e.tag, str) else None


def tokens(root):
    out = []
    notes = {}

    def emit(node, attr, s, ctx):
        pos = 0
        for m in TOKEN.finditer(s):
            sp = s[pos:m.start()]
            pos = m.end()
            w = m.group(0)
            out.append(dict(i=len(out), s=w, kind="w" if re.search(r"[\w●⟨&]", w) else "p",
                            node=node, attr=attr, a=m.start(), b=m.end(), sp=sp, **ctx))

    def walk(el, ctx):
        n = local(el)
        if n is None or n in SKIP:
            return
        c = dict(ctx)
        if n == "note":
            notes.setdefault(id(el), len(notes))
            c["stream"] = f"note:{notes[id(el)]}"
            c["note"] = el
        if n == "hi" and el.get("rend") != "sup":
            c["hi"] = True
        if n in BLOCKS and "note" not in c:
            c["block"] = el
        if n == "div" and el.getparent() is not None and local(el.getparent()) in ("front", "body", "back"):
            c["div"] = el.get("type")
        if n == "pb":
            out.append(dict(i=len(out), s="", kind="pb", node=el, attr=None, a=0, b=0, sp="", **c))
        elif el.text:
            emit(el, "text", el.text, c)
        for ch in el:
            walk(ch, c)
            if ch.tail:
                emit(ch, "tail", ch.tail, c)

    text = root.find(f".//{T}text")
    walk(text, dict(stream="body", hi=False, div=None, block=None))
    return out
