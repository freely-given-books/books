"""Morning and Evening: the reg layer's machine pass from scratch, in order.

    python3 -I machine_reg.py [--log-dir DIR]

1. combine.py and capruns.py (the ThML book, smallcaps.json)
2. build_tei.py without --review: the machine-only TEI
3. tei_extract.py: chapters/typ from it (reg layer)
4. modernize.py: American spelling, misprints, joined compounds, wrong verse numbers
5. colophon refstyle.py --write: references in the edition's style
5b. modernize.py --verse-refs: the verse line's book named in full (card 429, 2026-12-06)
6. make_volumes.py: the two print files
7. ./fgb sync: the TEI with every change recorded as a reg decision
Anything a reviewer changes in chapters/typ after this is lost by a rerun: run it only before
the review starts.
"""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[1]
REPO = BOOK.parents[2]
PY = REPO / "colophon/.venv/bin/python"
log_dir = Path(sys.argv[sys.argv.index("--log-dir") + 1]) if "--log-dir" in sys.argv else None


def run(*cmd, cwd=BOOK):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    subprocess.run([str(c) for c in cmd], cwd=cwd, check=True)


run(PY, "-I", HERE / "combine.py")
run(PY, "-I", HERE / "capruns.py")
run(PY, REPO / "colophon/build_tei.py", "source/morning-and-evening.thml.xml",
    "source/morning-and-evening.tei.xml")
shutil.rmtree(BOOK / "chapters/typ", ignore_errors=True)
run(PY, REPO / "colophon/tei_extract.py", "source/morning-and-evening.tei.xml", "chapters/typ",
    "--layer", "reg")
run(PY, "-I", HERE / "modernize.py", BOOK,
    *(["--log", log_dir / "modernize-log.txt"] if log_dir else []))
run(PY, REPO / "colophon/refstyle.py", BOOK.relative_to(REPO), "--write",
    *(["--report", log_dir / "refstyle-report.md"] if log_dir else []), cwd=REPO)
run(PY, "-I", HERE / "modernize.py", BOOK, "--verse-refs",
    *(["--log", log_dir / "verse-refs-log.txt"] if log_dir else []))
run(PY, "-I", BOOK / "source/make_volumes.py")
run(REPO / "fgb", "sync", BOOK.name, cwd=REPO)
