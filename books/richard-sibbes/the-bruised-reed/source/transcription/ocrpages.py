"""The 1635 OCR, page by page: Kraken's ALTO lines sorted into running head, body, margin notes and
catchword, words joined across line-end hyphens; Tesseract's words likewise from its TSV boxes.

Page = dict(frame, head=[words], body=[word dicts], margin=[[words] per line], catch=[words]).
A word dict: s (text, long s kept), line (index), box (x, y, w, h), conf."""
import csv, re, statistics
from pathlib import Path
from lxml import etree

W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
B = W / "ocr-1635"
A = "{http://www.loc.gov/standards/alto/ns-v4#}"
HYPH = ("-", "¬", "⸗", "=")


def alto_lines(frame):
    p = B / f"kraken/pages/{frame:06d}.xml"
    if not p.exists():
        return []
    root = etree.parse(str(p)).getroot()
    lines = []
    for tl in root.iter(f"{A}TextLine"):
        ws = [dict(s=s.get("CONTENT"), box=(int(s.get("HPOS")), int(s.get("VPOS")), int(s.get("WIDTH")),
                                             int(s.get("HEIGHT"))), conf=float(s.get("WC") or 0))
              for s in tl.iter(f"{A}String") if s.get("HPOS") is not None and (s.get("CONTENT") or "").strip()]
        if not ws:
            continue
        x, y, w, h = (int(tl.get(k)) for k in ("HPOS", "VPOS", "WIDTH", "HEIGHT"))
        bl = [int(v) for v in (tl.get("BASELINE") or "").split()]
        base = statistics.mean(bl[1::2]) if bl else y + h
        lines.append(dict(x=x, y=y, w=w, h=h, base=base, words=ws))
    return lines


def tess_lines(frame):
    p = B / f"tesseract/pages/{frame:06d}.tsv"
    if not p.exists():
        return []
    rows = list(csv.DictReader(p.open(), delimiter="\t", quoting=csv.QUOTE_NONE))
    by = {}
    for r in rows:
        if r["level"] != "5" or not (r["text"] or "").strip():
            continue
        k = (r["block_num"], r["par_num"], r["line_num"])
        by.setdefault(k, []).append(dict(s=r["text"].strip(), box=(int(r["left"]), int(r["top"]),
                                         int(r["width"]), int(r["height"])), conf=float(r["conf"]) / 100))
    lines = []
    for ws in by.values():
        x0 = min(w["box"][0] for w in ws); y0 = min(w["box"][1] for w in ws)
        x1 = max(w["box"][0] + w["box"][2] for w in ws); y1 = max(w["box"][1] + w["box"][3] for w in ws)
        lines.append(dict(x=x0, y=y0, w=x1 - x0, h=y1 - y0, base=y1, words=ws))
    return lines


def classify(lines):
    """Sort lines into head / body / margin / catch."""
    if not lines:
        return dict(head=[], body=[], margin=[], catch=[])
    lines = sorted(lines, key=lambda l: l["base"])
    wide = max(l["w"] for l in lines)
    full = [l for l in lines if l["w"] > 0.6 * wide]
    left = statistics.median(l["x"] for l in full)
    right = statistics.median(l["x"] + l["w"] for l in full)
    bw = right - left
    head, body, margin, catch = [], [], [], []
    for l in lines:
        cx = l["x"] + l["w"] / 2
        if l["x"] + l["w"] < left + 0.12 * bw or l["x"] > right - 0.12 * bw:
            margin.append(l)
        else:
            body.append(l)
    # running head: the first body line if it carries a page number or the running title, short type
    if body:
        first = body[0]
        txt = " ".join(w["s"] for w in first["words"])
        if re.search(r"\d", txt) or re.search(r"(?i)bruised|reed|preface|epistle|dedicat|table|contents|flax|reader", txt):
            if len(first["words"]) <= 8:
                head.append(body.pop(0))
    # catchword (and signature): last line, short, set to the right
    sig = re.compile(r"^[A-Z][a-z]?\s?[0-9ivxl]*$")
    while body:
        last = body[-1]
        ws = [w["s"] for w in last["words"]]
        if (last["w"] < 0.4 * bw and last["x"] > left + 0.45 * bw) or \
           (len(ws) <= 4 and sig.match(ws[0]) and last["x"] > left + 0.15 * bw) or \
           (len(ws) <= 3 and len(body) > 3 and last["base"] - body[-2]["base"] > 1.6 * (body[-2]["base"] - body[-3]["base"])):
            catch.insert(0, body.pop())
        else:
            break
    return dict(head=head, body=body, margin=margin, catch=catch)


def join_words(lines):
    """Words of the lines in order, a line-end hyphen joined to the next line's first word."""
    out = []
    for li, l in enumerate(lines):
        lb = (l["x"], l["y"], l["x"] + l["w"], l["y"] + l["h"])
        ws = [dict(w, line=li, lbox=lb) for w in l["words"]]
        if out and out[-1].get("open") and ws:
            prev = out.pop()
            ws[0] = dict(ws[0], s=prev["s"] + ws[0]["s"], joined=True, box0=prev["box"], lbox0=prev["lbox"])
        if ws and ws[-1]["s"].endswith(HYPH) and len(ws[-1]["s"]) > 1:
            ws[-1] = dict(ws[-1], s=ws[-1]["s"].rstrip("".join(HYPH)), open=True)
        out.extend(ws)
    for w in out:
        w.pop("open", None)
    return out


def page(frame, engine="kraken"):
    lines = alto_lines(frame) if engine == "kraken" else tess_lines(frame)
    c = classify(lines)
    return dict(frame=frame, head=[w["s"] for l in c["head"] for w in l["words"]],
                body=join_words(c["body"]),
                margin=[[w["s"] for w in l["words"]] for l in c["margin"]],
                margin_lines=c["margin"],
                catch=[w["s"] for l in c["catch"] for w in l["words"]])


def frames():
    return sorted(int(p.stem) for p in (B / "pages").glob("*.png"))
