"""Step 3: what the 1635 page shows at each TCP word, from the alignment.

For every TCP body word paired with a Kraken word (and Tesseract's word at that place):
  keep    Kraken reads the TCP's word (or differs only by a long s read as f, or Tesseract alone
          agrees with the TCP: a Kraken slip)
  ocr2    Kraken and Tesseract agree on another form: the 1635 form, to be confirmed on the page
  judge   the three disagree: read on the page (vision model, then by hand where it is unsure)
Runs the aligner could not pair word for word, and runs only one side has, are listed as regions
for reading by hand (big ones are the 1635 additions). Punctuation between two paired words is
taken from 1635 where both OCRs agree on it and it differs from the TCP.

Out: t1635/decide.json"""
import json, os, re, sys, unicodedata
from collections import Counter
from pathlib import Path
from lxml import etree
sys.path.insert(0, str(Path(__file__).parent))
import tcptok

W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
SKIP_FRAMES = set(json.loads((W / "t1635/skip-frames.json").read_text()))


def canon(w):
    if w is None:
        return None
    w = w.replace("ſ", "s").replace("ß", "ss").replace("ﬅ", "st").replace("æ", "ae")
    w = unicodedata.normalize("NFD", w).replace("̃", "̄")
    return unicodedata.normalize("NFC", w)


def fs(w):
    return None if w is None else w.replace("f", "s")


def main():
    root = etree.parse(str(W / os.environ.get("SRC", "t1635/a1630-norm.xml"))).getroot()
    toks = tcptok.tokens(root)
    pages = {p["frame"]: p for p in json.loads((W / "t1635/ocr.json").read_text())}
    ops = json.loads((W / os.environ.get("ALIGN", "t1635/align.json")).read_text())
    words, regions = [], []
    pair = {}                       # TCP token i -> (frame, k)
    last = None
    for o in ops:
        anchor = last
        if o["t"]:
            last = o["t"][-1]
        if o["op"] == "equal" or (o["op"] == "replace" and len(o["t"]) == len(o["o"])):
            for ti, (f, k) in zip(o["t"], o["o"]):
                pair[ti] = (f, k)
                t = toks[ti]["s"]; ow = pages[f]["words"][k]
                T, K, S = canon(t), canon(ow["s"]), canon(ow["t"])
                if T == K:
                    continue
                if fs(K) == fs(T) or (S is not None and (S == T or fs(S) == fs(T))):
                    v = "keep"
                elif S is not None and fs(K) == fs(S):
                    v = "ocr2"
                else:
                    v = "judge"
                if v != "keep":
                    words.append(dict(tok=ti, tcp=T, kraken=K, tess=S, frame=f, k=k, verdict=v,
                                      same=o["op"] == "equal", box=ow["box"], lbox=ow["lbox"],
                                      box0=ow.get("box0"), lbox0=ow.get("lbox0")))
        else:
            tj = canon("".join(toks[i]["s"] for i in o["t"]))
            kj = canon("".join(pages[f]["words"][k]["s"] for f, k in o["o"]))
            if tj and kj and fs(tj) == fs(kj):
                kind = "space"
            elif tj and kj and fs(tj).lower() == fs(kj).lower():
                kind = "space-case"
            elif len(o["o"]) >= 6 and len(o["o"]) > 2 * len(o["t"]):
                kind = "addition"
            elif not o["o"]:
                kind = "missing"
            else:
                kind = "small"
            regions.append(dict(kind=kind, op=o["op"], toks=o["t"], ocr=o["o"], anchor=anchor,
                                tcp=" ".join(toks[i]["s"] for i in o["t"]),
                                kraken=" ".join(pages[f]["words"][k]["s"] for f, k in o["o"]),
                                frames=sorted({f for f, _ in o["o"]})))
    # punctuation between paired neighbours
    body = [t for t in toks if t["stream"] == "body"]
    punct = []
    prev = None
    for t in body:
        if t["kind"] != "w":
            continue
        if prev is not None and prev["i"] in pair and t["i"] in pair:
            f1, k1 = pair[prev["i"]]; f2, k2 = pair[t["i"]]
            tp = [x["s"] for x in toks[prev["i"] + 1:t["i"]] if x["kind"] == "p" and x["stream"] == "body"]
            if f1 == f2 and k2 == k1 + 1:
                P = pages[f1]
                a, b = P["words"][k1]["kpos"], P["words"][k2]["kpos"]
                kp = [x["s"] for x in P["kraken"][a + 1:b] if x["kind"] == "p"]
                ta, tb = P["words"][k1]["tpos"], P["words"][k2]["tpos"]
                sp = [x["s"] for x in P["tess"][ta + 1:tb] if x["kind"] == "p"] if ta is not None and tb is not None else None
                kp = [c for c in kp if c not in "¬"]
                if kp != tp:
                    punct.append(dict(after=prev["i"], before=t["i"], tcp="".join(tp), kraken="".join(kp),
                                      tess=None if sp is None else "".join(sp), frame=f1, k=k1,
                                      box=P["words"][k1]["box"], lbox=P["words"][k1]["lbox"],
                                      box0=P["words"][k1].get("box0"), lbox0=P["words"][k1].get("lbox0"),
                                      verdict="ocr2" if sp is not None and kp == sp else "keep"))
        prev = t
    out = dict(words=words, regions=regions, punct=punct)
    (W / os.environ.get("DECIDE", "t1635/decide.json")).write_text(json.dumps(out, ensure_ascii=False, indent=0))
    print("words", Counter(w["verdict"] for w in words))
    print("punct", Counter(p["verdict"] for p in punct))
    print("regions", Counter(r["kind"] for r in regions))
    print("small by size", Counter(min(9, max(len(r["toks"]), len(r["ocr"]))) for r in regions if r["kind"] == "small"))


if __name__ == "__main__":
    main()
