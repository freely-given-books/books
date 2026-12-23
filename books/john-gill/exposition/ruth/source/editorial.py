# Editorial settings for Gill, Ruth (1765 print), the 1d-2 pilot build.
# Orig layer = the 1765 print as printed (long s kept, ꝟ. verse sign, italics as marked);
# reading layer = modern American spelling by the shared rules, long s -> s, print italics kept.
T = "{http://www.tei-c.org/ns/1.0}"
DROP_CAP_CASE = True      # "THIS book", "IN this chapter": set the word in ordinary case after the drop cap
EXPAND_ETC = True
LATIN_RUNS = False
SPELLING = {"jesse": "Jesse"}   # rule gap: the -sse -> -ss habit cuts the name (phase 2: names list)

# Stage 2f (12-20): Gill prints chapter numbers in lower-case Roman after a stop ("ch. iii. 13", "Is. xl. 2",
# "Matt. x. 2"); the machine pass took the stop for a sentence end and gave "Iii", "Xl", "X". Rule gap in colophon
# (teibuild/words.py keeps "ver."/"ch." lower case after a stop, REF_ABBREVS, but not the numeral after them):
# a lower-case Roman numeral (i..cccxc, the letters i v x l c, a valid numeral) is never a sentence start.
# Scoped to this scratch build; phase 2: put the rule in colophon (setting or general) and drop this.
import re as _re
import teibuild.machine as _m
if not getattr(_m.auto_reg, "_gill_roman", False):
    _orig_auto_reg = _m.auto_reg
    _ROMAN_LC = _re.compile(r"(?=[ivxlc]+$)c{0,3}(xc|xl|l?x{0,3})(ix|iv|v?i{0,3})")
    def _auto_reg(tok, sentence_start, heading=False, quote_start=False):
        w = (tok.expanded or "").replace("ſ", "s")
        if sentence_start and w.lstrip("'’")[:1].islower():
            sentence_start = False       # 12-22 (editor): a small letter in the print stays small ("ver. 4. in the Apostle")
        if sentence_start and w and _ROMAN_LC.fullmatch(w):
            sentence_start = False
        return _orig_auto_reg(tok, sentence_start, heading, quote_start)
    _auto_reg._gill_roman = True
    _m.auto_reg = _auto_reg

# Stage 2g (12-20): a LAYOUT so the review build (build_tei.py --review, the press's way of putting the Classic's
# editor corrections into the TEI) runs on Ruth as on Jude: the introduction, then one file per chapter.
import layout
def LAYOUT(root):
    divs = layout.top_divs(root)
    return [{"file": "ruth.typ", "title": "Ruth", "parts": layout.sections(divs[0])}] + \
           [{"file": f"ruth-{k}.typ", "title": f"Ruth {k}", "parts": layout.sections(d)}
            for k, d in enumerate(divs[1:], 1)]

# P4a (12-21): "the sleight of men" (Eph 4:14, KJV too) is not "slight".
SPELLING = {"jesse": "Jesse", "sleight": "sleight"}
KEEP_DOUBLED_ETH = True   # committeth, untie, Joses stay (colophon, 12-21); on for every new book

# the house style for Scripture references ("Rom. x. 16." -> "Rom 10:16"), put on as the last step of the build
REFSTYLE = {"chains": True, "here": "Ruth"}
