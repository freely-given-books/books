"""Step 7: the 1635 transcription. Applies to the 1630 TCP (t1635/a1630-norm.xml) everything read
from the 1635 page: the word and punctuation readings (decide.json, word-decisions.txt), the regions
read by eye (region-decisions.txt), the passages 1635 added (additions/aNN.txt), the 1635 margin
notes (margins/fNNN.json) in place of the 1630 notes, the 1635 page breaks, the 1635 contents
(toc/toc-1635.xml) and the title page (title-1632.xml, the 1635 film lacking one).

Out: t1635/bruised-reed-1635.tcp.xml, and t1635/apply-log.txt (every skipped or doubtful edit)."""
import json, re, sys, unicodedata
from collections import defaultdict
from pathlib import Path
from lxml import etree
sys.path.insert(0, str(Path(__file__).parent))
import tcptok
from align import norm
from decide import canon

W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
T1 = W / "t1635"
NS = "http://www.tei-c.org/ns/1.0"; T = "{%s}" % NS
SPLIT = ""          # paragraph break inside an inserted fragment
log = []


def read_kv(path):
    out = {}
    for ln in path.read_text().splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        k, v = ln.split(":", 1)
        out[k.strip()] = v.strip()
    return out


CONF = [("h", "b"), ("s", "f"), ("c", "e"), ("n", "u"), ("l", "i"), ("t", "r"), ("e", "o"),
        ("a", "o"), ("m", "w"), ("v", "w"), ("i", "t"), ("h", "k"), ("s", "l")]


def confusable(t, k):
    """t and k the same length and differing only by letters the OCRs mistake for each other
    (italic h/b, long s/f, c/e ...): then the OCRs' agreed form is more likely their error."""
    if len(t) != len(k) or t == k:
        return False
    for a, b in zip(t, k):
        if a != b and (a.lower(), b.lower()) not in CONF and (b.lower(), a.lower()) not in CONF:
            return False
    return True


def frag(s):
    """Text of a reading or an addition as an XML fragment string: escapes bare & and <, keeps the
    markup the readers wrote (<hi>, <note>), ¶ -> paragraph break, ⟦fN⟧ -> page break."""
    s = unicodedata.normalize("NFC", s)
    s = re.sub(r"&(?![a-z]+;|#)", "&amp;", s)
    s = re.sub(r"\s*¶\s*", SPLIT, s)
    s = re.sub(r"⟦f(\d+)⟧", lambda m: pb_xml(int(m.group(1))), s)
    s = re.sub(r"<note>", '<note place="margin">', s)
    s = re.sub(r"\s+", " ", s)
    return s


def page_no(f):
    if f < 51:
        return None
    return f - 50 if f <= 123 else f - 52


def pb_xml(f):
    n = page_no(f)
    return f'<pb{" n=%s" % chr(34) + str(n) + chr(34) if n else ""} facs="f1635:{f}"/>'


def main():
    tree = etree.parse(str(T1 / "a1630-norm.xml"))
    root = tree.getroot()
    toks = tcptok.tokens(root)
    pages = {p["frame"]: p for p in json.loads((T1 / "ocr.json").read_text())}
    ops_al = json.loads((T1 / "align.json").read_text())
    d = json.loads((T1 / "decide.json").read_text())
    wd = read_kv(T1 / "word-decisions.txt")
    rd = read_kv(T1 / "region-decisions.txt")
    regions = json.loads((T1 / "regions.json").read_text())
    reg_by_key = {r["key"]: r for r in regions}

    skipdiv = {"table_of_contents", "title_page"}
    edits = defaultdict(list)           # (id(node), attr) -> [(a, b, text, kind, source)]
    nodes = {}

    def add(t, a, b, text, src, prio=0):
        key = (id(t["node"]), t["attr"])
        nodes[key] = (t["node"], t["attr"])
        edits[key].append((a, b, text, prio, src))

    def tok_start(t):       # offset of the token's preceding white space
        return t["a"] - len(t["sp"])

    pair = {}
    for o in ops_al:
        if o["op"] == "equal" or (o["op"] == "replace" and len(o["t"]) == len(o["o"])):
            for ti, fk in zip(o["t"], o["o"]):
                pair[ti] = tuple(fk)
    inv = {v: k for k, v in pair.items()}
    done_tok = set()

    # 1. words
    for w in d["words"]:
        t = toks[w["tok"]]
        if t["div"] in skipdiv:
            continue
        v = wd.get(str(w["tok"]))
        if v is None:
            if w["verdict"] != "ocr2":
                log.append(f"word {w['tok']} undecided ({w['tcp']}/{w['kraken']}/{w['tess']}): kept")
                continue
            v = w["kraken"]
            if confusable(w["tcp"], v):
                log.append(f"word {w['tok']}: {w['tcp']} -> {v} only by letters the OCRs confuse, kept")
                continue
        elif v == "K":
            v = w["kraken"]
        elif v == "S":
            v = w["tess"]
        elif v == "T":
            continue
        if v is None:
            log.append(f"word {w['tok']}: chosen reading is empty, kept")
            continue
        if v == "-":
            add(t, tok_start(t), t["b"], "", f"word {w['tok']} deleted")
        else:
            add(t, t["a"], t["b"], frag(v), f"word {w['tok']} {t['s']} -> {v}")
        done_tok.add(w["tok"])

    # 1b. TCP s that the print has as f
    for k, v in read_kv(T1 / "token-fixes.txt").items():
        t = toks[int(k)]
        add(t, t["a"], t["b"], v, f"token fix {k} {t['s']} -> {v}")
        done_tok.add(int(k))

    # 2. regions read by eye
    body = [t for t in toks if t["stream"] == "body"]
    bpos = {t["i"]: n for n, t in enumerate(body)}
    for key, v in rd.items():
        if v in ("=", "C"):
            continue
        r = reg_by_key.get(key)
        if r is None:
            log.append(f"region {key}: not in regions.json")
            continue
        if r["toks"]:
            first, last = r["toks"][0], r["toks"][-1]
            span = body[bpos[first]:bpos[last] + 1]
            if v.startswith("HEAD:"):
                log.append(f"region {key}: HEAD on a TCP span not supported")
                continue
            text = "" if v in ("-", "-m") else frag(v)
            t0 = span[0]
            if text:
                add(t0, t0["a"], t0["b"], text, f"region {key} -> {v}", 1)
            else:
                add(t0, tok_start(t0), t0["b"], "", f"region {key} deleted", 1)
            for t in span[1:]:
                add(t, tok_start(t), t["b"], "", f"region {key} (rest)", 1)
            done_tok.update(x["i"] for x in span)
        else:
            if v in ("-", "-m"):
                continue
            t = toks[int(key[1:])]
            if v.startswith("HEAD:"):
                add(t, t["b"], t["b"], f"{SPLIT}{v[5:]}", f"region {key} head", 2)
            else:
                add(t, t["b"], t["b"], " " + frag(v), f"region {key} insert {v}", 2)

    # 3. additions
    specs = json.loads((T1 / "additions/specs.json").read_text())
    adds = [r for r in d["regions"] if r["kind"] == "addition"]
    for s in specs:
        path = T1 / f"additions/{s['id']}.txt"
        if not path.exists():
            log.append(f"addition {s['id']}: no file")
            continue
        # the current region: the addition region whose OCR text begins as the spec's
        cand = [r for r in adds if r["frames"][:1] == s["frames"][:1]]
        if not cand:
            log.append(f"addition {s['id']}: no region now")
            continue
        r = max(cand, key=lambda r: len(r["ocr"]))
        text = frag(path.read_text().strip())
        if r["toks"]:
            span = body[bpos[r["toks"][0]]:bpos[r["toks"][-1]] + 1]
            t0 = span[0]
            add(t0, tok_start(t0), t0["b"], " " + text, f"addition {s['id']} over {r['tcp']!r}", 3)
            for t in span[1:]:
                add(t, tok_start(t), t["b"], "", f"addition {s['id']} (rest)", 3)
            done_tok.update(x["i"] for x in span)
        else:
            t = toks[r["anchor"]]
            # after the anchor's own punctuation
            j = t["i"] + 1
            while j < len(toks) and toks[j]["kind"] == "p" and toks[j]["node"] is t["node"] and toks[j]["attr"] == t["attr"] and not toks[j]["sp"]:
                t = toks[j]; j += 1
            node = t["node"]
            if t["attr"] == "text" and tcptok.local(node) == "hi" and len(node) == 0 and \
                    not (node.text or "")[t["b"]:].strip():
                # the anchor ends an italic run: the addition goes after it, not inside it
                t = dict(t, attr="tail", a=0, b=0)
                if node.tail is None:
                    node.tail = ""
            add(t, t["b"], t["b"], " " + text, f"addition {s['id']} after {t['s']!r}", 3)
        s["region_ocr"] = r["ocr"]
    in_addition = {tuple(x) for s in specs for x in s.get("region_ocr", [])}

    # 4. punctuation both OCRs agree on
    for p in d["punct"]:
        if p["verdict"] != "ocr2":
            continue
        a, b = toks[p["after"]], toks[p["before"]]
        if a["div"] in skipdiv or a["i"] in done_tok or b["i"] in done_tok:
            continue
        mids = [t for t in toks[a["i"] + 1:b["i"]] if t["kind"] == "p" and t["stream"] == "body"]
        if any(t["node"] is not a["node"] for t in mids):
            log.append(f"punct after {a['i']}: across elements, kept")
            continue
        for t in mids:
            add(t, t["a"], t["b"], "", f"punct {a['i']} -{t['s']}")
        k = p["kraken"]
        if "." in k and "." not in p["tcp"] and b["s"][:1].islower():
            continue          # a speck the OCRs both read as a stop before a lower-case word
        k = k.replace("(", " (") if "(" in k else k
        if k:
            add(a, a["b"], a["b"], k, f"punct {a['i']} +{k}", 4)

    # 5. drop the 1630 margin notes and page breaks (body and front, not contents/title)
    drop_notes, drop_pbs = [], []
    for el in root.iter(f"{T}note", f"{T}pb"):
        div = el
        while div is not None and not (div.tag == f"{T}div" and div.getparent().tag in (f"{T}front", f"{T}body")):
            div = div.getparent()
        if div is not None and div.get("type") in skipdiv:
            continue
        (drop_notes if el.tag == f"{T}note" else drop_pbs).append(el)

    # 6. 1635 notes and page breaks: markers at TCP tokens
    def tcp_for(f, k, step):
        ws = pages[f]["words"]
        while 0 <= k < len(ws):
            if (f, k) in in_addition:
                return None
            if (f, k) in inv:
                return inv[(f, k)]
            k += step
        return None

    skip = set(json.loads((T1 / "skip-frames.json").read_text()))
    for f in sorted(pages):
        if f in skip or 43 <= f <= 50:
            continue
        ws = pages[f]["words"]
        if not ws:
            continue
        if (f, 0) not in in_addition:
            ti = tcp_for(f, 0, 1)
            if ti is not None:
                t = toks[ti]
                add(t, t["a"], t["a"], pb_xml(f), f"pb f{f}", 5)
            else:
                log.append(f"pb f{f}: no paired word")
        mp = T1 / f"margins/f{f:03d}.json"
        if not mp.exists():
            log.append(f"notes f{f}: no margin file")
            continue
        # body lines of the page by height: line n -> the Kraken words on it
        packet_lines = None
        for note in json.loads(mp.read_text()):
            ln = note["line"]
            lines = sorted({tuple(w["lbox"]) for w in ws}, key=lambda b: b[1])
            if not (1 <= ln <= len(lines)):
                ln = max(1, min(len(lines), ln))
            lb = lines[ln - 1]
            on = [k for k, w in enumerate(ws) if tuple(w["lbox"]) == lb]
            if any((f, k) in in_addition for k in on):
                continue          # the addition's reader placed it
            ti = tcp_for(f, on[-1], -1) if on else None
            if ti is None:
                log.append(f"note f{f} line {note['line']}: no anchor for {note['text']!r}")
                continue
            t = toks[ti]
            j = t["i"] + 1
            while j < len(toks) and toks[j]["kind"] == "p" and toks[j]["node"] is t["node"] and toks[j]["attr"] == t["attr"] and not toks[j]["sp"]:
                t = toks[j]; j += 1
            add(t, t["b"], t["b"], f'<note place="margin">{frag(note["text"])}</note>', f"note f{f}", 6)

    # 7. apply the edits text node by text node, markers for fragments
    marks = {}
    for key, ops in edits.items():
        node, attr = nodes[key]
        s = node.text if attr == "text" else node.tail
        ops.sort(key=lambda o: (o[0], o[1], o[3]))
        out, pos = [], 0
        for a, b, text, prio, src in ops:
            if a < pos:
                if a == b:
                    a = b = pos
                else:
                    log.append(f"overlap, skipped: {src}")
                    continue
            out.append(s[pos:a])
            if re.search(r"[<]", text) or "&amp;" in text:
                m = f"{len(marks)}"
                marks[m] = text
                out.append(m)
            else:
                out.append(text)
            pos = max(pos, b)
        out.append(s[pos:])
        new = "".join(out)
        if attr == "text":
            node.text = new
        else:
            node.tail = new
    for el in drop_notes + drop_pbs:
        par = el.getparent()
        tail = el.tail or ""
        prev = el.getprevious()
        if prev is not None:
            prev.tail = (prev.tail or "") + tail
        else:
            par.text = (par.text or "") + tail
        par.remove(el)

    # contents and title page from their own transcriptions
    front = root.find(f".//{T}front")
    for typ, path in (("table_of_contents", T1 / "toc/toc-1635.xml"), ("title_page", T1 / "title-1632.xml")):
        old = front.find(f"{T}div[@type='{typ}']")
        new = etree.parse(str(path)).getroot()
        new.tail = old.tail
        front.replace(old, new)

    xml = etree.tostring(root, encoding="unicode")
    for m, text in marks.items():
        xml = xml.replace(m, text.replace("&", "&amp;").replace("&amp;amp;", "&amp;")
                          if False else text)
    xml = splits(xml)
    xml = re.sub(r"[ \t]+(</p>)", r"\1", xml)
    out = T1 / "bruised-reed-1635.tcp.xml"
    out.write_text('<?xml version="1.0" encoding="UTF-8"?>\n' + xml)
    etree.parse(str(out))            # well-formed
    (T1 / "apply-log.txt").write_text("\n".join(log) + "\n")
    print("wrote", out, "; log lines", len(log))


TAG = re.compile(r"<(/?)([A-Za-z]+)([^>]*?)(/?)>|[]")


def splits(xml):
    """Paragraph breaks (\\ue000) and the third part's head (\\ue001 head \\ue002) in the serialized
    text: close the open inline elements and the paragraph, reopen them after."""
    out, stack, pos = [], [], 0
    part_open = False
    for m in TAG.finditer(xml):
        out.append(xml[pos:m.start()]); pos = m.end()
        tok = m.group(0)
        if tok in ("", ""):
            if "p" not in [s[0] for s in stack]:
                if tok == "":
                    out.append("<!--HEAD-->")
                continue
            i = max(k for k, s in enumerate(stack) if s[0] == "p")
            inner = stack[i + 1:]
            out.append("".join(f"</{s[0]}>" for s in reversed(inner)) + "</p>")
            if tok == "":
                out.append('\n<div type="part" n="3"><head>')
                part_open = True
                stack = stack[:i]
                hdr = True
                continue
            out.append("<p>" + "".join(f"<{s[0]}{s[1]}>" for s in inner))
            continue
        if tok == "":
            out.append("</head>\n<p>")
            stack.append(("p", ""))
            continue
        close, name, attrs, selfclose = m.groups()
        if selfclose:
            out.append(tok)
        elif close:
            if stack and stack[-1][0] == name:
                stack.pop()
            out.append(tok)
        else:
            stack.append((name, attrs))
            out.append(tok)
    out.append(xml[pos:])
    s = "".join(out)
    s = re.sub(r"<p>\s*</p>", "", s)
    if '<div type="part" n="3">' in s:
        i = s.index("</body>")
        j = s.rindex("</div>", 0, i)
        s = s[:j] + "</div>" + s[j:]
    return s


if __name__ == "__main__":
    main()
