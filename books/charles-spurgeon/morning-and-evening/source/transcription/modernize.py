# Morning and Evening: the reg layer's machine modernizations, applied to chapters/typ freshly
# extracted from the TEI (then ./fgb sync records each as a reg decision; the orig layer keeps the
# New York printings as printed). The pattern is All of Grace's source/transcription/modernize.py.
#   modernize.py BOOK_DIR [--log FILE]
#   modernize.py BOOK_DIR --verse-refs [--log FILE]   (after refstyle.py: verse lines in full)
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
# 10. (card 429, the editor 12-06) WORDING: or ere -> before (Evening Nov 24), "Ay," -> "Yes,"
#    (Evening Oct 5), for aye -> forever (Morning Dec 10), betwixt -> between (Morning Mar 19).
# 11. (card 429) --verse-refs: the verse line's book named in full (FULL_NAMES).
# 12. (Classic suspects, 12-07; work/morning-and-evening/proof/suspects-edits.py has the orig
#    fixes) Counsellor, Oct 27's three references, Dec 2's Sol. Song, Nov 29/Dec 18's drop-cap
#    words, Feb 16's ellipsis.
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
    # Classic suspects (12-07): Feb 8 "the Mighty Counsellor" (All of Grace's table has it)
    "counsellor": "counselor", "counsellors": "counselors",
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
    # (card 429, 12-06) "The iron did swim" is 2 Kings 6:6 (KJV; CCEL 6:6); both printings 9
    ("readings/0113-evening.typ", "[2 Kings vi 9]", "[2 Kings vi. 6]"),
    # (card 429) verse lines refstyle could not read: the transcription's "ii i." for iii.
    # (London iii.; KJV Neh 3:15 "the king's garden", Rev 3:19 "be zealous"), a lost stop
    # after the chapter, a doubled verse, a stray comma
    ("readings/0412-evening.typ", "[Nehemiah ii i. 15]", "[Nehemiah iii. 15]"),
    ("readings/0607-evening.typ", "[Revelation ii i. 19]", "[Revelation iii. 19]"),
    ("readings/0625-evening.typ", "[Gen. viii 9]", "[Gen. viii. 9]"),
    ("readings/0710-evening.typ", "[Genesis i 5]", "[Genesis i. 5]"),
    ("readings/1216-evening.typ", "[Isaiah xlviii 8]", "[Isaiah xlviii. 8]"),
    ("readings/0717-evening.typ", "[1 Kings xviii. 40 40]", "[1 Kings xviii. 40]"),
    ("readings/0521-evening.typ", "[Genesis xlii. 2,]", "[Genesis xlii. 2]"),
    ("readings/1204-evening.typ", "[Romans viii. 23,]", "[Romans viii. 23]"),
    # (Classic suspects, 12-07) Oct 27's other faithful sayings, the same numbers in both
    # printings: "Godliness is profitable ... This is a faithful saying" is 1 Tim 4:8-9 (printed
    # iv. 6); "This is a faithful saying, that they which have believed in God might be careful
    # to maintain good works" is Titus 3:8 (printed iii. 3); "It is a faithful saying, If we
    # suffer ..." is 2 Tim 2:11-12 (printed ii. 12)
    ("readings/1027-morning.typ", "1 Timothy iv. 6", "1 Timothy iv. 8, 9"),
    ("readings/1027-morning.typ", "Titus iii. 3", "Titus iii. 8"),
    ("readings/1027-morning.typ", "2 Timothy ii. 12", "2 Timothy ii. 11, 12"),
    # (Classic suspects) a running-text "Sol. Song" refstyle does not read (Dec 2 am)
    ("readings/1202-morning.typ", "(Sol. Song iv. 1.)", "(Song of Solomon iv. 1.)"),
    # (Evening Classic suspects, 12-07) Feb 12 pm: "He shall abide with you for ever" is John
    # 14:16 (the reading is on the Holy Spirit); both 1868 printings, London and New York, print
    # Psalm lxi. 7 (KJV "He shall abide before God for ever"); London 1870 and CCEL John xiv. 16.
    # The 1868 verse line is kept; orig keeps the printed reference.
    ("readings/0212-evening.typ", "[Psalm lxi. 7]", "[John xiv. 16]"),
]

# the editor's wording decisions (Vikunja card 429, 2026-12-06; source/wording-candidates.md
# items 2-5): (file, as printed, the reading text), each found exactly once
WORDING = [
    ("readings/1124-evening.typ", "or ere the solemn day shall dawn",
     "before the solemn day shall dawn"),
    ("readings/1005-evening.typ", "“Ay,” rejoined a third", "“Yes,” rejoined a third"),
    ("readings/1210-morning.typ", "that blessed face for aye", "that blessed face forever"),
    ("readings/0319-morning.typ", "no road betwixt my soul and heaven",
     "no road between my soul and heaven"),
    # (Classic suspects, 12-07) the drop-cap word's second half, after the hyphen, left in
    # capitals by DROP_CAP_CASE (colophon's opening_case stops at the hyphen)
    ("readings/1129-morning.typ", "Tale-BEARING emits", "Tale-bearing emits"),
    ("readings/1218-morning.typ", "Garment-RENDING, and other", "Garment-rending, and other"),
    ("readings/0314-evening.typ", "Fellow-PILGRIM, say not", "Fellow-pilgrim, say not"),
    # (Classic suspects) Feb 16 am: the page's ellipsis of two spaced points, in the edition's
    # form
    ("readings/0216-morning.typ", "#emph[learned] . . to be content", "#emph[learned]... to be content"),
    # (card #235, the editor 12-07, option 1) Nov 26 pm: "O Ziona" in both 1868 printings, London
    # and New York; a printer's slip for Zion ("her desolations" follows; Spurgeon nowhere else
    # writes "Ziona"). Orig keeps it as printed.
    ("readings/1126-evening.typ", "O Ziona, the beautiful", "O Zion, the beautiful"),
    # (card #241, the editor 12-07, option 1) Feb 25 pm: "he had to go to Tarshish after all" in
    # both 1868 printings and London 1870; Jonah fled to Tarshish and had to go to Nineveh (Jonah
    # 3:3). The later revised text (CCEL) reads "Nineveh". Orig keeps it as printed.
    ("readings/0225-evening.typ", "he had to go to Tarshish after all", "he had to go to Nineveh after all"),
]

# the verse line's reference with the book's name in full (the editor, card 429 item 1,
# 2026-12-06: "— Joshua 5:12", "— 1 Chronicles 5:22", as on the approved pages); references in
# the running text keep the SBL short names. Run after refstyle.py (--verse-refs), which gives
# the short names; the printed "Canticles", "Solomon's Song" and "Sol. Song" are all "Song of
# Solomon", a single psalm "Psalm".
FULL_NAMES = {
    "Gen": "Genesis", "Exod": "Exodus", "Lev": "Leviticus", "Num": "Numbers",
    "Deut": "Deuteronomy", "Josh": "Joshua", "Judg": "Judges", "Ruth": "Ruth",
    "1 Sam": "1 Samuel", "2 Sam": "2 Samuel", "1 Kgs": "1 Kings", "2 Kgs": "2 Kings",
    "1 Chr": "1 Chronicles", "2 Chr": "2 Chronicles", "Ezra": "Ezra", "Neh": "Nehemiah",
    "Esth": "Esther", "Job": "Job", "Ps": "Psalm", "Prov": "Proverbs", "Eccl": "Ecclesiastes",
    "Song": "Song of Solomon", "Solomon’s Song": "Song of Solomon",
    "Sol. Song": "Song of Solomon", "Isa": "Isaiah", "Jer": "Jeremiah", "Lam": "Lamentations",
    "Ezek": "Ezekiel", "Dan": "Daniel", "Hos": "Hosea", "Joel": "Joel", "Amos": "Amos",
    "Obad": "Obadiah", "Jonah": "Jonah", "Mic": "Micah", "Nah": "Nahum", "Hab": "Habakkuk",
    "Zeph": "Zephaniah", "Hag": "Haggai", "Zech": "Zechariah", "Mal": "Malachi",
    "Matt": "Matthew", "Mark": "Mark", "Luke": "Luke", "John": "John", "Acts": "Acts",
    "Rom": "Romans", "1 Cor": "1 Corinthians", "2 Cor": "2 Corinthians", "Gal": "Galatians",
    "Eph": "Ephesians", "Phil": "Philippians", "Col": "Colossians",
    "1 Thess": "1 Thessalonians", "2 Thess": "2 Thessalonians", "1 Tim": "1 Timothy",
    "2 Tim": "2 Timothy", "Titus": "Titus", "Phlm": "Philemon", "Heb": "Hebrews",
    "Jas": "James", "1 Pet": "1 Peter", "2 Pet": "2 Peter", "1 John": "1 John",
    "2 John": "2 John", "3 John": "3 John", "Jude": "Jude", "Rev": "Revelation",
}
FULL_NAMES.update({v: v for v in list(FULL_NAMES.values())})
VERSE_REF = re.compile(r"#text-ref\[(" + "|".join(re.escape(k) for k in sorted(
    FULL_NAMES, key=len, reverse=True)) + r") (\d+(?::\d+(?:–\d+)?(?:, \d+)*)?)\]")


def verse_refs(book, log=None):
    """--verse-refs: every verse line's book in full; a reference not in the house form stops"""
    root = Path(book) / "chapters/typ"
    n = changed = 0
    for f in sorted((root / "readings").glob("*.typ")):
        lines = f.read_text(encoding="utf-8").split("\n")
        out = []
        for ln in lines:
            if ln.startswith("#text-ref["):
                m = VERSE_REF.fullmatch(ln)
                if not m:
                    sys.exit(f"{f.name}: verse line reference not in the house form: {ln}")
                ln = f"#text-ref[{FULL_NAMES[m.group(1)]} {m.group(2)}]"
                n += 1
            out.append(ln)
        if out != lines:
            f.write_text("\n".join(out), encoding="utf-8")
            changed += 1
    print(f"{n} verse lines, {changed} files changed")
    if log:
        Path(log).write_text(f"{n} verse lines, {changed} files changed\n", encoding="utf-8")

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
        for name, a, b in WORDING:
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
    if "--verse-refs" in args:
        args.remove("--verse-refs")
        verse_refs(args[0], log)
    else:
        main(args[0], log)
