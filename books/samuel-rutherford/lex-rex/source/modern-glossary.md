# Lex, Rex: Modern English glossary

Binding renderings for the Modern English edition of Samuel Rutherford's *Lex, Rex, or The Law and the Prince*
(London 1644; Classic from EEBO-TCP A57975, checked on the 1644 page images, in `chapters/typ`). The general rules are
`MODERN-ENGLISH-RULES.md`. This is the first Rutherford Modern, and no earlier glossary covers his political
vocabulary. Where a term is shared with an earlier Modern (Owen, Shepard: immediately, virtually, proper, the false
friends of the rules §3.6 table), that book's rendering binds here too. Written at stage 1 (2026-12-16) from the
counts in `~/Projects/fgbooks/work/lex-rex-modern/` (`verse-counts.txt`, `ff-classic-counts.tsv`, `latin-runs.tsv`)
and a sample read of the Preface and Questions I, IX, XIX, XXIII, XXXIII and XLIII. Only the editor changes anything here.

The Classic's wording decisions are final (card #278). King, Kings and Emperor keep their capitals (house rule), as
in the Classic.

## Layout kept exactly

- **Paragraph for paragraph**, the same blank-line blocks in the same order.
- **The book's shape:** `preface.typ` (`== The Preface`), then `question-01.typ` … `question-44.typ`. Each opens with
  `== Question I` (copy it **exactly**: it is the contents and running-head label) and the printed head as
  `#align(center)[QUEST. I. …]`. Question I also has `#align(center)[Lex, Rex.]` (keep it exactly).
- **The printed heads are modernized** like the text, inside the same `#align(center)[…]`:
  - `QUEST.` → `QUESTION`, and the Classic's numerals are normalized to the `==` line's (`QUEST. IIII.` →
    `QUESTION IV.`, `QUEST. XIIII.` → `QUESTION XIV.`, `QUEST. XXXIIII.` → `QUESTION XXXIV.`);
  - the wording is modern English, the question kept as a question ("Whether or no" → "Whether"; "be" → "is"):
    `QUEST. IV. Whether the king be only and immediately from God, & not from the people.` →
    `QUESTION IV. Whether the King is from God only and directly, and not from the people.`;
  - capitals follow the Classic text: King, Kings, Parliament, Estates, God and names keep theirs; other common
    nouns are lowercase ("Royal dignity" → "royal dignity", "Defensive war" → "defensive war", "Prerogative" →
    "prerogative");
  - italics and `#emph[…]` as the Classic (`#emph[Scotland,]`), a reference in it in the Classic's form
    (`#emph[Rom 13:1.]`), Latin in it bracketed (`#emph[Salus Populi.]` → `#emph[Salus Populi]` \[the safety of the
    people\]).
- **In-text "Quest."** (Question I: `Quest. I. #emph[Whether government be warranted by a divine law?]`) → `Question
  I.`; elsewhere `Quest.` (a question he puts) → `Question`.
- **Disputation labels**, written out, keeping the Classic's italics and numbers exactly where they stand:
  | Classic | Modern |
  |---|---|
  | `Obj.`, `Object.` (64) | `Objection` |
  | `Ans.`, `Answ.` (290) | `Answer` |
  | `Assert.` (45) | `Assertion` |
  | `Arg.`, `Argum.` (49; mostly margin notes) | `Argument` |
  | `Conclus.` | `Conclusion` |
  | `Quest.` | `Question` |
  | `Ergo` (219, his syllogisms' conclusion) | **kept**: `Ergo` (`#emph[Ergo,]` as the Classic); it is in today's dictionaries and is his disputant's voice |
  | `The proposition … The assumption …` (major and minor of the syllogism) | **kept** (his logic terms; "the assumption" = the minor premise) |
  E.g. `#emph[Assert.] 1.` → `#emph[Assertion] 1.`; `#emph[Obj.] 8.` → `#emph[Objection] 8.`; `Ans.` → `Answer.`
- **Outline marks and point numbers exactly as the Classic.** A paragraph's opening mark stays (`1\.`, `2\.`,
  `(1.)`, `\[1.\]`, `First,`), and so do the run-in numbers inside a paragraph ("1. … 2. … 3."), even where the print
  numbers oddly ("5. … 5." in Question XXXIII: keep and list it). The print sets the outline full width with level
  marks (`OUTLINE_MARKS`, `scripts/outline_marks.typ`); the chapters carry the levels as `#pad(left: 2.0em)[…]`
  (422) and `#pad(left: 4.0em)[…]` (71) around `#par(first-line-indent: (amount: 12pt, all: true))[…]`, and some
  bare `#par(…)[…]` blocks. **Copy every such wrapper exactly**; only the words inside change; the closing `]]` /
  `]` stays. The Modern's levels and point counts must equal the Classic's (rules §9.3); `./fgb outline` is run on
  the join.
- **Footnotes (822)** are the 1644 margin notes: Rutherford's summaries of the paragraph ("How government is from
  God."), argument numbers (`#emph[Argum.] 2.`, `7 #emph[Arg.]`), and citations of his authorities and opponents in
  Latin abbreviation (`#emph[Sacr. san. reg. maj. c.] 5.`, `#emph[Barclaius contr. Monarch. l.] 4. #emph[c.] 10.`).
  Keep every footnote, the same number per paragraph (check.py counts them). Their English is modernized like the
  text; citation abbreviations, book titles and law references stay **exactly** as the Classic; Latin sentences get
  their bracket (below). **Each marker moves to the end of the sentence or quotation it belongs to** (rules §9.1); a
  note printed at a paragraph's head, before its point number (`#footnote[Civil power … from God.] 2.
  #emph[Conclus.] …`), goes to the end of that first sentence. A note must not sit inside `#emph[…]`: put it after
  the closing `]`.
- **Argument numbers in the margin** (rules §9.2): most repeat a number the body already has (body "1. Because …",
  note "Argum. 1."): keep both. Where a margin number is the **only** number of a point (the body has none), keep
  the note and list the place in your reply; stage 3 brings it into the body.
- **References** (`Rom 13:1`, `1 Sam 8:9, 11`, `Deut 17:14, 15, 16, 17`, `v. 8`): every one kept, in the
  Classic's exact form, in place (check.py compares them). Not Scripture, but looking like it: the Scots Acts of
  Parliament (`Parl. 3. Of K. James the 1. Act 48.`; the Classic sometimes prints "Acts 8", "Acts 1" there, a
  reference-styling slip): keep the Classic's form and list each such place.
- **Quotations set in italics** (the 1644 print's way): Scripture and other men's words quoted in English (the
  Prelate's, Barclay's, Ferne's, Arnisaeus's arguments; the Acts of Parliament; the coronation oath; a Father)
  become **roman inside curly quotation marks** (rules §1.4). Whole paragraphs in italics that state the Prelate's
  case (Question IX's opening) are a quotation: roman, in quotation marks. **His italics of emphasis and of names
  stay** (`#emph[King]`, `#emph[Christ,]`, `#emph[Holland,]`, `#emph[royalty]`), as do book titles, citation
  abbreviations and Latin. Where an italic run is both (a word of a verse picked out in his sentence), keep the
  italics and add no marks. When unsure, keep the italics.
- **Hyphenated compounds** → today's spelling (Church-officers → church officers, road-ways → roadways,
  self-defense stays).
- **"etc."** stays; **"i. e."** → "that is"; **"to wit"** (36) → "namely"; **"viz."** → "namely".

## His central terms (kept, or rendered one way)

| Classic | Modern English | Note |
|---|---|---|
| the King, Kings, King's, the Emperor | **kept, capital** (house rule) | as the Classic, italics included |
| prince, princes (lowercase in the Classic) | **kept** | |
| prerogative, prerogative royal (128) | **prerogative**; "prerogative royal" → **royal prerogative** | his term; never "privilege" |
| jus regis, jus coronae, jus personae, Lex Regia | kept in Latin, bracketed: \[the right of the king\], \[the right of the crown\], \[the right of the person\], \[the royal law\] | first use in each Question at least; his own gloss where he gives one |
| the manner of the King (1 Sam 8:9, 11) | **the manner of the King** | the verse's word, his argument (below) |
| the Prelate, the P. Prelate, P. P. (John Maxwell, bishop of Ross, author of *Sacro-sancta regum majestas*) | **kept exactly**: "the Prelate", "the P. Prelate", "P. P." | Rutherford never writes "P." out (he calls him "popish", "pretended", "poor" in places); no guess of ours |
| prelates, prelacy, prelatical | kept, lowercase as the Classic | |
| Royalists, royalists (219) | **royalists**, as the Classic's case | |
| Malignants (10) | **Malignants** | the Covenanters' name for the King's party; kept, capital |
| Sectaries (10) | **sectarians** | |
| Papists, popish, Jesuits, Puritans, Anabaptists, Socinians | kept (dated words, still understood: rules §3.8) | |
| the Estates, the three Estates; the States (= estates of the realm, of Parliament) | **the Estates** (capital) | "the States" of Holland or the United Provinces stays "the States" |
| Parliament, Parliaments | kept, capital | |
| Convention (of the Estates) | kept | |
| the people, the community (106), the people collectively | **kept** | his central subject; never "citizens", "society" |
| the commonwealth, republic | **kept** | |
| the body politic | kept | |
| magistrate, magistracy (172) | **kept** | |
| inferior judges / inferior magistrates (around 200) | **kept**: "inferior judges", "inferior magistrates" | his doctrine (the lower magistrate), always set against "supreme"; "inferior to" = lower than stays |
| tyrant, tyranny, tyrannous | kept | |
| absolute (power, monarch, monarchy) | kept | |
| sovereignty, sovereign | kept | |
| fiduciary (16) | **kept** | a trust held for others, still the legal word |
| **tutor** (41), **tutors**, **pupil** (13), tutory, curator | **guardian**, **guardians**, **ward(s)**, guardianship, trustee | false friend: the civil law's guardian of a minor, not a teacher. Where he sets "tutor" beside "master or teacher" as a separate image ("the tutor less than all the children, … the master or teacher less than all the scholars"), it is still **guardian** |
| covenant (269), oath, the Covenant | **kept** | "made a covenant", "covenant betwixt King and people" |
| ordinance of God, ordinance of man (99) | **kept** | Rom 13:2, 1 Pet 2:13: his argument rests on the word |
| the higher powers, the powers, power (as office) | **kept** | Rom 13:1 (below) |
| minister of God (25) | **kept** | Rom 13:4 |
| resist, resistance, defensive wars, self-defense, passive obedience | kept | |
| the law of nature, the law of nations | kept | |
| salus populi (suprema lex) | Latin kept, bracketed \[the safety of the people (is the supreme law)\] | Question XXV's matter |
| coactive (power) (25) | **coercive** | today's word for the same thing |
| unction, anointed, the Lord's anointed | kept | |
| vicegerent, vicar, deputy, lieutenant (of God) | kept | |
| hereditary, elective, election (of a King), suffrages | kept; suffrages → **votes** | |
| conquest | kept | |
| the Lords of Session, Lords of the Articles, Kirk | kept | Scottish courts and church, names |
| lieges (in the Acts) | **subjects** | |
| allanerly (Scots, in the Acts) | **only** | |
| a mean (51), the mean (= means) | **a means**, the means | "mean" read today as cruel or average |
| formally / materially; eminently / virtually; univocally / analogically; in abstracto / in concreto; per se / per accidens | **kept as his school terms where they come as a pair or a distinction** (formally … materially). Alone: **formally** → "as such", "in its very nature" (never "officially"); **virtually** → "in power", "in effect" (rules §3.5); **eminently** → "in a higher way"; **per accidens / by accident** → "incidentally" | Latin pairs keep their brackets |
| immediately (178) | **directly** where it means without means between ("immediately from God" = not through the people; Question IV's title); in time it stays | as Shepard |
| mediately, mediate | **through means**, **indirectly** | |
| the Apostle | Paul (never "the Apostles'" unless several) | |
| the Holy Ghost | the Holy Spirit | |
| Jehovah | Yahweh (rules §7b); inside Latin it stays, its bracket says Yahweh | |
| gospel, Gospel | lowercase **gospel** | |

Gendered language stays (man, men, he, brethren, "a private man", "every man is born free").

## The key verses (BSB, adjusted only where Rutherford leans on the word)

His Scripture is the King James and Geneva wording; the BSB is adjusted where his argument rests on a word
(rules §5.2, §7.9). Quote only what he quotes; his paraphrases stay his, in modern words; no "…" inside a quotation
(§5.7). **One verse, one rendering** across the book. The counts are references in the Classic (`verse-counts.txt`).
LORD in a quoted verse → `#smallcaps[Lord]`; his prose "the Lord" stays. Plural you is marked (Scripture's "ye").

- **Rom 13:1-7** (Rom 13 referred to 60×; Question XXXIII expounds v. 1). His whole case rests on the KJV words
  "higher powers", "the powers that be are ordained of God", "resisteth … the ordinance of God", "the minister of
  God", "beareth not the sword in vain", "for conscience sake", none of which the BSB has. Use:
  - v. 1: "**Let every soul be subject to the higher powers. For there is no power but from God; the powers that
    exist are ordained by God.**" (his short "There is no power but of God" → "There is no power but from God")
  - v. 2: "**Whoever resists the power resists the ordinance of God, and those who resist will bring judgment on
    themselves.**" ("damnation" where he quotes it → "judgment"; he never argues from that word)
  - v. 3: "**For rulers are not a terror to good works, but to evil.** Do you want to be unafraid of the one in
    authority? Then do what is right, and you will have his approval." (singular "you": the KJV's "thou")
  - v. 4: "**For he is the minister of God to you for good.** But if you do wrong, be afraid, **for he does not bear
    the sword in vain. He is the minister of God, an avenger to execute wrath on him who does evil.**" ("the
    minister of God for good", 21×; "to you" singular, unmarked)
  - v. 5: "Therefore you must be subject, **not only because of wrath, but also for conscience' sake.**" (his
    "(or civil punishment)" after "wrath" stays his)
  - v. 6: "This is also why you⁺ pay tribute. For they are **God's ministers**, who devote themselves to this very
    thing."
  - v. 7: "Pay to all what is due them: **tribute to whom tribute is due, custom to whom custom**, fear to whom
    fear, honor to whom honor." (he argues that tribute is wages for the work)
- **Deut 17:14-20** (Deut 17 referred to 48×). He leans on "**set** a king over thee", "**whom the Lord thy God
  shall choose**", "**from among thy brethren**", and the king's copy of the law (vv. 18-20). Singular (Israel as
  "thou"): no mark.
  - v. 14: "When you come to the land that the #smallcaps[Lord] your God is giving you, and possess it and dwell in
    it, and say, '**I will set a king over me, like all the nations around me**,'"
  - v. 15: "**you shall surely set over you a king whom the #smallcaps[Lord] your God chooses; one from among your
    brothers you shall set as king over you.** You may not set a foreigner over you, who is not your brother." (his
    "Thou shalt in any wise set him King over thee": "in any wise" → "surely"; his own bracketed "(him)", "(One)"
    stay where he prints them)
  - vv. 16-17: BSB ("He must not acquire many horses for himself …"; "**neither shall his heart be lifted up**" is
    v. 20, below)
  - v. 18: "When he sits on the throne of his kingdom, **he shall write for himself a copy of this law in a book**,
    from the one before the Levitical priests." (he argues the King is under a written law: "law", not
    "instruction")
  - v. 19: "**It shall be with him, and he shall read in it all the days of his life**, that he may learn to fear
    the #smallcaps[Lord] his God by keeping all the words of this law and these statutes, and doing them,"
  - v. 20: "**that his heart may not be lifted up above his brothers**, and that he may not turn aside from the
    commandment, to the right or to the left, so that he may prolong his days in his kingdom, he and his sons, in
    the midst of Israel." ("above his brothers": his argument that the King is not above the people's dignity)
- **1 Sam 8:9-18** (1 Sam 8 referred to 29×; Question XVIII expounds it). The BSB keeps "**the manner of the
  king**" (v. 9, v. 11): keep it (his *jus regis*, "the law or manner of the King"). v. 9: "Now listen to their
  voice; but you shall solemnly warn them and show them **the manner of the king who will reign over them**." v. 11:
  "**This will be the manner of the king who will reign over you⁺: he will take your⁺ sons** and appoint them for
  himself …" (vv. 11-17 BSB, every plural marked: your⁺ sons, your⁺ daughters, your⁺ fields …). v. 18: "And you⁺
  will cry out in that day because of your⁺ king whom you⁺ have chosen for yourselves⁺, and the #smallcaps[Lord]
  will not answer you⁺ in that day." (he leans on "cry out": prayers and tears, not resistance; BSB "beg for relief"
  loses it). v. 7: BSB ("they have rejected Me as their king").
- **1 Sam 10:25**: "Then Samuel told the people **the manner of the kingdom**, and **wrote it in a book and laid it
  up before the #smallcaps[Lord]**." (he pairs it with 8:9, 11 as the law of the kingdom: "manner" and "wrote it in
  a book" stay; BSB "rights of kingship … on a scroll")
- **1 Sam 10:1**: BSB, but "**captain over His inheritance**" where he calls the King "the captain and leader of the
  Lord's inheritance" (BSB "ruler").
- **2 Sam 5:1-3** (14×): v. 3: "So all the elders of Israel came to the king at Hebron, and King David **made a
  covenant with them in Hebron before the #smallcaps[Lord]**, and they anointed David king over Israel." (BSB, with
  the KJV order he quotes: "made a covenant with them"). v. 2: BSB, "'You will **shepherd** My people Israel, and you
  will be **ruler** over them'" (his "feed" → "shepherd", the BSB's word, in his prose too where he quotes it).
- **2 Kgs 11:17**: "And Jehoiada made a covenant **between the #smallcaps[Lord] and the king and the people**, that
  they should be the #smallcaps[Lord]'s people; **between the king also and the people**." (he leans on the second
  covenant, king and people)
- **1 Sam 12:25**: "But if you⁺ still do wickedly, **you⁺ shall be swept away, both you⁺ and your⁺ king**." (his
  "consumed" → BSB "swept away"; the "both you and your king" he argues from kept). v. 14, v. 24: BSB.
- **1 Pet 2:13-14** (15×): "**Submit yourselves to every ordinance of man for the Lord's sake, whether to the king
  as supreme, or to governors, as those sent by him** for the punishment of evildoers and the praise of those who do
  well." (BSB "every human institution" loses his "ordinance of man", the King as the people's making). v. 17: "Honor
  all people. Love the brotherhood. Fear God. **Honor the king.**" vv. 18-19: BSB ("Servants, submit yourselves to
  your masters …", the "unreasonable" masters he argues from).
- **Prov 8:15-16**: "**By me kings reign, and princes decree justice. By me princes rule, and nobles, all the judges
  of the earth.**" (his "By me Kings reign": "kings" and "reign" kept; "princes decree justice" his; v. 16 "all the
  judges" is his point for inferior judges)
- **Eccl 8:2-4**: v. 2: "**Keep the king's command, because of the oath of God.**" (his covenant argument rests on
  "the oath of God"; his "I counsel thee" opening may stay as his). vv. 3-4: "Do not hasten to leave his presence;
  do not persist in an evil thing, for he does whatever pleases him. **Where the word of a king is, there is power;
  and who may say to him, 'What are you doing?'**" (the royalists' Objection 8 in Question XXXIV rests on "power").
- **2 Chr 19:6-7** (the most cited text, 31×): "Take heed what you⁺ do, **for you⁺ judge not for man but for the
  #smallcaps[Lord], who is with you⁺ in the judgment.** Now let the fear of the #smallcaps[Lord] be upon you⁺; take
  care and do it, for there is no injustice with the #smallcaps[Lord] our God, no partiality, no taking of bribes."
  (his "their judgment is not the judgment of men, but of the Lord" is his paraphrase, kept)
- **Deut 1:15-17** (23×): v. 16: "Hear the cases between your⁺ brothers, and judge righteously between a man and his
  brother or the foreigner with him." v. 17: "**You⁺ shall not show partiality in judgment; you⁺ shall hear the small
  as well as the great; you⁺ shall not be afraid of the face of man, for the judgment is God's.**" (he leans on "the
  judgment is God's": kept; BSB "judgment belongs to God")
- **1 Tim 2:1-2** (14×): "… **for kings and for all who are in authority, that we may lead a quiet and peaceable
  life in all godliness and honesty**" → modern: "in all godliness and **dignity**" (BSB; he names the end of
  government "a godly, honest, and peaceable life": his own words modernized "a godly, decent and peaceable life").
- **Ps 82:1, 6-7**: v. 1: "God stands in the congregation of the mighty; **He judges among the gods.**" v. 6: "I
  said, '**You⁺ are gods**, and all of you⁺ are sons of the Most High.'" v. 7: "**But you⁺ will die like men.**"
  (Preface and Question V lean on "die like men")
- **Ps 78:70-72**: BSB, "**shepherd** His people Jacob" (his "feed" → shepherd where he quotes it).
- **Isa 49:23**: "Kings will be your **foster fathers**" (BSB): his "nurse fathers", "nursing fathers" in prose →
  **foster fathers** (the refrain kept with the verse).
- **Gen 9:6**: "Whoever sheds man's blood, by man shall his blood be shed; for in the image of God He made man."
  (his "image of God" argument; "man" kept)
- **Prov 24:11-12** (Preface, Questions XXXIV, XXXVI, XXXVII, XL: the duty to rescue): "**Deliver those who are drawn
  to death, and hold back those stumbling to the slaughter.** If you say, 'Surely we did not know this,' does not He
  who weighs the hearts consider it? … **will He not repay each man according to his works?**" (his "drawn to death"
  and "render to every man according to his works")
- **Jer 22:3, Isa 1:17**: BSB ("Rescue the victim of robbery from the hand of his oppressor"; "seek justice and
  correct the oppressor; defend the fatherless").
- **Num 11:14-17**: BSB, "**they will bear the burden of the people with you**" (his inferior judges sharing
  Moses's burden).
- **Mic 3:1-3, Ezek 22:27, Zeph 3:3, Isa 3:14**: BSB (judges as wolves and lions).
- **Deut 13:6-9**: BSB, "**your hand shall be first against him**" (v. 9) where he argues the private man's hand.
- **2 Sam 18:3**: BSB, "**you are worth ten thousand of us**".
- **Ps 89:20, 27**: BSB ("I will appoint him as My firstborn").
- **Titus 3:1**: "Remind them to be subject to rulers and authorities" (BSB "the believers" → "them", the Greek).
- **John 19:11**: "You would have no power over Me if it were not given to you from above" (BSB; "power" kept).

Any other verse he expounds (two or more sentences leaning on its words): BSB, adjusted the same way, and listed in
the drafter's reply.

## Latin, Greek, Hebrew

Counted by script (`latin-runs.tsv`; tool `tools/latin_count.py`): about 550 Latin places (~3,500 words) in the body
and ~100 places (~950 words) in the notes, besides citation abbreviations and book titles; Rutherford translates
about a quarter himself. Greek (Rom 13's ἐξουσίαι ὑπερεχούσαι, the Septuagint, a few Fathers) and some Hebrew
(משפט, וימליכו …) in the text.

**Card #282: the editor chose option 1 (2026-12-16).** Translate all of it, as follows:

- **Every Greek, Hebrew and Latin word is copied exactly as in `chapters/typ`**, accents, points and punctuation
  included (a suspected misprint is listed, not corrected).
- **Where Rutherford translates or explains it** (before or after: "#emph[Florus, Nomen Regis invidiosum,]" is not
  translated, but "#emph[Quod vi partum est imperium, vi dissolvi potest.] Every conquest made by violence may be
  dissolved by violence" is), nothing is added; his rendering is his, modernized.
- **Where he leaves it untranslated, add our translation in square brackets straight after it**, escaped `\[…\]`,
  roman (rules §8.6), **in the body and in the notes**: one bracket per Latin run, after its closing `]`, before any
  reference or citation that follows; a long run of several sentences may take one bracket per sentence. Translate
  faithfully, as plainly as the Latin allows; Latin quoting Scripture follows the BSB (as adjusted above) as far as
  the Latin allows; a legal maxim in the usual English form where there is one.
- **No bracket for:** book titles and citation abbreviations (*Sacr. san. reg. maj. c.* 5.; *de jure belli & pac.
  L.* 1.; *L. Merito praesumi. ff. de just. & jure*; *Parl.* 3.); names; and Latin tags in ordinary English
  dictionaries: *de facto, de jure, per se, ex officio, bona fide, vice versa, etc., et cetera, ipso facto, a
  fortiori*. Other short tags (*in abstracto, in concreto, per accidens, quoad, jus coronae, in foro conscientiae,
  pro re nata*) take a bracket at their **first** occurrence in each Question; after that, in the same Question, none.
- Settled renderings (use these each time): *Salus populi (suprema lex)* \[the safety of the people (is the supreme
  law)\]; *Rex est Rex secundum legem* \[the King is King according to the law\]; *Illud tantum possumus quod jure
  possumus* \[we can do only what we can do by right\]; *jus regis* \[the right of the king\]; *Lex Regia* \[the
  royal law\]; *in abstracto / in concreto* \[in the abstract / in the concrete\]; *non causa pro causa* \[a false
  cause\]; *a facto ad jus non valet consequentia* \[from what is done to what is right is no valid inference\];
  *quoad* \[as to\]; *cumulative, not privative* (of jurisdiction) in English → **shared, not exclusive**.

## Names

Opponents and authorities as the Classic, in modern forms in the text; **notes keep the Classic's citation forms
exactly** (Barclaius, Arnisaeus, Hieron.).

- **Titles follow the Classic** (rules §7b): Master stays Master, Mr. stays Mr.; the abbreviation "M." before a name
  is **Master** (M. Symmons → Master Symmons); "D." before a name is **Dr.** (D. Ferne → Dr. Ferne); "Doctor Ferne"
  stays.
- One spelling per person in the text: **Ferne** (Henry Ferne; also for "Fern"), **Symmons** (Edward Symmons; also
  for Simmons, Symons), **Maxwell** (also for Maxwel), **Barclay** (also for Barclaius in the text; William Barclay,
  *De regno … contra Monarchomachos*), **Arnisaeus** (Henning Arnisaeus), **Grotius**, **Spalato** (Marc Antonio de
  Dominis, archbishop of Spalato: "Spalato" kept as he names him), **Spottiswoode** (for Spotswood), **Winzet**
  (for Winzetus, Ninian Winzet), **Bellarmine**, **Suarez**, **Vasquez**, **Molina**, **Covarruvias**, **Bodin**,
  **Althusius**, **Junius Brutus** (the *Vindiciae*), **Buchanan**, **Knox**, **Melville** (for Melvin),
  **Augustine** (for Austin), **Jerome** (for Hierom, Hieron.), **Tertullian**, **Ambrose**, **Chrysostom**,
  **Aquinas**, **Lyranus** (Nicholas of Lyra; kept as he names him), **Ulpian**, **Bartolus**,
  **Baldus**, **Calvin**, **Beza**, **Pareus**.
- Biblical names in the BSB's form (Achab → Ahab, Jezabell → Jezebel, Elias → Elijah, Eliseus → Elisha, Aegypt →
  Egypt, Goliah → Goliath, Jehosaphat → Jehoshaphat, Ozias → Uzziah).
- Places: today's form where only the spelling differs (Britain, Scotland, England, Holland); an old place name is
  kept with today's in brackets (rules §8.7).
- Kings: K. James → King James; K. Charles → King Charles; "James the 6." → "James VI".

## False friends and old words (replaced in the text, never glossed)

The rules §3.6 table applies. Rutherford's own, found by scanning the Classic against
`references/false-friends.tsv` (`ff-classic-counts.tsv`; counts are the Classic's hits; decide by sense in each
place):

| Rutherford (count) | Modern English |
|---|---|
| subjects (261) | **kept** (people under a king; "subjects of the law" too) |
| immediately (178) / mediately | see central terms: **directly** / **through means** (time: stays) |
| prove (151), proved | kept (= demonstrate); "prove" = test → **test** |
| estates (119) | **the Estates** (of the realm); "estate" = condition → **state**; = property → **estate** |
| civil (103) | kept (civil power, civil war, civil law) |
| argument(s) (116) | kept |
| suffer (75), suffered, sufferings (52) | **allow, permit** where it means allow; suffer = endure stays |
| mere (60), merely | kept where it means "only" ("by mere approbation", "mere will": his sense today's); = pure, sheer → **sheer** |
| positive (57; positive law) | kept (a law resting on a command; his term) |
| arbitrary (55; arbitrary government, power) | kept (today's sense) |
| legal (55) | kept |
| proper (49), properly (53) | **own**, **particular**; **strictly**, **in the strict sense**; "proper to God" → "belonging to God alone" |
| virtue (46) | **power** ("by virtue of" stays) |
| wit / to wit (43) | **namely** |
| private man (43) | **kept** (a private person, gendered language stays) |
| creature(s) (42+25) | kept; "the King is the people's creature" stays (his barb: their making); "the creatures" (things made) → **created things** |
| governors (41), governor | kept |
| tutor(s), pupil(s) | **guardian(s)**, **ward(s)** (central terms) |
| formal (36), formally (115), formality | see central terms: school term kept in pairs; alone **as such**, **in its very nature**; "formal" = essential → **essential** |
| policy (30) | **government**, **civil government**, **statecraft** by sense (never today's "policy") |
| beside (28; = besides, = against) | **besides**; "beside the law" (outside it) → **outside the law** |
| execution (22) | kept (of the law, of justice); "execution" of a man stays |
| worth, worthier | kept |
| universal (21) | kept where read rightly; = complete → **complete** |
| catholic (19) | rules §3.7 |
| charity (19) | kept |
| confusion (18) | kept (disorder); = ruin → **ruin** |
| wanting (16), want (14) | **lacking**, **lack** (rules §3.12) |
| passion(s) (15) | **suffering(s)** (of Christ, the martyrs), **anger**, **feelings** by sense |
| security (13) | **safety**, **guarantee** where that is the sense (most); careless ease → **complacency** (Preface: "atheism and security" → **complacency**) |
| divinity (13) | **theology** (God's divinity stays) |
| dispose of (13) | kept where = control; = give away → **give away** |
| fancy (11), fancied | **imagine**, **imagined**, **notion** by sense |
| politicians (11) | **political writers** (never today's politicians) |
| propriety (11) | **property**, **ownership** |
| substance (11) | kept (essence; goods) |
| indifferent (10) | kept (rules §3.6) |
| approved (10), approbation | **approve**, **approval** (his "mere approbation" → "mere approval") |
| peculiar (10) | **special**, **belonging only to** |
| capable (10) | **able to receive**, **fit for** by sense |
| pretended (9) | **alleged**, **claimed** |
| strange (9) | kept where read rightly |
| distracted (8) | **divided**, **torn** (a kingdom distracted) |
| inconvenience(s) (8+2) | **harm(s)**, **absurdity**, **ill consequence(s)** by sense (in argument: "this inconvenience follows" → "this absurdity follows") |
| honesty, honest (8+6) | **decency**, **honorable**, **decent** by sense; = truthful stays |
| secured (7) | kept |
| qualification(s) | kept |
| considerable (7) | **worth considering** |
| prevent (7), preventing | **go before**, **anticipate**; = hinder stays |
| suddenly (7) | kept (or **hastily** where = rashly) |
| communicate (6), communication | **impart**, **share** |
| grievous (6) | kept |
| corn (6) | **grain** |
| expedient (6) | kept |
| scandal(s) (5+2) | **offense(s)**, **stumbling block** |
| stupid (5) | **senseless**, **numb** |
| correct (5) (= punish) | **punish**, **discipline** where it means that |
| apprehend (5), apprehended | **seize, arrest** (a person); **perceive, understand** (an idea) |
| several (5) | **separate**, **respective** |
| presume, presumed (14) | kept (the law's presumption) |
| credit (4) | **belief**, **reputation** by sense |
| relations (4) | kept |
| physic (4) | **medicine** |
| meat (4) | **food** |
| bad success (4) | **a bad outcome**, **failure** |
| in order to (4) (= with regard to) | **with regard to** where that is the sense |
| anon, presently (= at once) | **soon**, **at once** |
| profitable (4) | **beneficial**, **useful** |
| solemnity (3) | **ceremony** |
| conviction (3) | by sense (convicting, being convinced) |
| interest(s) (3+2) | **share**, **right**, **claim** |
| profession, professors | **profession of faith**, **professing Christians** |
| manners (3) | **conduct**, **customs** |
| offices (3) | **duties**, **functions** |
| exhibited (3) | **offered**, **presented** |
| monstrous, barbarous | kept |
| engage (2) | **bind** |
| forward (2) | **eager** |
| nearly (2) (= closely) | **closely** |
| answerable (2) | **corresponding**; = accountable → **accountable** |
| cry out of (2) | **cry out against**, **complain of** |
| protest (2) (= declare) | **declare** |
| quick (= living) | **living** |
| abroad | **out**, **widely**, **in other countries** by sense |
| affected (= sought) | **sought**, **aimed at** |
| obnoxious (5) | **liable**, **subject to** |
| censure (15) | **judgment**, **sentence**, **church discipline** by sense |
| pursue, pursued (12; Scots law) | **prosecute** where it is a court action; otherwise kept |
| dispone, disponed | **convey**, **made over** |
| divers (22), sundry (2) | **various**, **several** |
| plead, pleadeth (20) | **argue**, **claim** ("plead for" → "argue for") |
| evince (4) | **prove**, **show** |
| no ways, nowise | **in no way** |
| male-content | **malcontent** |
| nurse father, nursing father | **foster father** (Isa 49:23) |
| even (100) | rules §3.11: "even as" → "just as"; "even X" (= namely) → "that is, X"; today's "even" stays |
| yea (128), nay (13) | **yes, indeed** / **rather**; **no** |
| betwixt (85) | **between** |
| saith (481), hath (582), doth (275), -eth | **says**, **has**, **does**, -s |
| thou, thee, thy, ye (96) | you / your; plural **you⁺** (below) |
| excellenter, worthier, politick | **more excellent**, worthier, **political** (of the state) / **politic** (shrewd) by sense |
| and what not, what else | rules §2.5 |
| it's, 'tis | it is |
| withal, thereof, whereof, whereby, wherein | rules §2.2 |
| therefore, hence, then (at his conclusions) | **kept** (rules §3.10) |

Recurring words a drafter renders that are not here: list them in the reply with the rendering used; stage 3
settles one form.

## Stage 3 settlements (glossary gaps from the drafters, settled once, 2026-12-16)

The drafters' 404 gap rows (`work/lex-rex-modern/glossary-gaps.tsv`) were read term by term. Where the slices agreed
their rendering stands and is listed here; where they differed one rendering was chosen and applied by
`work/lex-rex-modern/lex-rex-coordinator-edits.py`.

| Classic | Modern | Note |
|---|---|---|
| while (Scots, = until) | **until** | Q31 ¶16 made "until" at stage 3; "while" = during stays |
| design, designed, designment | **designate**, **designated**, **designation** | all slices agree |
| nomothetic | **lawmaking** | Q14 ¶13 "legislative" made "lawmaking" |
| expone, exponeth, exponing | **expound** (Scripture, a law, a text); **interpret** where he means construing a deed or a mind (Q14) | |
| statist(s) | **statesman, statesmen**; New-Statists → **new political writers** | |
| compear, compeir; non-compearance | **appear**; **non-appearance** | |
| offend, offending (= strike) | **attack**, **attacking**; re-offend → **strike back**, **counterattack** | "offensive war" kept; offend = displease, sin against kept |
| buffet (noun / verb) | **blow** / **strike** | Q23 ¶24 made "struck" |
| improperly, impropriè | **loosely**, **in a loose sense** | Q21 ¶12, Q22 ¶6, Q23 ¶14 brought into line; "improper way of speaking" (Q26 ¶3) kept |
| Secret Council (Scotland's privy council), secret counsel | **the Secret Council** (a proper name, capital) | Q19 ¶22, Q21 ¶5 brought into line |
| nothing less than (= anything rather than) | **anything rather than** | |
| prelate's / the Prelate's | **the Modern follows the Classic's case** ("the prelate's logic" lowercase where he prints it so) | seven places put back to lowercase |
| Uzzah / Uzziah | **as the Classic prints it, place by place**, until stage 4 settles the name on the page | Q29, Q44 put back |
| Jehoash, Joash (the boy King, 2 Kgs 11) | **Joash** throughout | Q36, Q40 brought into line |
| Catholic (= universal, general) | **universal** ("universal King", "universal judges"); Catholic of Rome and "catholic church" kept (rules §3.7) | Q21 ¶5 brought into line |
| Major (mayor), L. Major | **mayor**, **Lord Mayor**; Major (of age) → **of full age**; the major (premise) kept | |
| Doct., D. | **Doctor**, **Dr.**; Doctor (the church office) → **teacher** | |
| divine(s) (= theologian) | **divines** kept (20 places); "court divines"; trencher-divines → **sponging divines** | three "theologians" made "divines" |
| distracted (= mad) | **out of his mind**, **mad**, **goes mad** | "deranged" (Q28, Q31) made "mad" |
| furious (= mad) | **mad**, **raving**; furious man → **madman** | |
| jealousy, jealous (= suspicion) | **suspicion(s)**, **suspicious** (mistrust where he pairs it) | |
| paction, pactional | **pact** or **agreement** (both plain, same sense; never "paction") | |
| impawn, oppignorate | **pledge** (entrust where he means a trust) | |
| cognosce | **examine**, **take cognizance of** | |
| decern | **decree**; "discerning" (Scots decern) → **sentencing** | |
| indict (a Parliament) / (war) | **call** / **declare** | |
| discharge (Scots, = forbid) | **forbid** (prohibit, bar from by sense); discharge a duty kept | |
| exigent, exigence | **emergency**; extreme need in self-defense → **extremity** | |
| magazine | **arsenal** | |
| feed, feeder (of the people) | **shepherd** | |
| politic (body, head) | **political**; "body politic" kept | |
| herile, despotical and herile | **a master's** | |
| rents (of the crown); dilapidate | **revenues**; **squander** | |
| denude | **strip** | |
| convent, convene (before a court) | **summon** | |
| calumny, calumniator | **slander**, **slanderer** | |
| consequence, consequent (logic) | **inference**; inconsequent → **a non sequitur** | |
| coaction | **coercion** | |
| cumulative / privative (power) | **shared / exclusive**; of prerogative (Q25 ¶52) **additive / depriving** | Q25 explained: there the point is adding to or taking from |
| negative voice | kept (the veto) | |
| the Tables | kept (the Covenanter committees) | |
| fancies | kept in Q42 as his refrain; elsewhere **notion** | |
| inconveniences | kept in Q41, where he mocks the word | |
| Except. / Obj. / Answ. / Arg., Argum. / Reas. | **Exception** / **Objection** / **Answer** / **Argument** / **Reason** | |

Rutherford's own square brackets (nine in the Classic: Q14, Q24, Q26 ×4, Q29, Q39, Q44) are not kept as square
brackets in the Modern, where square brackets are ours alone (rules §8.6, §8.7). He uses them to mark words quoted
or mentioned, so they become quotation marks (rules §1.4); a book title becomes an italic title (Q44 *Loyal
Convert*) and his English gloss on a Latin title goes in parentheses (Q24). The Classic keeps them.

Margin-only point numbers (rules §9.2) are set in the body: Q7 ¶10 *Argument* 7, Q19 ¶14 *Argument* 10, Q26 ¶51
*Argument* 6, Q42 ¶15 *Reason* 2; the margin notes stay. Q14 ¶10 already names it in the body ("our second
argument").

## Stage 5 false-friend settlements (2026-12-16)

From the stage 5 false-friend check (`work/lex-rex-modern/stage5/ff/`: 919 hits classified, 99 decided, 64 changed by
`work/lex-rex-modern/stage5-edits.py`). New renderings, or senses the tables above did not name:

| Word | Rendering |
|---|---|
| divinity (of an office, a judge) | **divine authority** (Q7); = theology stays as above |
| corporation(s) (a body of people) | **incorporated body**, **body** (Q2, Q14, Q15); Scots burghs beside shires and counties → **chartered towns** (Q19) |
| mischief(s) | **evils** |
| indefinitely (of Kings, unnamed) | **in general**, **in general terms** |
| positively (by human enactment) | **by positive law**, **by positive command**, **by positive enactment** |
| resolve into, resolved into | **be reduced to**, **be traced back to** |
| motion (one's own motion) | **initiative** |
| closet (of the heart) | **private chamber** |
| by consequence | **by inference** |
| communicate (by birth) | **impart** (as the lexicon) |
| virtue (royal virtue) | **power** (as above; moral virtue stays) |
| capable of law / of injury | **subjects of law**, **suffer injury** (Q12); capable of royalty → **able to receive** |
| appropriated to | **belonging to … alone** |
| approved authors | **recognized authors** |
| efficiency (a cause's) | **causal power** |
| in his kind | **in his own sphere** |
| wit (the Prelate's) | **intelligence** |
| give in (defenses) | **present** |
| may not (= cannot; = need not) | **cannot**, **need not** where "may not" would read as forbidding; "may not" = must not stays |
| suffering (= tolerating) | **tolerating** (Q4 ¶9) |
| Catholic (= universal) | **universal** (Q18, Q42), as the stage 3 settlement |
| self-conviction | **kept** in "the Canterburian Self-Conviction" (Baillie's book title) |

## you and you⁺

Every plural you / your / yours / yourselves is marked `you#super[+]` (rules §4.2), inside quotations too (§4.5).
Rutherford argues in the third person, with "we" for his side; the plurals are in Scripture (1 Sam 8:11-18 and
12:25 to the people; Deut 1:16-17 and 2 Chr 19:6-7 to the judges; Ps 82:6-7; Rom 13:6), where he turns on the
royalists or the prelates as a group ("you royalists", "you prelates"), and in the Prelate's address to "you"
Puritans. His "you" to the Prelate alone ("Your father P. Prelate") is singular: plain. A general "you" (= anyone)
is plain. Deut 17 and Rom 13:3-4 are singular ("thou"): plain.
