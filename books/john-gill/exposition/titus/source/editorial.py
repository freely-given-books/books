# Editorial settings for Gill, Titus.
import layout
T = "{http://www.tei-c.org/ns/1.0}"
DROP_CAP_CASE = True
EXPAND_ETC = True         # "&c." -> "etc.", as on the rest of the shelf (editor 12-20)

def LAYOUT(root):
    divs = layout.top_divs(root)
    return [{"file": "titus.typ", "title": "Titus", "parts": layout.sections(d)} for d in divs[:1]] + \
           [{"file": f"titus-{k}.typ", "title": f"Titus {k}", "parts": layout.sections(d)} for k, d in enumerate(divs[1:], 1)]

EPUB = {"title": "Titus", "author": "John Gill", "file": "titus.epub"}
PRINT = ["titus.typ"]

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

# P4a (12-21): "the sleight of men" (Eph 4:14, KJV too) is not "slight".
# P4 (12-21): Latin "vates" is not "vats"; Gill's plural "unrighteousnesses" stays plural.
SPELLING = {"sleight": "sleight", "vates": "vates", "unrighteousnesses": "unrighteousnesses"}
KEEP_DOUBLED_ETH = True   # committeth, untie, Joses stay (colophon, 12-21); on for every new book

# the house style for Scripture references ("Rom. x. 16." -> "Rom 10:16"), put on as the last step of the build
REFSTYLE = {"chains": True, "here": "Titus"}
