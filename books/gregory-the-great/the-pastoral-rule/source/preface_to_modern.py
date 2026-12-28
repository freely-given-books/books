"""Barmby's preface stands in both editions, word for word: this copies it from chapters/typ to
chapters/modern. Run after a change to it: python3 source/preface_to_modern.py"""
from pathlib import Path

B = Path(__file__).resolve().parent.parent
head, body = (B / "chapters/typ/barmby-preface.typ").read_text(encoding="utf-8").split("\n", 1)
assert head == "== Barmby’s Preface", head
(B / "chapters/modern/barmby-preface.typ").write_text(
    f"== Preface\n\n#align(center)[#emph[James Barmby, 1895]]\n{body}", encoding="utf-8")
