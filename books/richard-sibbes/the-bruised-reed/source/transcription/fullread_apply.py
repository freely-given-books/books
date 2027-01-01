"""The full close read's findings (fullread/*.jsonl: our text against the 1635 page) applied to the
transcription's XML string: each finding's "ours" span is found in the XML (tags and white space
allowed between its tokens, the 1635 page frame's text only), and its tokens changed to the
"print" span's. Italics: a word the reader marks italic (or not) gets (or loses) its <hi>.
Used by finalize.py; findings it cannot place are listed in t1635/fullread-unplaced.txt."""
import difflib, json, re
from pathlib import Path

W = Path.home() / "Projects/fgbooks/work/the-bruised-reed"
TOK = re.compile(r"[\w̄'’^&;]+|[^\w\s]")
GAP = r"(?:\s|<note\b[^>]*>.*?</note>|<(?!/?p\b|/?head\b|/?note\b)[^>]+>)*"


def toks(s):
    """(token, italic) pairs of a finding's span; _…_ marks italics, &amp; is &."""
    import unicodedata
    s = unicodedata.normalize("NFC", s.replace("&amp;", "&"))
    out, ital = [], False
    for m in re.finditer(r"_|\[note:|\]|(?:[^\W_]|[\u0304'’^&])+|[^\w\s]", s):
        t = m.group(0)
        if t == "_":
            ital = not ital
            continue
        out.append((t, ital))
    return out


def esc(t):
    return t.replace("&", "&amp;")


def apply(xml, log):
    rejected = {l.strip() for l in (W / "fullread/rejected.txt").read_text().splitlines()
                if l.strip() and not l.startswith("#")} if (W / "fullread/rejected.txt").exists() else set()
    findings = []
    for f in sorted(W.glob("fullread/*.jsonl")):
        for line in f.read_text().splitlines():
            if line.strip():
                d = json.loads(line)
                if "ours" in d and d.get("sure", True) and d["ours"] != d["print"] and d["ours"].strip() not in rejected \
                        and not re.search(r"\([^)]*\b(italic|roman|capitals|continu\w*|only|next page|print)\b", d["print"]):
                    findings.append(d)
    # page spans: frame -> (start, end) in xml
    marks = [(m.start(), int(m.group(1))) for m in re.finditer(r'<pb [^>]*facs="f1635:(\d+)"', xml)]
    seen = set()
    for d in findings:
        key = (d["frame"], d["ours"], d["print"])
        if key in seen:
            continue
        seen.add(key)
        na = re.findall(r"\[note:[^\]]*\]", d["ours"]); nb = re.findall(r"\[note:[^\]]*\]", d["print"])
        if na and [re.sub(r"[\s_]", "", n) for n in na] == [re.sub(r"[\s_]", "", n) for n in nb] and d.get("kind") != "note":
            d = dict(d, ours=re.sub(r"\s*\[note:[^\]]*\]\s*", " ", d["ours"]), print=re.sub(r"\s*\[note:[^\]]*\]\s*", " ", d["print"]))
        a, b = toks(d["ours"]), toks(d["print"])
        if any(t in ("[note:", "]") for t, _ in a + b) or d.get("kind") == "note":
            log.append(f"f{d['frame']} note, by hand: {d['ours']!r} -> {d['print']!r}")
            continue
        pat = GAP.join(
            (r"(?:<hi>)?" if False else "") + re.escape(esc(t)).replace(r"\^", r"(?:\^|<hi rend=\"sup\">)")
            for t, _ in a)
        marks = [(m.start(), int(m.group(1))) for m in re.finditer(r'<pb [^>]*facs="f1635:(\d+)"', xml)]
        # restrict to the frame (and its neighbours: the page break may fall a word away)
        lo = next((p for p, fr in marks if fr == d["frame"]), None)
        hi = next((p for p, fr in marks if fr > d["frame"] + 1), len(xml))
        if lo is None:
            log.append(f"f{d['frame']} unplaced (no frame): {d['ours']!r}")
            continue
        lo = max(0, next((p for p, fr in reversed(marks) if fr < d["frame"]), lo))
        hits = list(re.finditer(pat, xml[lo:hi]))
        if len(hits) != 1:
            log.append(f"f{d['frame']} unplaced ({len(hits)} matches): {d['ours']!r} -> {d['print']!r}")
            continue
        m = hits[0]
        s, e = lo + m.start(), lo + m.end()
        # a word the page break carried: the inserted first word is already just before the span
        before = re.sub(r"<[^>]+>", " ", xml[max(0, s - 80):s]).split()
        if len(b) > len(a) and before and [t for t, _ in b[:len(b) - len(a)]] == before[-(len(b) - len(a)):]:
            log.append(f"f{d['frame']} skipped (page break): {d['ours']!r}")
            continue
        span = xml[s:e]
        # pieces of the span: tokens with their offsets
        masked = re.sub(r"<note\b[^>]*>.*?</note>", lambda q: "<" + "x" * (len(q.group(0)) - 2) + ">", span, flags=re.S)
        pieces = [(x.start(), x.end(), x.group(0)) for x in re.finditer(r"<[^>]+>|&amp;[\w]*|[\w̄'’]+|[^\w\s<]", masked)
                  if not x.group(0).startswith("<")]
        if len(pieces) != len(a):
            log.append(f"f{d['frame']} unplaced (token count): {d['ours']!r}")
            continue
        new = span
        ops = difflib.SequenceMatcher(None, [t for t, _ in a], [t for t, _ in b], autojunk=False).get_opcodes()
        edits = []
        for op, i1, i2, j1, j2 in ops:
            if op == "equal":
                for k in range(i2 - i1):
                    if a[i1 + k][1] != b[j1 + k][1] and re.match(r"\w", a[i1 + k][0]):
                        ps, pe, pt = pieces[i1 + k]
                        if b[j1 + k][1]:
                            pre = xml[:s + ps]
                            if len(re.findall(r"<hi[ >]", pre)) - len(re.findall(r"</hi>", pre)) <= 0:
                                edits.append((ps, pe, f"<hi>{pt}</hi>"))
                        else:
                            pre = xml[:s + ps]
                            depth = len(re.findall(r"<hi[ >]", pre)) - len(re.findall(r"</hi>", pre))
                            if depth > 0:
                                edits.append((ps, pe, f"</hi>{pt}<hi>"))
                            else:
                                log.append(f"f{d['frame']} italic removal, not inside <hi>: {pt!r}")
                continue
            rep = ""
            _pos = pieces[i1][0] if i1 < len(pieces) else pieces[-1][1]
            _pre = xml[:s + _pos]
            _inside = len(re.findall(r"<hi[ >]", _pre)) - len(re.findall(r"</hi>", _pre)) > 0
            for t, it in b[j1:j2]:
                it = it and not _inside
                rep += (" " if re.match(r"[\w&(]", t) and rep else "") + (f"<hi>{esc(t)}</hi>" if it and re.match(r"\w", t) else esc(t))
            if i1 < i2:
                ps, pe = pieces[i1][0], pieces[i2 - 1][1]
                if rep and re.match(r"\w", rep) and ps > 0 and not span[ps - 1].isspace() and re.match(r"\W", pieces[i1][2]):
                    rep = " " + rep
                edits.append((ps, pe, rep))
            else:          # insertion before token i1 (or at the end)
                if i1 < len(pieces):
                    ps = pieces[i1][0]
                    sep = "" if re.match(r"\W", rep) else " "
                    if re.match(r"\W", rep):        # a stop: after the previous token
                        pe_prev = pieces[i1 - 1][1] if i1 > 0 else ps
                        edits.append((pe_prev, pe_prev, rep))
                    else:
                        edits.append((ps, ps, rep + " "))
                else:
                    pe_prev = pieces[-1][1]
                    edits.append((pe_prev, pe_prev, ("" if re.match(r"\W", rep) else " ") + rep))
        for ps, pe, rep in sorted(edits, reverse=True):
            new = new[:ps] + rep + new[pe:]
        new = re.sub(r" {2,}", " ", new)
        cand = xml[:s] + new + xml[e:]
        cand = re.sub(r"<hi>(\s*)</hi>", r"\1", cand)
        try:
            from lxml import etree
            etree.fromstring(cand.encode())
        except Exception as ex:
            log.append(f"f{d['frame']} not applied (breaks the XML): {d['ours']!r}")
            continue
        xml = cand
        log.append(f"f{d['frame']} applied: {d['ours']!r} -> {d['print']!r}")
    return xml
