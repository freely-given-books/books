"""Meaning check on the local GPU (Ollama, qwen3.8:27b): each Classic paragraph against its Modern
English rendering. It only flags; a stronger reader (Codex or Claude) settles each flag.

  meaning_pairs.py CLASSIC_DIR MODERN_DIR OUT.jsonl [--files a.typ,b.typ] [--limit N]

Paragraphs are the blank-line blocks of chapters/typ and chapters/modern (same count per file).
A paragraph longer than ~350 Classic words is cut into sentence windows, with the Modern cut in
the same proportion plus one overlapping sentence each side. Resumable: chunks already in OUT
are skipped. Written 2026-12-02 for The Bruised Reed Modern (the editor: "Anything you can send
off to my GPU?").
"""
import json, re, sys, time, urllib.request
from pathlib import Path

MODEL = "qwen3.8:27b"
PROMPT = """You are checking a Modern English rendering of an early English Christian book against the original. The Modern English is MEANT to change wording, spelling, word order, sentence breaks and old words (hath -> has, thou -> you, "you⁺" marks a plural you; Scripture is quoted from a modern Bible). Never flag those.

Flag only where the Modern says something DIFFERENT from the Classic in meaning:
- omission: a clause, example, reason, qualification or Scripture reference in the Classic is missing from the Modern
- addition: the Modern adds a claim, example or idea that is not in the Classic
- reversal: a negation lost or added, a comparison reversed, "may" become "must", a condition become a statement
- wrong person: who does what to whom changed (God/Christ/Satan/the believer; he/they; singular/plural)
- distortion: a word rendered with a different meaning (a false friend), or the force clearly weakened or strengthened
{edge}
CLASSIC:
<<<
{classic}
>>>

MODERN:
<<<
{modern}
>>>

Answer with JSON only: {{"flags": [{{"kind": "omission|addition|reversal|wrong person|distortion", "classic": "exact words from CLASSIC, at most 20", "modern": "exact words from MODERN, at most 20, or empty", "issue": "what changed, briefly", "confidence": "high|medium|low"}}]}}. Most passages are faithful: then answer {{"flags": []}}."""
EDGE = "\nThese are windows cut from a long paragraph, so the first and last sentence of each side may belong to the neighbouring window: never flag something as omitted or added if it sits in the first or last sentence.\n"


def ask(classic, modern, edge):
    body = json.dumps({"model": MODEL, "prompt": PROMPT.format(classic=classic, modern=modern, edge=EDGE if edge else ""),
                       "stream": False, "format": "json", "think": True,
                       "options": {"temperature": 0, "num_ctx": 16384, "num_predict": 6144}}).encode()
    r = json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/generate", body,
                                                                {"Content-Type": "application/json"}), timeout=1800))
    return r["response"], r.get("total_duration", 0) / 1e9


def sentences(t):
    return [s for s in re.split(r"(?<=[.?!:;])\s+(?=[A-Z_#(\"“‘])", t.strip()) if s]


def windows(c, m, size=350):
    cw = len(c.split())
    if cw <= size:
        return [(c, m, False)]
    cs, ms = sentences(c), sentences(m)
    k = max(2, round(cw / size))
    out = []
    for i in range(k):
        a, b = round(i * len(cs) / k), round((i + 1) * len(cs) / k)
        x, y = round(i * len(ms) / k), round((i + 1) * len(ms) / k)
        out.append((" ".join(cs[a:b]), " ".join(ms[max(0, x - 1):min(len(ms), y + 1)]), True))
    return out


def main():
    a = sys.argv[1:]
    files = limit = None
    if "--files" in a:
        i = a.index("--files"); files = a[i + 1].split(","); del a[i:i + 2]
    if "--limit" in a:
        i = a.index("--limit"); limit = int(a[i + 1]); del a[i:i + 2]
    cdir, mdir, out = Path(a[0]), Path(a[1]), Path(a[2])
    done = set()
    if out.exists():
        for l in open(out):
            r = json.loads(l); done.add((r["file"], r["para"], r["win"]))
    n = 0
    for f in sorted(p.relative_to(mdir).as_posix() for p in mdir.rglob("*.typ")):
        if files and f not in files:
            continue
        cb = cdir.joinpath(f).read_text().strip().split("\n\n")
        mb = mdir.joinpath(f).read_text().strip().split("\n\n")
        if len(cb) != len(mb):
            print("block count differs, skipped:", f, len(cb), len(mb), flush=True); continue
        for p, (c, m) in enumerate(zip(cb, mb), 1):
            if len(c.split()) < 8 or c.lstrip().startswith("="):
                continue
            for w, (cc, mm, edge) in enumerate(windows(c, m), 1):
                if (f, p, w) in done:
                    continue
                if limit is not None and n >= limit:
                    return
                t = time.time()
                try:
                    resp, dur = ask(cc, mm, edge)
                    flags = json.loads(resp).get("flags", [])
                except Exception as e:
                    flags, dur = [{"kind": "error", "issue": str(e)[:200]}], time.time() - t
                for fl in flags:
                    fl["found_classic"] = bool(fl.get("classic")) and fl["classic"] in cc
                    fl["found_modern"] = bool(fl.get("modern")) and fl["modern"] in mm
                with open(out, "a") as o:
                    o.write(json.dumps({"file": f, "para": p, "win": w, "secs": round(dur), "flags": flags},
                                       ensure_ascii=False) + "\n")
                n += 1
                print(f"{f} ¶{p}.{w}: {len(flags)} flag(s), {dur:.0f}s", flush=True)


if __name__ == "__main__":
    main()
