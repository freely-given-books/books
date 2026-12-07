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
# 6. (stage 4) whilst -> while, amongst -> among (modern American, EDITION-RULES 3 "any old
#    spelling with a plain modern form"; the editor may override on the spelling page); the -t
#    verbs smelt -> smelled, burnt up -> burned up (burnt offering, a burnt child kept).
# 7. (stage 4) All of Grace's old words and English money (its AMERICAN table, the editor,
#    2026-11-01), in Spurgeon's own prose only (not hymns, verse lines or words in quotation
#    marks): ere -> before ("or ere" listed, not changed), mayhap -> perhaps, ay -> yes; pence,
#    pounds and farthings as money -> pennies, dollars, pennies ("the utmost farthing", Matt 5:26,
#    and pounds of weight kept).
# 8. (stage 4) dashes spaced, All of Grace's style (word — word), where the print closes them up.
# 9. (stage 4) a full stop where the print's last line ends without one (read on the page images:
#    the stop is not there; Oct 27 am, Jan 3, Apr 28, Sep 14, Sep 16, Nov 14, Dec 28 pm).
# Divine pronouns stay as printed. Scripture references are restyled after this by colophon's
# refstyle.py; capital runs are small capitals from smallcaps.json (editorial.py).
import re
import sys
from collections import Counter
from pathlib import Path

# British or old -> American, whole words, any case (a possessive ’s or ’ is kept: Saviour’s ->
# Savior’s)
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
    "whilst": "while", "amongst": "among",
    # stage 5 sweep: British forms the table lacked
    "pretence": "pretense", "pretences": "pretenses", "distil": "distill", "distils": "distills",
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
PHRASES = {"agains tthe Spirit": "against the Spirit", "touch ingthe ark": "touching the ark",
           # -t verbs (EDITION-RULES 3, elided forms; All of Grace spilt -> spilled)
           "so often smelt the": "so often smelled the", "to be burnt up": "to be burned up"}

# All of Grace's AMERICAN rules (old words, English money), in Spurgeon's prose only
OLD_WORDS = {"ere": "before", "mayhap": "perhaps", "ay": "yes"}
MONEY = {"We give to God pence when He deserveth pounds": "We give to God pennies when He deserveth dollars",
         "I have not five pounds in my pocket": "I have not five dollars in my pocket",
         "If He had but given us farthings": "If He had but given us pennies"}

# the last line printed without its full stop: (file, the reading's last words)
END_STOPS = [
    ("readings/1027-morning.typ", "written on the four corners of my house"),
    ("readings/0103-evening.typ", "from the beginning of this year even to the end of it"),
    ("readings/0428-evening.typ", "till my heart melts as wax before the fire"),
    ("readings/0914-evening.typ", "Therefore will we acknowledge our iniquities"),
    ("readings/0916-evening.typ", "Lord, rule us for thine own glory. Amen"),
    ("readings/1114-evening.typ", "The first I’ll wed the next to gain"),
    ("readings/1228-evening.typ", "than false peace and everlasting torment"),
]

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
    # (May 26 "Psalm iv. 22": the page prints "lv. 22", a transcription slip, fixed in orig at
    # stage 4)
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
            # the word pattern takes a possessive ’s or ’ with the word (Saviour’s): look the
            # word up without it and put it back (stage 5 fix: 45 Saviour’s, 1 traveller’s)
            base, poss = re.fullmatch(r"(.*?)((?:’s|’)?)", w).groups()
            if w.lower() in SPELLING:
                base, poss = w, ""
            low = base.lower()
            new = SPELLING.get(low) or COMPOUNDS.get(low) or (None if verse else ELIDED.get(low))
            if new is None:
                return w
            new = case_like(base, new) + poss
        LOG[(w, new)] += 1
        return new
    return re.sub(r"(?<![\w#’-])[A-Za-z][A-Za-z’]*(?![\w(\[-])", one, text)


def quoted(block):
    """per character: inside “ ” (curly double quotes)"""
    depth, out = 0, []
    for ch in block:
        if ch == "“":
            depth += 1
        out.append(depth > 0)
        if ch == "”" and depth:
            depth -= 1
    return out


def old_words(text):
    """OLD_WORDS and MONEY in prose outside quotation marks; "or ere" left (listed)"""
    for a, b in MONEY.items():
        if a in text:
            LOG[(a, b)] += 1
            text = text.replace(a, b)
    q = quoted(text)

    def one(m):
        if q[m.start()]:
            return m.group(0)
        w = m.group(0)
        if w.lower() == "ere" and re.search(r"\bor\s+$", text[max(0, m.start() - 4):m.start()]):
            return w
        new = case_like(w, OLD_WORDS[w.lower()])
        LOG[(w, new)] += 1
        return new
    return re.sub(r"(?<![\w#’'-])(" + "|".join(OLD_WORDS) + r")(?![\w’'-])", one, text, flags=re.I)


def space_dashes(text):
    """word—word -> word — word (All of Grace's space_dashes): not at a line's start or end, nor
    after punctuation (thus:—), nor before closing punctuation"""
    new = re.sub(r"(?<=[^\s\n—:;,.!?])—(?=[^\s\n—.,;:!?”’)\]])", " — ", text)
    if new != text:
        LOG[("word—word", "word — word")] += new.count(" — ") - text.count(" — ")
    return new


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
                b = respell(b, verse=b.startswith("#quote["))
                if not b.startswith(("#quote[", "#text-line[", "#text-ref[")):
                    b = old_words(b)
                out.append(space_dashes(b))
        new = "\n\n".join(out)
        rel = f.relative_to(root).as_posix()
        for name, words in END_STOPS:
            if name == rel:
                end = words + ("]" if new.rstrip().endswith(words + "]") else "")
                if not new.rstrip().endswith(end):
                    sys.exit(f"{rel}: does not end with {words!r}")
                k = new.rstrip().rfind(words) + len(words)
                new = new[:k] + "." + new[k:]
                LOG[(f"{rel}: {words}", words + ".")] += 1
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
