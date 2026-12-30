"""Lightfoot's introductions stand in both editions, word for word: this copies them from chapters/typ
to chapters/modern, each under our title for the writing and his name. Run after a change to one:
python3 source/intros_to_modern.py"""
from pathlib import Path

B = Path(__file__).resolve().parent.parent
TITLES = {"clement-1": "the First Letter of Clement", "clement-2": "the Second Letter of Clement",
          "ignatius": "the Letters of Ignatius", "polycarp": "the Letter of Polycarp",
          "martyrdom": "the Martyrdom of Polycarp", "didache": "the Didache",
          "barnabas": "the Letter of Barnabas", "diognetus": "the Letter to Diognetus"}
for name, title in TITLES.items():
    head, body = (B / f"chapters/typ/intro-{name}.typ").read_text(encoding="utf-8").split("\n", 1)
    assert head.startswith("== Introduction to")
    (B / f"chapters/modern/intro-{name}.typ").write_text(
        f"== Introduction to {title}\n\n#align(center)[#emph[J. B. Lightfoot, 1891]]\n{body}", encoding="utf-8")
