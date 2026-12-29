"""Risk-ranked sample for a Modern English read (editor 12-02: instead of a full read).
Score each Classic/Modern paragraph pair; take the top 15% of words by score, plus a random 5% of
the rest (seed printed). Writes sample.md (pairs to read) and ranking.tsv.
  rank.py CLASSIC_DIR MODERN_DIR MEANING.jsonl SPLITS.tsv OUT_DIR [seed]"""
import csv, json, random, re, sys
from pathlib import Path
cdir, mdir, mj, sp, out = map(Path, sys.argv[1:6]); seed = int(sys.argv[6]) if len(sys.argv) > 6 else random.randrange(10**6)
qflags = {}
for l in open(mj):
    r = json.loads(l); k = (r["file"][:-4].replace("/", "_"), r["para"]); qflags[k] = qflags.get(k, 0) + len(r["flags"])
splits = {(r["file"], int(r["n"])): r for r in csv.DictReader(open(sp), delimiter="\t")}
rows = []
for f in sorted(mdir.rglob("*.typ")):
    cb, mb = (d.joinpath(f.relative_to(mdir)).read_text().strip().split("\n\n") for d in (cdir, mdir))
    stem = f.relative_to(mdir).as_posix()[:-4].replace("/", "_")   # as audit-pairs.py names it
    for i, (c, m) in enumerate(zip(cb, mb), 1):
        cw, mw = len(c.split()), len(m.split())
        if cw < 8 or c.lstrip().startswith("="): continue
        ratio = abs(mw / cw - 1.0)
        refs = len(re.findall(r"\b\d+:\d+", m))
        s = splits.get((stem, i), {})
        sdiff = abs(int(s.get("modern_sentences") or 0) - int(s.get("classic_sentences") or 0))
        score = 3 * ratio + 0.4 * min(refs, 8) + 0.3 * min(sdiff, 10) + (1.5 if s.get("fragment_suspects") else 0) \
            + 0.5 * min(qflags.get((stem, i), 0), 4) + min(cw / 400, 2)
        rows.append(dict(file=stem, n=i, words=cw, score=round(score, 2), c=c, m=m))
total = sum(r["words"] for r in rows)
rows.sort(key=lambda r: -r["score"]); top, acc = [], 0
for r in rows:
    if acc >= 0.15 * total: break
    top.append(r); acc += r["words"]
rest = rows[len(top):]; rnd = random.Random(seed); rnd.shuffle(rest); ran, acc2 = [], 0
for r in rest:
    if acc2 >= 0.05 * (total - acc): break
    ran.append(r); acc2 += r["words"]
out.mkdir(exist_ok=True)
with open(out / "ranking.tsv", "w") as o:
    o.write("file\tn\twords\tscore\tpicked\n")
    for r in sorted(rows, key=lambda r: (r["file"], r["n"])):
        o.write(f'{r["file"]}\t{r["n"]}\t{r["words"]}\t{r["score"]}\t{"top" if r in top else "random" if r in ran else ""}\n')
with open(out / "sample.md", "w") as o:
    o.write(f"# Sample: top 15% by risk ({len(top)} pairs, {acc} words) + random 5% ({len(ran)} pairs, {acc2} words, seed {seed})\n\n")
    for kind, grp in (("top", top), ("random", ran)):
        for r in sorted(grp, key=lambda r: (r["file"], r["n"])):
            o.write(f'## {r["file"]} ¶{r["n"]} ({kind})\n\nCLASSIC:\n{r["c"]}\n\nMODERN:\n{r["m"]}\n\n')
print(f"{len(rows)} pairs, {total} words; top {len(top)} ({acc} w), random {len(ran)} ({acc2} w), seed {seed}")
