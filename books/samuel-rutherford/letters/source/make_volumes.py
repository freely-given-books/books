"""Write the Letters' Typst book files from chapters/typ (D-127):

  letters.typ        the whole book, all 365 letters (the ebook and web edition's print file,
                     a working proof only: not built by ./fgb build, see editorial.py PRINT)
  letters-vol-1.typ  print Volume I: the preface, Ad Lectorem, Letters I-CLXXXIV
  letters-vol-2.typ  print Volume II: Letters CLXXXV-CCCLXV, with its own title page
  letters-vol-1-modern.typ, letters-vol-2-modern.typ
                     the Modern English edition's two volumes, the same split, from chapters/modern

Each chapter file's contents and running-head label is its own heading ("== Letters I–XV"), read
here, so the labels cannot fall out of step with the files (as they had, 2026-12-19).
Run: python3 -I source/make_volumes.py (from the book folder or anywhere)."""
import re
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent
TYP = BOOK / "chapters" / "typ"
MOD = BOOK / "chapters" / "modern"
VOL2_FIRST = "letters-12.typ"   # CLXXXV (editorial.py FILE_STARTS)

# Page fit (stage 4b, page-fit skill; the editor 12-12: loosen first, word spacing before tracking): per print
# volume, a chapter file's word spacing and letter spacing, set in a scope round its #include so a chapter
# that would end on a few lines alone, a letter heading stranded at a page's foot, or a footnote set apart
# falls well. Key (volume, modern): {"file.typ": (spacing, tracking)}. Found by
# work/rutherford-letters/pagefit/search.py.
# 12-19 (the editor: Modern II p. 324, a dateline alone at a page's top): no page may open with only a letter's
# closing, or 1-2 lines of its last paragraph and the closing (pagefit/audit.py). One spacing per file could not
# clear them, so a file may also set single letters: {"file": (..) or None, "letters": {"CCCLIII": (..)}} (see
# include()). Found by pagefit/letterfit.py (+ --pass2) and hill.py; loosening tried first, tightening only where
# no loosening cleared a fault (never past -0.015em tracking / 97% word spacing).
# 12-20 closer B (the editor: no such page at all): the last ones were set with, in order, line-breaking costs and
# par linebreaks (no spacing change), word spacing to 130% and tracking to +0.02em, and space round a head; a letter's
# value may carry those as a third item (fit_value()). Found by pagefit/closerB2.py (--sweep: page order, a fix may
# move a fault later in its file, which is then fixed in turn).
# 12-20 CCCXLIII title (the editor, card #66, option B): letters-23's title is set lower on its opening page (key
# "TITLE", "above": Classic 84pt, Modern 68pt) so that CCCXLIII's closing no longer opens the next page; the faults that
# moved further on were cleared with the levers above (pagefit/title23/sweep23.py).
PAGEFIT = {
    (1, False): {
        "letters-01.typ": {"file": None, "letters": {"IV": ("100%", "-0.005em"), "VII": ("100%", "0.01em")}},
        "letters-02.typ": {"file": ("105%", "0em"), "letters": {"XVII": ("100%", "-0.005em"), "XX": ("120%", "0.01em"), "XXVII": ("100%", "-0.01em")}},
        "letters-03.typ": {"file": None, "letters": {"XXIX": ("104%", "0em"), "XXXI": ("120%", "0.015em"), "XXXII": ("120%", "0.015em"), "XXXIII": ("120%", "0.015em"), "XXXIV": ("120%", "0.015em", {"linebreaks": "simple"}), "XLI": ("120%", "0.01em"), "XLII": ("120%", "0.01em"), "XXXV": ("100%", "0em", {"linebreaks": "simple"})}},
        "letters-04.typ": {"file": ("115%", "0.015em"), "letters": {"XLIX": ("120%", "0.015em"), "LIV": ("104%", "0em"), "LVI": ("104%", "0em"), "LIX": ("100%", "-0.005em"), "LXIII": ("97%", "-0.01em"), "LXIV": ("116%", "0.01em"), "LXV": ("116%", "0.01em", {"above": "2pt"})}},
        "letters-05.typ": {"file": ("105%", "0em"), "letters": {"LXXXII": ("110%", "0.005em")}},
        "letters-06.typ": {"file": ("105%", "0.005em"), "letters": {"LXXXVIII": ("120%", "0.01em"), "LXXXIX": ("120%", "0.015em")}},
        "letters-07.typ": {"file": ("105%", "0em"), "letters": {"CVIII": ("120%", "0.005em")}},
        "letters-08.typ": {"file": ("115%", "0em"), "letters": {"CXXXI": ("104%", "0em"), "CXXXVIII": ("115%", "0.015em"), "CXXXIX": ("115%", "0.015em"), "CXL": ("115%", "0.015em"), "CXLI": ("115%", "0.015em"), "CXLII": ("115%", "0.015em"), "CXLIII": ("120%", "0.01em")}},
        "letters-09.typ": {"file": ("110%", "0.005em"), "letters": {"CLV": ("104%", "0em"), "CLXIII": ("120%", "0.01em")}},
        "letters-10.typ": {"file": ("105%", "0em"), "letters": {"CLXVII": ("120%", "0.005em"), "CLXXII": ("116%", "0em")}},
        "letters-11.typ": ("110%", "0.005em"),
        "preface.typ": ("106%", "0em"),
    },
    (2, False): {
        "letters-12.typ": {"file": ("115%", "0em"), "letters": {"CLXXXV": ("100%", "-0.005em"), "CLXXXVI": ("104%", "0em"), "CLXXXIX": ("120%", "0.015em"), "CXCIV": ("120%", "0.01em"), "CXCVII": ("120%", "0.01em")}},
        "letters-13.typ": {"file": ("110%", "0.01em"), "letters": {"CXCIX": ("104%", "0em"), "CCII": ("120%", "0.005em")}},
        "letters-14.typ": {"file": None, "letters": {"CCXIV": ("120%", "0em"), "CCXVIII": ("110%", "0.01em"), "CCXIX": ("110%", "0.01em"), "CCXX": ("110%", "0.01em"), "CCXXI": ("110%", "0.01em"), "CCXXV": ("120%", "0em")}},
        "letters-15.typ": {"file": ("110%", "0em"), "letters": {"CCXXXI": ("120%", "0.01em"), "CCXXXVI": ("120%", "0.015em")}},
        "letters-16.typ": {"file": None, "letters": {"CCXLII": ("104%", "0em"), "CCXLV": ("120%", "0.01em"), "CCXLVI": ("100%", "-0.015em"), "CCXLIX": ("112%", "0em"), "CCL": ("110%", "0.01em")}},
        "letters-17.typ": {"file": ("115%", "0em"), "letters": {"CCLIX": ("104%", "0em"), "CCLX": ("120%", "0.015em"), "CCLXV": ("100%", "-0.01em"), "CCLXVII": ("120%", "0.015em")}},
        "letters-18.typ": {"file": ("110%", "0.005em"), "letters": {"CCLXXVIII": ("100%", "-0.005em"), "CCLXXXI": ("120%", "0.005em")}},
        "letters-19.typ": ("105%", "0em"),
        "letters-20.typ": {"file": None, "letters": {"CCXCV": ("108%", "0em"), "CCXCIII": ("100%", "0em", {"linebreaks": "simple"})}},
        "letters-21.typ": {"file": None, "letters": {"CCCX": ("124%", "0em"), "CCCXXI": ("110%", "0em"), "CCCXXII": ("120%", "0.01em"), "CCCVIII": ("120%", "0.02em", {"linebreaks": "simple"})}},
        "letters-22.typ": {"file": ("105%", "0.005em"), "letters": {"CCCXXXVII": ("115%", "0.015em"), "CCCXXXV": ("115%", "0.015em"), "CCCXXXVI": ("115%", "0.015em"), "CCCXXXVIII": ("124%", "0em"), "CCCXXIX": ("120%", "0.02em", {"linebreaks": "simple"})}},
        "letters-23.typ": {"file": ("102%", "0em"), "letters": {"CCCXLV": ("115%", "0.015em"), "CCCXLVI": ("115%", "0.015em"), "CCCXLVII": ("115%", "0.015em"), "CCCXLIX": ("110%", "0.01em"), "CCCL": ("110%", "0.01em"), "CCCLI": ("110%", "0.01em"), "CCCLIII": ("120%", "0.02em", {"linebreaks": "simple"}), "CCCLIX": ("120%", "0.01em"), "TITLE": ("102%", "0em", {"above": "84pt"}), "CCCXLIII": ("120%", "0.02em"), "CCCXLVIII": ("102%", "0em", {"linebreaks": "simple"}), "CCCLIV": ("102%", "0em", {"hyphenation": "0%"}), "CCCLXIII": ("130%", "0.02em")}},
    },
    (1, True): {
        "letters-01.typ": {"file": None, "letters": {"4": ("100%", "-0.01em"), "7": ("116%", "0em"), "14": ("100%", "-0.015em")}},
        "letters-02.typ": {"file": None, "letters": {"16": ("120%", "0.01em")}},
        "letters-03.typ": {"file": None, "letters": {"32": ("120%", "0.01em"), "39": ("120%", "0em")}},
        "letters-04.typ": {"file": ("105%", "0em"), "letters": {"52": ("120%", "0.015em"), "59": ("120%", "0.02em"), "63": ("124%", "0em", {"linebreaks": "simple"}), "66": ("120%", "0.02em"), "62": ("120%", "0.02em"), "65": ("120%", "0.02em"), "67": ("120%", "0.02em")}},
        "letters-06.typ": {"file": ("115%", "0em"), "letters": {"86": ("100%", "-0.005em"), "92": ("120%", "0.005em"), "94": ("120%", "0.015em", {"linebreaks": "simple"})}},
        "letters-07.typ": {"file": ("110%", "0.005em"), "letters": {"106": ("100%", "-0.01em"), "115": ("120%", "0.01em"), "118": ("100%", "-0.015em"), "119": ("100%", "-0.015em"), "120": ("100%", "-0.015em")}},
        "letters-08.typ": {"file": ("110%", "0em"), "letters": {"126": ("100%", "-0.005em"), "131": ("100%", "-0.01em"), "141": ("110%", "0em", {"linebreaks": "simple"})}},
        "letters-09.typ": {"file": None, "letters": {"154": ("110%", "0.005em"), "162": ("120%", "0.015em", {"linebreaks": "simple"}), "163": ("120%", "0.005em")}},
        "letters-10.typ": {"file": ("100%", "-0.005em"), "letters": {"167": ("120%", "0.005em"), "174": ("120%", "0.01em"), "176": ("104%", "0em")}},
    },
    (2, True): {
        "letters-12.typ": {"file": None, "letters": {"185": ("100%", "-0.01em"), "186": ("120%", "0.015em"), "188": ("120%", "0em"), "190": ("100%", "-0.005em"), "196": ("104%", "0em")}},
        "letters-13.typ": {"file": ("105%", "0em"), "letters": {"201": ("100%", "-0.005em")}},
        "letters-14.typ": {"file": None, "letters": {"214": ("112%", "0em"), "224": ("100%", "-0.005em")}},
        "letters-15.typ": {"file": None, "letters": {"231": ("124%", "0em", {"linebreaks": "simple"}), "235": ("120%", "0.005em"), "238": ("120%", "0.005em")}},
        "letters-16.typ": {"file": None, "letters": {"240": ("100%", "-0.01em"), "245": ("130%", "0.02em"), "249": ("110%", "0.01em"), "253": ("115%", "0.015em"), "254": ("124%", "0em"), "255": ("124%", "0em"), "256": ("120%", "0.01em"), "257": ("120%", "0.01em"), "246": ("130%", "0.02em"), "251": ("120%", "0.02em")}},
        "letters-17.typ": {"file": None, "letters": {"265": ("120%", "0.02em"), "267": ("120%", "0em", {"linebreaks": "simple"}), "270": ("110%", "0.01em"), "258": ("120%", "0.02em", {"linebreaks": "simple"}), "259": ("124%", "0em"), "266": ("120%", "0.02em", {"linebreaks": "simple"}), "268": ("120%", "0.02em", {"linebreaks": "simple"}), "269": ("120%", "0.02em", {"linebreaks": "simple"}), "260": ("100%", "0em", {"linebreaks": "simple"})}},
        "letters-18.typ": {"file": ("115%", "0em"), "letters": {"278": ("120%", "0.01em")}},
        "letters-19.typ": {"file": None, "letters": {"288": ("120%", "0.015em"), "289": ("116%", "0em", {"linebreaks": "simple"}), "291": ("120%", "0em"), "292": ("108%", "0em")}},
        "letters-20.typ": {"file": ("110%", "0.005em"), "letters": {"298": ("120%", "0.015em"), "300": ("104%", "0em"), "299": ("100%", "-0.015em"), "307": ("120%", "0.01em"), "305": ("110%", "0.005em", {"linebreaks": "simple"})}},
        "letters-21.typ": {"file": ("115%", "0em"), "letters": {"311": ("130%", "0.02em"), "312": ("115%", "0.015em"), "313": ("124%", "0em"), "314": ("115%", "0.015em"), "315": ("120%", "0.02em", {"runt": "0%"}), "316": ("105%", "0em"), "317": ("115%", "0.015em"), "319": ("100%", "-0.01em"), "324": ("110%", "0.01em"), "308": ("130%", "0.02em", {"linebreaks": "simple"}), "310": ("130%", "0.02em")}},
        "letters-22.typ": {"file": ("105%", "0em"), "letters": {"329": ("120%", "0.015em"), "337": ("110%", "0.01em", {"linebreaks": "simple"}), "336": ("120%", "0.015em"), "339": ("110%", "0.005em", {"linebreaks": "simple"}), "338": ("105%", "0em", {"linebreaks": "simple"})}},
        "letters-23.typ": {"file": ("112%", "0.015em"), "letters": {"346": ("105%", "0em"), "347": ("105%", "0em"), "348": ("120%", "0.02em"), "350": ("112%", "0.015em", {"linebreaks": "simple"}), "354": ("112%", "0.015em", {"linebreaks": "simple"}), "361": ("124%", "0em"), "362": ("124%", "0em"), "364": ("130%", "0.02em"), "TITLE": ("112%", "0.015em", {"above": "68pt"}), "353": ("120%", "0.02em", {"above": "-2pt"}), "352": ("120%", "0.02em"), "356": ("124%", "0em")}},
    },
}

FRONT = [("preface.typ", "To the Christian Reader"), ("ad-lectorem.typ", "Ad Lectorem in Epistolas")]

MODERN_NOTE = ("Set from the 1664 printing of Joshua Redivivus (EEBO-TCP A57970), the Third Part of the 1675\n"
    "    edition (our own transcription), and Andrew A. Bonar's Edinburgh edition of 1863, in modern English.\n\n"
    "    Scripture is quoted from the Berean Standard Bible, kept closer to the author's own Bible where his\n"
    "    argument rests on its wording; capitals for God in quotations (He, His) follow the BSB.\n"
    "    \u201cYou#super[+]\u201d marks every plural \u201cyou\u201d (the older \u201cye\u201d); a plain \u201cyou\u201d is singular or general.")
LABEL = " \\ #v(0.4em) #text(size: 0.85em, tracking: 0.12em)[MODERN ENGLISH]"

NOTE = ("Set from the 1664 printing of Joshua Redivivus (EEBO-TCP A57970), the Third Part of the 1675\n"
        "    edition (our own transcription), and Andrew A. Bonar's Edinburgh edition of 1863, with the\n"
        "    spelling modernized.")


def arabic(r):
    """CXXXIV -> 134: the Modern English edition numbers the letters in plain figures (D-130)."""
    v = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
    return str(sum(-v[c] if i + 1 < len(r) and v[r[i + 1]] > v[c] else v[c] for i, c in enumerate(r)))


def label(f, d=TYP):
    first = (d / f).read_text(encoding="utf-8").split("\n", 1)[0]
    m = re.match(r"==\s+(.+)$", first)
    assert m, f"{f}: no file heading"
    return m.group(1).strip()


def header(subtitle, margin, note_extra, comment, note=NOTE):
    sub = f"\n  subtitle: [{subtitle}]," if subtitle else ""
    extra = f"\n\n    {note_extra}" if note_extra else ""
    return f"""#import "@local/fgbooks:0.15.0": *

// GENERATED BY source/make_volumes.py -- edit that, not this file.
// {comment}
#show: book.with(
  title: [Letters],{sub}
  author: "Samuel Rutherford",
  // the Common Weal Press publisher's page, from the template (EDITION-RULES 6: the printing,
  // the transcription, the spelling modernized; nothing more)
  publishing-info: publisher-page(note: [
    {note}{extra}
  ]),
  page-width: 6in,
  page-height: 9in,
  font-size: 10.5pt,
  page-margin: {margin[0]},{margin[1]}
)

// a note kept whole on its page (as Lex, Rex)
#show footnote.entry: it => block(breakable: false, it)

// contents and running-head labels, one per chapter file in order (the template pairs them with
// the chapters by index)
"""


def include(f, d, fit):
    """A chapter file, as is or in its page-fit spacing: fit[f] is (word spacing, tracking) for the whole file, or
    {"file": (..) or None, "letters": {"CCCLIII": (..), ...}} to set single letters as well (12-19, a letter's
    closing alone at a page's top: one file's 20-odd letters are too many for one spacing). Per letter, the file
    is read and set letter by letter (split at its "=== " letter heads, each part evaluated as markup: the same
    text and the same page flow as the #include; chapters/typ untouched)."""
    path = f"chapters/{d}/{f}"
    inc = f"#include \"{path}\"\n"
    spec = fit.get(f)
    if spec is None:
        return inc
    if isinstance(spec, tuple):
        spec = {"file": spec}
    head = ("// page fit: a letter heading at a page's foot, a short chapter end, a note apart or a letter's closing\n"
            "// alone at a page's top; spacing set so it falls well (page-fit skill)\n")
    letters = spec.get("letters") or {}
    if not letters:
        sp, tr = spec["file"][:2]
        return head + f"#[\n  #set text(spacing: {sp}, tracking: {tr})\n  {inc.strip()}\n]\n"
    parts = (TYP.parent / d / f).read_text(encoding="utf-8").split("\n=== ")
    at = {}
    for num, val in letters.items():
        i = 0 if num == "TITLE" else next(i for i, x in enumerate(parts) if i and x.startswith(num + "."))
        at[str(i)] = fit_value(*val, title=(num == "TITLE"))
    whole = f"\n  set text(spacing: {spec['file'][0]}, tracking: {spec['file'][1]})" if spec.get("file") else ""
    table = "(" + ", ".join(f'"{i}": {v}' for i, v in sorted(at.items(), key=lambda z: int(z[0]))) + ",)"
    names = ", ".join(letters)
    return (head + f"// by letter: {names}\n#{{{whole}\n  let fit = {table}\n"
            f"  for (i, s) in read(\"{path}\").split(\"\\n=== \").enumerate() {{\n"
            f"    let src = if i == 0 {{ s }} else {{ \"=== \" + s }}\n"
            f"    let f = fit.at(str(i), default: none)\n"
            f"    if f == none {{ eval(src, mode: \"markup\") }} else if type(f) == function {{\n"
            f"      f(eval(src, mode: \"markup\"))\n    }} else {{\n"
            f"      set text(spacing: f.at(0), tracking: f.at(1))\n      eval(src, mode: \"markup\")\n    }}\n  }}\n}}\n")


COSTS = ("hyphenation", "runt", "widow", "orphan")


def fit_value(sp, tr, opts=None, title=False):
    """One letter's setting in include()'s table: (spacing, tracking), or with opts (12-20, closer B) a function
    that sets them and more round the letter: line-breaking costs {"hyphenation"|"runt"|"widow"|"orphan": "300%"}
    and "linebreaks": "simple" (how many lines a paragraph takes, no spacing change), and vertical space
    "above"/"below": "2pt" (or "-2pt") added round the letter's own head, or round the file's title (key "TITLE": "above"
    sinks the title lower on its page, "below" adds space under it)."""
    if not opts:
        return f"({sp}, {tr})"
    costs = ", ".join(f"{k}: {opts[k]}" for k in COSTS if k in opts)
    rules = [f"set text(spacing: {sp}, tracking: {tr}" + (f", costs: ({costs},)" if costs else "") + ")"]
    if "linebreaks" in opts:
        rules.append(f'set par(linebreaks: "{opts["linebreaks"]}")')
    if title and "above" in opts:
        # the file's title sunk lower on its opening page: v() before it would fall before the template's page
        # break, so its line is made taller above (top edge: the cap height, ~0.7em, and the space)
        rules.append(f"show heading.where(level: 2): h => {{ set text(top-edge: 0.7em + {opts['above']}); h }}")
        opts = {k: v for k, v in opts.items() if k != "above"}
    if "above" in opts or "below" in opts:
        a = f"v({opts['above']}); " if "above" in opts else ""
        b = f"; v({opts['below']})" if "below" in opts else ""
        rules.append(f"show heading.where(level: {2 if title else 3}): h => {{ {a}h{b} }}")
    return "it => { " + "; ".join(rules) + "; it }"


def body(files, d="typ", fit=None):
    fit = fit or {}
    return "".join(f"#metadata[{lab}] <short>\n" + include(f, d, fit) for f, lab in files)


def main():
    letters = sorted(p.name for p in TYP.glob("letters-*.typ"))
    cut = letters.index(VOL2_FIRST)
    v1 = FRONT + [(f, label(f)) for f in letters[:cut]]
    v2 = [(f, label(f)) for f in letters[cut:]]
    first, last = v1[2][1].split("–")[0].split()[-1], v1[-1][1].split("–")[-1]
    first2, last2 = v2[0][1].split("–")[0].split()[-1], v2[-1][1].split("–")[-1]
    # Lulu: 151-400 pages wants a wider gutter than the 0.75in outside; the one-volume proof
    # (~700 pp) keeps the wider one it had
    vol_margin = ("(bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1in)", "   // Lulu: 151-400 pages")
    one_margin = ("(bottom: 0.6in, top: 0.9in, outside: 0.75in, inside: 1.125in)", "")
    out = {
        "letters.typ": header(None, one_margin, None,
                              "All 365 letters in one book: the ebook and web edition's shape (the print is the two "
                              "volumes, letters-vol-1.typ and letters-vol-2.typ; D-127).") + body(v1 + v2),
        "letters-vol-1.typ": header(f"Volume I: Letters {first}–{last}", vol_margin,
                                    "Volume 1 of two.",
                                    f"Print Volume I (D-127): the preface, Ad Lectorem, Letters {first}–{last}.")
        + body(v1, fit=PAGEFIT.get((1, False))),
        "letters-vol-2.typ": header(f"Volume II: Letters {first2}–{last2}", vol_margin,
                                    "Volume 2 of two.",
                                    f"Print Volume II (D-127): Letters {first2}–{last2}, with its own title page.")
        + body(v2, fit=PAGEFIT.get((2, False))),
    }
    # the Modern English volumes: the same split, text and labels from chapters/modern (paragraph for
    # paragraph with chapters/typ), the MODERN ENGLISH label under the subtitle, the Modern's note
    m1 = [(f, label(f, MOD)) for f, _ in v1]
    m2 = [(f, label(f, MOD)) for f, _ in v2]
    first, last, first2, last2 = map(arabic, (first, last, first2, last2))
    out["letters-vol-1-modern.typ"] = header(
        f"Volume I: Letters {first}–{last}{LABEL}", vol_margin, "Volume 1 of two.",
        f"The Modern English edition (MODERN-ENGLISH-RULES.md) of print Volume I: Letters {first}–{last}.",
        MODERN_NOTE) + body(m1, "modern", PAGEFIT.get((1, True)))
    out["letters-vol-2-modern.typ"] = header(
        f"Volume II: Letters {first2}–{last2}{LABEL}", vol_margin, "Volume 2 of two.",
        f"The Modern English edition (MODERN-ENGLISH-RULES.md) of print Volume II: Letters {first2}–{last2}.",
        MODERN_NOTE) + body(m2, "modern", PAGEFIT.get((2, True)))
    for name, text in out.items():
        (BOOK / name).write_text(text, encoding="utf-8")
        print(f"wrote {name}")


if __name__ == "__main__":
    main()
