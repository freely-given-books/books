"""The reading edition's hand edits to chapters/typ (each an #editor decision once synced), kept
here so they can be applied again after a fresh machine pass (scripts/remachine.sh). The edits
live in review/edits_*.py (EDITS = [(old, new), ...]); each old must occur exactly once in the
book's chapters (or be applied already)."""
import runpy, sys
from pathlib import Path
B = Path("/home/courtney/Projects/fgbooks/wt-bruised-reed/books/richard-sibbes/the-bruised-reed/chapters/typ")
HERE = Path(__file__).parent
EDITS = []
for extra in sorted(HERE.glob("edits_*.py")):
    EDITS += runpy.run_path(str(extra))["EDITS"]


def main():
    files = {f: f.read_text() for f in sorted(B.glob("*.typ"))}
    bad = 0
    for old, new in EDITS:
        hits = [f for f, t in files.items() if old in t]
        n = sum(files[f].count(old) for f in hits)
        if n == 1:
            files[hits[0]] = files[hits[0]].replace(old, new)
        elif n == 0 and any(new in t for t in files.values()):
            pass
        else:
            bad += 1
            print(f"{n} matches: {old!r}", file=sys.stderr)
    for f, t in files.items():
        if f.read_text() != t:
            f.write_text(t)
    print(f"{len(EDITS)} edits, {bad} not applied")


if __name__ == "__main__":
    main()
