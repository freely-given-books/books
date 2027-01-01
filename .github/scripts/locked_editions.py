"""Warn when a pull request touches a locked edition (books/publishing.toml's
`locked`, set by ./fgb release lock; the editor, 2026-12-10). A locked edition
is printed and takes no edits until a reprint: a fix found meanwhile goes in
books/pending-edits/<author>--<book>.toml instead. It warns, it never fails.

  python .github/scripts/locked_editions.py BASE_REF

Run in colophon's environment (FGB_LIBRARY set) to split a book's files into
Classic and Modern with colophon's release.classifier; without it, any file
in the book's folder counts for every locked edition of the book.
"""

import subprocess
import sys
import tomllib
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CLASSIC, MODERN = "classic", "modern"


def changed(base):
    out = subprocess.run(["git", "-C", str(REPO), "diff", "--name-only", f"{base}...HEAD"],
                         check=True, capture_output=True, text=True).stdout
    return [f for f in out.splitlines() if f]


def colophon():
    try:
        sys.path.insert(0, str(REPO / "colophon"))
        import release
        return release
    except Exception as e:   # an older colophon, or none checked out
        print(f"(colophon not usable here, {e}: the book folder counts as a whole)")
        return None


def folders(rel, d):
    """The folders a unit covers: its own, and a one-book volume's books'."""
    try:
        return [d] + list(rel.whole_books(d))
    except Exception:
        return [d]


def touches(rel, d, edition, files):
    """The files of the PR that belong to this edition of the book at d."""
    hits = []
    for f_dir in folders(rel, d) if rel else [d]:
        prefix = str(f_dir.relative_to(REPO)) + "/"
        mine = [f for f in files if f.startswith(prefix)]
        if not mine:
            continue
        which = None
        if rel:
            try:
                if rel.editions(f_dir) != [CLASSIC]:
                    which = rel.classifier(f_dir)
            except Exception:
                which = None
        hits += [f for f in mine if which is None or which(f[len(prefix):]) in (edition, None)]
    return hits


def main(base):
    pub = tomllib.loads((REPO / "books" / "publishing.toml").read_text(encoding="utf-8"))
    locked = {u: t for u, t in pub.items() if isinstance(t, dict) and t.get("locked")}
    if not locked:
        print("no edition is locked")
        return 0
    files = changed(base)
    rel = colophon()
    for u, t in sorted(locked.items()):
        book, edition = (u[:-len("/modern")], MODERN) if u.endswith("/modern") else (u, CLASSIC)
        d = REPO / "books" / book
        hits = touches(rel, d, edition, files)
        name = book + (" (Modern)" if edition == MODERN else "")
        if not hits:
            print(f"{name}: locked since {t['locked']}, untouched")
            continue
        pending = f"books/pending-edits/{book.replace('/', '--')}.toml"
        print(f"::warning::{name} is locked since {t['locked']} "
              f"({t.get('locked_reason', '')}), and this PR changes {len(hits)} of its "
              f"file(s): a locked edition takes no edits until a reprint; put fixes in "
              f"{pending} (or unlock it: ./fgb release unlock {book}"
              f"{' --modern' if edition == MODERN else ''})")
        for f in hits[:8]:
            print(f"      {f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "origin/main"))
