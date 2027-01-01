"""Step 2: the 1630 TCP's words against Kraken's reading of the 1635 printing (body text, notes
apart), and Tesseract's reading against Kraken's, page by page.

Out: t1635/ocr.json (every frame's Kraken and Tesseract words, with Tesseract's counterpart of
each Kraken word) and t1635/align.json (opcodes between the TCP's body words and the OCR words)."""
import difflib, json, os, re, sys
from pathlib import Path
from lxml import etree
sys.path.insert(0, str(Path(__file__).parent))
import ocrpages, tcptok

W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
TOKEN = re.compile(r"[\w̄'’]+|[^\w\s]", re.U)


def norm(w):
    if w == "&":
        return "and"
    w = w.lower().replace("ſ", "s").replace("̄", "")
    w = w.replace("f", "s")             # long s read as f
    w = w.replace("v", "u").replace("j", "i").replace("y", "i").replace("w", "uu")
    w = re.sub(r"[^a-z0-9●⟨⟩]", "", w)
    w = re.sub(r"(.)\1+", r"\1", w)
    return w[:-1] if len(w) > 3 and w.endswith("e") else w


def split(words):
    """OCR words into tokens (words and punctuation), keeping each token's source word index."""
    out = []
    for k, w in enumerate(words):
        for m in TOKEN.finditer(w["s"]):
            t = m.group(0)
            out.append(dict(s=t, kind="w" if re.search(r"[\w&]", t) else "p", src=k,
                            box=w.get("box"), lbox=w.get("lbox"), conf=w.get("conf"),
                            joined=w.get("joined", False), box0=w.get("box0"), lbox0=w.get("lbox0")))
    return out


def main():
    root = etree.parse(str(W / os.environ.get("SRC", "t1635/a1630-norm.xml"))).getroot()
    toks = tcptok.tokens(root)
    tw = [t for t in toks if t["stream"] == "body" and t["kind"] == "w"]
    pages = []
    ow = []                                   # OCR body words in reading order: (frame, k)
    skip = set(json.loads((W / "t1635/skip-frames.json").read_text()))
    for f in ocrpages.frames():
        if f in skip:
            continue
        kp = ocrpages.page(f, "kraken")
        tp = ocrpages.page(f, "tesseract")
        kt = split(kp["body"]); tt = split(tp["body"])
        kn = [norm(x["s"]) for x in kt if x["kind"] == "w"]
        tn = [norm(x["s"]) for x in tt if x["kind"] == "w"]
        kws = [x for x in kt if x["kind"] == "w"]
        tws = [x for x in tt if x["kind"] == "w"]
        kpos = [n for n, x in enumerate(kt) if x["kind"] == "w"]
        tpos = [n for n, x in enumerate(tt) if x["kind"] == "w"]
        # Tesseract counterpart of each Kraken word
        sm = difflib.SequenceMatcher(None, kn, tn, autojunk=False)
        cp = [None] * len(kws)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
                for d in range(i2 - i1):
                    cp[i1 + d] = tpos[j1 + d]
        pages.append(dict(frame=f, head=kp["head"], catch=kp["catch"], margin=kp["margin"],
                          tmargin=tp["margin"], kraken=kt, tess=tt,
                          words=[dict(s=x["s"], t=(tt[cp[i]]["s"] if cp[i] is not None else None), tpos=cp[i],
                                      kpos=kpos[i], box=x["box"], lbox=x["lbox"], conf=x["conf"],
                                      joined=x["joined"], box0=x["box0"], lbox0=x["lbox0"]) for i, x in enumerate(kws)]))
        for i in range(len(kws)):
            ow.append((f, i))
    (W / "t1635/ocr.json").write_text(json.dumps(pages, ensure_ascii=False))
    a = [norm(t["s"]) for t in tw]
    byf = {p["frame"]: p for p in pages}
    b = [norm(byf[f]["words"][i]["s"]) for f, i in ow]
    print("TCP body words", len(a), "OCR body words", len(b), flush=True)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    ops = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        ops.append(dict(op=op, t=[tw[i]["i"] for i in range(i1, i2)], o=[list(ow[j]) for j in range(j1, j2)]))
    (W / os.environ.get("ALIGN", "t1635/align.json")).write_text(json.dumps(ops))
    from collections import Counter
    c = Counter(); n = Counter()
    for o in ops:
        c[o["op"]] += 1; n[o["op"]] += max(len(o["t"]), len(o["o"]))
    print("ops", dict(c), "words", dict(n), "ratio", round(sm.ratio(), 3))


if __name__ == "__main__":
    main()
