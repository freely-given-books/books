# Morning and Evening: the reg layer's machine modernizations, applied to chapters/typ freshly
# extracted from the TEI (then ./fgb sync records each as a reg decision; the orig layer keeps the
# New York printings as printed). The pattern is All of Grace's source/transcription/modernize.py.
#   modernize.py BOOK_DIR [--log FILE]
# 1. American spelling (EDITION-RULES 3; the editor, 2026-11-08): the New York printings already
#    spell honor, labor, favor; what is left is Saviour, centre, defence, fulness, travelled,
#    plough, to-day ... and the old forms ingulfed, insnare, intrenched, hinderance, clew;
#    towards/afterwards/upwards/downwards as All of Grace has them.
# 2. elided -t forms (blest -> blessed, EDITION-RULES 3), outside the hymn verses, where the
#    rhyme and metre stand on them.
# 3. the printers' misprints, from the transcription reports (stage 1 REPORT.md item 10, stage 2
#    REPORT.md item 3) and the spelling survey (spellsurvey.py): each as printed in orig.
# 4. compounds the transcription joined at a line-end hyphen (bloodwashed beside blood-washed,
#    selfconceit beside self-conceit, fellowpilgrim, deathshade ...): hyphenated, as the print
#    sets the words where they fall within a line.
# 5. the scripture references whose verse number is not the verse quoted (checked against the
#    KJV verse; London's number agrees with the correction in each): Morning Jan 1, Aug 2,
#    Oct 27, Dec 12, May 26; and Sep 19's "v. i" read as v. 1.
# Divine pronouns stay as printed. Scripture references are restyled after this by colophon's
# refstyle.py; capital runs are small capitals from smallcaps.json (editorial.py).
import re
import sys
from collections import Counter
from pathlib import Path

# British or old -> American, whole words, any case (Saviour's follows)
SPELLING = {
    "saviour": "savior", "saviours": "saviors",
    "centre": "center", "centres": "centers", "centred": "centered",
    "defence": "defense", "defences": "defenses", "defenceless": "defenseless",
    "defencelessness": "defenselessness",
    "offence": "offense", "offences": "offenses",
    "lustre": "luster", "lustreless": "lusterless", "mitre": "miter", "sceptre": "scepter",
    "sceptres": "scepters", "theatre": "theater", "meagre": "meager", "sepulchre": "sepulcher",
    "sepulchres": "sepulchers",
    "axe": "ax", "draught": "draft", "draughts": "drafts",
    "fulness": "fullness", "dulness": "dullness",
    "fulfil": "fulfill", "fulfils": "fulfills", "fulfilment": "fulfillment",
    "skilful": "skillful", "skilfully": "skillfully", "unskilfully": "unskillfully",
    "wilful": "willful", "wilfulness": "willfulness",
    "plough": "plow", "ploughed": "plowed", "ploughings": "plowings", "ploughmen": "plowmen",
    "ploughshare": "plowshare", "ploughboy’s": "plowboy’s",
    "moulded": "molded", "practise": "practice", "despatched": "dispatched",
    "criticise": "criticize",
    "bejewelled": "bejeweled", "cavilling": "caviling", "equalled": "equaled",
    "grovelling": "groveling", "imperilled": "imperiled", "jeweller": "jeweler",
    "levelled": "leveled", "marvelled": "marveled", "marvelling": "marveling",
    "marvellous": "marvelous", "rivalled": "rivaled", "unrivalled": "unrivaled",
    "shrivelled": "shriveled", "travelled": "traveled", "traveller": "traveler",
    "travellers": "travelers", "excells": "excels",
    "ingulfed": "engulfed", "insnare": "ensnare", "insnaring": "ensnaring",
    "intrenched": "entrenched", "hinderance": "hindrance", "clew": "clue", "wooes": "woos",
    "enwrapt": "enwrapped",
    "towards": "toward", "afterwards": "afterward", "upwards": "upward", "downwards": "downward",
}
# hyphenated old forms (whole, any case)
HYPHENED = {"to-day": "today", "to-morrow": "tomorrow", "to-night": "tonight",
            "axe-head": "ax-head"}

# elided -t forms, outside the hymn verses
ELIDED = {"blest": "blessed", "unblest": "unblessed"}

# the printers' misprints (orig keeps them as printed)
MISPRINTS = {"confort": "comfort", "dauyhters": "daughters", "nnto": "unto", "atack": "attack",
             "righteousnesss": "righteousness", "Jesns": "Jesus"}
# misprints that split or join words, in their context
PHRASES = {"agains tthe Spirit": "against the Spirit", "touch ingthe ark": "touching the ark"}

# compounds joined at a line-end hyphen in the transcription
COMPOUNDS = {
    "allenduring": "all-enduring", "betterinstructed": "better-instructed",
    "bloodwashed": "blood-washed", "chimneysweep": "chimney-sweep", "deathshade": "death-shade",
    "everincreasing": "ever-increasing", "fellowpilgrim": "fellow-pilgrim",
    "goldbeater": "gold-beater", "graceprovidence": "grace-providence",
    "groundrent": "ground-rent", "harpstrings": "harp-strings",
    "lodginghouses": "lodging-houses", "marriagesupper": "marriage-supper",
    "selfconceit": "self-conceit", "selfindulgence": "self-indulgence",
    "soulenriching": "soul-enriching", "tendereyed": "tender-eyed", "whiterobed": "white-robed",
    "witnessbearers": "witness-bearers", "witnessbearing": "witness-bearing",
}

# references whose verse is not the one quoted: (file, printed, corrected)
REFERENCES = [
    # "They did eat of the fruit of the land of Canaan that year" is Joshua 5:12 (KJV)
    ("readings/0101-morning.typ", "[Joshua v. 11]", "[Joshua v. 12]"),
    # "who worketh all things after the counsel of his own will" is Ephesians 1:11
    ("readings/0802-morning.typ", "[Ephesians i. 12]", "[Ephesians i. 11]"),
    # "This is a faithful saying ... Christ Jesus came into the world to save sinners" is 1 Tim 1:15
    ("readings/1027-morning.typ", "1 Timothy i. 8", "1 Timothy i. 15"),
    # "His ways are everlasting" is Habakkuk 3:6
    ("readings/1212-morning.typ", "[Habakkuk iii. 5]", "[Habakkuk iii. 6]"),
    # "Cast thy burden upon the Lord" is Psalm 55:22 (lv.; London prints "lv. 22"); "iv. 22"
    # does not exist (Psalm 4 has 8 verses): an l read or printed as i
    ("readings/0526-morning.typ", "[Psalm iv. 22]", "[Psalm lv. 22]"),
    # "Gal. v. i": the verse in a lower-case roman numeral, 1 (London "1"), which refstyle
    # does not read as a verse number
    ("readings/0919-morning.typ", "[Gal. v. i]", "[Gal. v. 1]"),
]

LOG = Counter()


def case_like(w, new):
    if w.isupper() and len(w) > 1:
        return new.upper()
    if w[0].isupper():
        return new[0].upper() + new[1:]
    return new


def respell(text, verse):
    for a, b in PHRASES.items():
        if a in text:
            LOG[(a, b)] += text.count(a)
            text = text.replace(a, b)

    def hy(m):
        w = m.group(0)
        new = case_like(w, HYPHENED[w.lower()])
        LOG[(w, new)] += 1
        return new
    text = re.sub(r"(?<![\w#-])(" + "|".join(HYPHENED) + r")(?![\w-])", hy, text, flags=re.I)

    def one(m):
        w = m.group(0)
        if w in MISPRINTS:
            new = MISPRINTS[w]
        else:
            low = w.lower()
            new = SPELLING.get(low) or COMPOUNDS.get(low) or (None if verse else ELIDED.get(low))
            if new is None:
                return w
            new = case_like(w, new)
        LOG[(w, new)] += 1
        return new
    return re.sub(r"(?<![\w#’-])[A-Za-z][A-Za-z’]*(?![\w(\[-])", one, text)


def main(book, log=None):
    root = Path(book) / "chapters/typ"
    n = 0
    for f in sorted(root.rglob("*.typ")):
        text = f.read_text(encoding="utf-8")
        blocks = text.split("\n\n")
        out = []
        for b in blocks:
            if b.startswith(("#import", "#chapter[")):
                out.append(b)
            else:
                out.append(respell(b, verse=b.startswith("#quote[")))
        new = "\n\n".join(out)
        rel = f.relative_to(root).as_posix()
        for name, a, b in REFERENCES:
            if name == rel:
                if new.count(a) != 1:
                    sys.exit(f"{rel}: {a!r} found {new.count(a)} times")
                new = new.replace(a, b)
                LOG[(f"{rel}: {a}", b)] += 1
        if new != text:
            f.write_text(new, encoding="utf-8")
            n += 1
    lines = [f"{sum(LOG.values())} changes in {n} files"]
    lines += [f"{c}\t{a} -> {b}" for (a, b), c in sorted(LOG.items(), key=lambda x: (-x[1], x[0]))]
    print(lines[0])
    if log:
        Path(log).write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    args = sys.argv[1:]
    log = None
    if "--log" in args:
        k = args.index("--log")
        log = args[k + 1]
        del args[k:k + 2]
    main(args[0], log)
