# A Day of Sacred Rest: Modern English glossary

Binding renderings for the Modern English edition of Owen's *Exercitations concerning the Name, Original, Nature,
Use and Continuance of a Day of Sacred Rest* (1671; Classic from EEBO-TCP A53694, in `chapters/typ`). The general
rules are `MODERN-ENGLISH-RULES.md`. It starts from Owen's earlier Modern glossaries (`../the-mortification-of-sin`,
`../indwelling-sin`, `../of-temptation`, `../the-death-of-death`, `source/modern-glossary.md`: their false-friend
tables bind here where Owen uses a word in the same sense) and keeps the Sabbath vocabulary of the series' other
Modern editions (Gouge, *The Sabbath's Sanctification*; Bunyan, *The Seventh-Day Sabbath*). Choices marked
**(editor?)** are recommendations waiting on the editor; draft with them meanwhile. A change here is the editor's.

## Layout kept exactly

- **Paragraph for paragraph**, the same blank-line blocks in the same order.
- **"§. N"** opens most paragraphs (Owen's section numbers): keep it exactly (`§. 12`, with its point mark after it
  if any: `§. 29 (2.)`). Points `1.` / `(1.)` / `\[1.\]` / `First,` / `Secondly,` stay as in the Classic.
- **The printed arguments** under each Exercitation title (`#block(inset: (x: 1em))[ … #text(size: 0.9em)[(1) …]]`):
  layout lines copied exactly; their numbers `(1)`…`(58)` kept; their words modernized like the text, italics on
  the matching words, Greek and Hebrew as printed, Fathers' names modernized (below).
- **The epigraph** of Exercitation I (Heb 4:9 in Greek): the block copied; `HEBR. Chapter 4. Ver. IX.` →
  `HEBREWS 4:9`; the Greek kept, followed in the same `#text` line's block by the bracketed translation
  `\[There remains, then, a Sabbath-keeping for the people of God.\]` (Owen gives none there).
- `#pad(left: 2.0em)[#par(…)[ … ]]` and `#pad(left: 4.0em)…` (inset points, Exercitations III-VI) copied exactly;
  only the words inside change.
- **No footnotes**: the book has none (the TCP keys no margin notes; references are in the text). Rules §9.1-9.2
  have nothing to move. Every Scripture reference stays where it is, **in the Classic's form** (including
  "Chapter 35:2", "Chap. 4. 9.", "v. 13": check.py compares them).
- **Labels:** `#emph[An.]` (Owen's answer to an opponent, Exercitation II) → `#emph[Answer.]`. No Obj./Answ. labels
  occur.
- **Quotations set in italics** (the 1671 print's way): Scripture and other people's words quoted in English
  become roman inside curly quotation marks (rules §1.4), as in the Modern *Indwelling Sin*. **Owen's own
  italics of emphasis stay italic**, and so do his italic statements of a point or direction (Exercitation VI:
  "#emph[The first day of the week, or the Lord's day, is to be set apart …]"), titles of books and citation
  abbreviations (`#emph[Selden, de Jur. Gen. apud Heb. lib.] 3. #emph[cap.] 12`), and Latin.

## Terms kept (Owen's register; never traded for a vaguer word)

the Sabbath, the Sabbath day, the seventh day, **the seventh day precisely**, **one day in seven** (the book's
central distinction: never blur one into the other), the first day of the week, **the Lord's day** (below), the
Christian Sabbath, a day of sacred rest, a holy rest, the fourth commandment, the Decalogue, the moral law,
**moral / positive** (law, command, duty; Owen defines "positive laws" himself, III §2: no gloss), moral-positive,
**the law of nature**, **the light of nature**, **the law of creation**, the law of institution(s), **institution,
instituted, institutions** (God's appointing; ordinances), ordinance(s), the covenant of works, the covenant of
grace, the old covenant / new covenant, **administration** (of the covenant), dispensation, ministration (2 Cor 3),
the state of innocence (for "innocency"), the new creation, ceremonial, judicial, type, shadow, substance, rest,
God's rest, cessation, sanctify / sanctified / sanctification, hallow (where Owen writes it outside Gen 2:3 /
Exod 20:11), bless, worship (public, private, solemn), the means of grace, frame (of mind, spirit), principle,
efficacy, effectual / effectually, virtual(ly) in its old sense (rules §3.5), the Apostle / our Apostle (the writer
of Hebrews, whom Owen takes for Paul; case as the Classic), the Jews, the Gentiles, the heathen, the rabbis,
Talmud, Gemara, Targum, Sabbatarians, Ebionites.
Gendered language stays (man, men, he, brethren).

## Sabbath vocabulary, settled for this book

| Classic | Modern English | Why |
|---|---|---|
| the Lord's Day (42), Lord's Day Sabbath | **the Lord's day**, the Lord's day Sabbath | as Rev 1:10 BSB and the Gouge and Bunyan Moderns; headings in title case keep "Lord's Day" ("The Fifth Exercitation: Of the Lord's Day") |
| Sabbatism (10), the editor 2026-12-09 (card #258, option 1) | **Sabbath-keeping** | Owen's own second rendering of σαββατισμός (V: "There remains a Sabbath-keeping for the people of God"); his argument rests on the word being other than "rest" (κατάπαυσις): "a Sabbath-keeping, or one day in seven" |
| Sabbatical rest (49), the editor 2026-12-09 (card #258, option 1) | **Sabbath rest** | "sabbatical" now reads as a sabbatical leave; Owen means a rest of the Sabbath kind |
| Sabbatize, Sabbatizing (5) | keep the Sabbath (with the Jews); Sabbath-keeping | |
| כי בו שבת, "because he sabbatized thereon" (III) | "because on it he kept Sabbath himself" | Owen's rendering, kept as his, in modern words: the day takes its name from God's resting |
| Sabbath-day | Sabbath day | |
| hebdomadal revolution / cycle / period / rest | weekly cycle / weekly cycle / weekly period / weekly rest | |
| septenary (a septenary sacred rest; the septenary number) | a sacred rest one day in seven; the number seven | by sense |
| judaical, Judaical (Sabbath, oeconomy, feasts, church) | Jewish | heading: "The Fourth Exercitation: Of the Jewish Sabbath" |
| Mosaical | Mosaic | |
| the Mosaical Paedagogy / pedagogy, Pedagogical state | the tutelage of the law of Moses / the Mosaic tutelage, state of tutelage | Gal 3:24's tutor; "pedagogy" now means teaching method |
| oeconomy (the judaical oeconomy; the oeconomy of that church) | dispensation (the Jewish dispensation); order (of that church) | "economy" now means money; Owen uses "dispensation" himself |
| the original (noun: of the Sabbath) | the origin | heading: "The Second Exercitation: Of the Origin of the Sabbath"; "original" as adjective stays (the original Sabbath, original sin) |
| servile work, servile labor | servile work, servile labor (kept) | the law's term (Lev 23, KJV) Owen builds on; "servile frame of spirit" (bondage) kept too |
| solemn (worship, assemblies, service) | kept | still the liturgical word for appointed public worship |
| solemnity, solemnities | formal ceremony, public celebration | by sense |
| the Jewish Masters, their Masters, the Rabbins | the Jewish rabbis, their rabbis, the rabbis | |
| exercitation (the divisions) | **kept** in headings and title | Owen's name for his learned discourses (the work's title); readers navigate by it |

Book title, for stage 8: *A Day of Sacred Rest: Exercitations concerning the Name, Origin, Nature, Use, and
Continuance of a Day of Sacred Rest* (the Modern changes only "Original" → "Origin").

## The key verses (BSB, adjusted only where Owen leans on the word)

Owen often translates a Hebrew or Greek text himself, word by word, because his point is the word (Gen 2:15 לעבדה
"to work"; Eccl 7:29 חשבנות "many computations"; Heb 4:9 "a Sabbatism"). **His own renderings stay his**, in modern
grammar, never replaced by the BSB. What he quotes as English Scripture becomes the BSB, adjusted as below; quote
only what he quotes; no "…" inside a quotation (rules §5.7). Read his next sentences before keeping a BSB word.

- **Gen 2:2-3** (BSB; "sanctified" is the BSB's own word): "And by the seventh day God had finished the work He had
  been doing; so on that day He rested from all His work. Then God blessed the seventh day and sanctified it,
  because on that day He rested from all the work of creation that He had accomplished." Owen's short form "God
  blessed and sanctified the seventh day" is his paraphrase, kept.
- **Exod 20:8**: "Remember the Sabbath day to keep it holy" (Owen leans on "Remember" and "the Sabbath day"; as the
  Bunyan Modern).
- **Exod 20:9-10**: BSB, but "**the seventh day is the Sabbath of the #smallcaps[Lord] your God**" (Owen argues
  from "the seventh day" and "the Sabbath"; as the Gouge Modern), "**within your gates**", "cattle" where he speaks
  of beasts at rest.
- **Exod 20:11**: "For in six days the #smallcaps[Lord] made the heavens and the earth and the sea and all that is
  in them, but on the seventh day He rested. Therefore the #smallcaps[Lord] blessed **the Sabbath day and
  sanctified it**." (BSB "set it apart as holy" loses the verb Owen pairs with Gen 2:3, and his "formal reason"
  rests on "the Sabbath day", not "the seventh day".)
- **Exod 16:23, 29**: BSB ("a day of complete rest, a holy Sabbath to the #smallcaps[Lord]"; "the #smallcaps[Lord]
  has given you⁺ the Sabbath"); where Owen discusses שבתון / שבת קדש word by word, his renderings stay. His "We
  render שבתון by rest" speaks of the English translators: "Our translators render".
- **Heb 4:3-4**: "Now we who have believed **enter into rest**. As for the others, it is just as God has said: 'So I
  swore on oath in My anger, "They shall never enter My rest."' And yet His works were finished **from the
  foundation of the world**. For somewhere He has spoken about the seventh day in this manner: 'And on the seventh
  day God rested from all His works.'" (Owen glosses ἀπὸ καταβολῆς κόσμου so, V §16, and speaks of "rest
  absolutely", V §17.) Heb 4:5-8, 11: BSB ("Joshua" in v. 8; "Today, if you⁺ hear His voice, do not
  harden your⁺ hearts").
- **Heb 4:9** (every time, the epigraph's bracket included): "There remains, then, **a Sabbath-keeping** for the
  people of God." (Owen's own rendering; see Sabbatism.)
- **Heb 4:10**: "For **he who has entered into his rest has himself also ceased from his works, as God did
  from His own**." (Owen reads "he" as Christ, V §§19-23: the BSB's "whoever enters God's rest" would undo his
  argument; "from His own" carries his ἴδια argument. Lowercase "he/his", as ambiguous as the Greek he argues
  from; "ceased", his refrain.) Heb 4:6 keeps "**unbelief**" (BSB "disobedience").
- **Col 2:16-17**: "Therefore let no one judge you⁺ by what you⁺ eat or drink, or **with regard to a holy day**, a
  New Moon, or **Sabbaths**. These are a shadow of the things to come, but the body belongs to Christ." (Owen leans
  on "holy day" and the plural σαββάτων; his own glosses "(any part of it, or regard to it)" and "(ἢ σαββάτων) or of
  the Sabbaths, or Sabbath days" stay his. IV §13 quotes the closing words: "Col 2:16, “or Sabbaths.”")
- **Rev 1:10**: "On the Lord's day I was in the Spirit" (BSB).
- **Eccl 7:29** (I §1, and its refrain "inventions" through §§1-2): "God made **man** upright, but they have sought
  out many **inventions**." (BSB "men … schemes"; Owen leans on "inventions" again and again.) His Hebrew חשבנות
  "many computations" is his own rendering, kept.
- **John 13:17** (VI §1): "If you⁺ know these things, **happy are you⁺** if you⁺ do them." (Owen: "happy are they
  in whose hearts they are always abiding.")
- **Isa 58:13**: BSB, "call the Sabbath a delight, and the #smallcaps[Lord]'s holy day honorable", "seeking your own
  pleasure"; Owen's turned form ("that we should call the Sabbath our delight …") is his paraphrase in modern words.
- **Ps 118:24**: BSB, "This is the day that the #smallcaps[Lord] has made; we will rejoice and be glad in it."
- **Ps 132:14**: "This is **My rest** forever; here I will dwell" (Owen's point is God's rest).
- **Ps 92 title**: "A Psalm. A song for the Sabbath day."
- **Gen 2:15**: BSB for a quotation; where Owen gives לעבדה ולשמרה with "to work" / "to labor … preserve it",
  those are his.
- **Matt 24:20**: Owen paraphrases ("praying that their flight should not be on the Sabbath day"): his words, modern.
- **Acts 20:7, 1 Cor 16:2**: BSB ("On the first day of the week"; "On the first day of every week").
- **Exod 31:13-17, Ezek 20:12, Neh 9:14, Deut 5:15, Lev 23:32**: BSB, keeping "sign" and "sanctifies" (both BSB).
- **Mark 2:27-28** is not quoted in this book; "Lord of the Sabbath" (Matt 12:8) is BSB as it stands.

- **Gen 18:19** (II, VI): "he will command his children and his household after him to keep the way of the
  #smallcaps[Lord] **by doing justice and judgment**" (Owen pairs "judgment" with the statute and judgment of Exod
  15:25 and reads "all ordinances" in it); a shorter quotation ends where his does. Where Owen cites it as God's
  commendation (VI §16): "“I know Abraham,” he says, “that he will command …”" (not the BSB's "I have chosen him,
  so that").
- **Gen 2:1-3** where Owen quotes the English verse and argues from "finished on the seventh day" (II ¶13): "Thus
  the heavens and the earth were finished, and all the host of them. And on the seventh day God finished the work He
  had made, and He rested on the seventh day …" (not the BSB's "by the seventh day"; do not "correct" it back).
  **II ¶21's second quotation is Owen's own rendering** (his pluperfect, argued in §7), kept his, his lowercase
  pronouns: "And the heavens and the earth and all the host of them were finished; and God had finished on the
  seventh day all his work that he had made; and he rested on the seventh day from all his work that he had made;
  and God blessed the seventh day and sanctified it, because on it God rested from all his work that he had created
  and made." Everywhere else Gen 2:3 is the BSB form above ("Then God blessed …" where the verse is quoted alone;
  "And" + "God blessed …" where Owen joins it to v. 2, II ¶13); his Hebrew of 2:3a, "And God blessed the seventh
  day and sanctified it" (I ¶59, the bracket at II ¶18).
- **Kept off the BSB because Owen leans on the word** (stage 5): Exod 31:13-16 "throughout your⁺/their generations",
  "a perpetual covenant" (IV argues from both); Eph 4:23-24 "new self" (BSB; Owen builds on "new creatures", not the
  person, so rules §5.2 does not call for "new man"); 1 Thess 2:15 "contrary to all men"; Gen 29:27 "fulfill her
  week"; Prov 16:4 "for Himself"; Heb 5:9 "author"; Gal 4:24 "bondage"; 2 Cor 3:17 "liberty"; Rom 8:15 "Spirit of
  adoption"; Exod 23:13 "mention". Mal 1:13 "Look, what a weariness it is!" one way.
- **Isa 53:11** (III, V): "the fruit of the travail of his soul, and was satisfied" (tense as Owen's sentence; Owen
  leans on "travail" and "satisfied": Christ's work and rest).

## Settled at the join (stage 3, 2026-12-09)

Gentilism, heathenism → **paganism**; arbitrary (God's appointing) → **sovereign** (sovereign institutions, sovereign
revelation, sovereignly appointed; "arbitrary" kept for men's choices and conventions, "discretionary" in II §2 for a
custom men began); Tully → **Cicero**; **superadded / superaddition kept** (Owen's term for what positive law adds to
moral); Belgic → **Dutch**; complacency (God's) → **delight**; **gospel lowercase** throughout (as the Indwelling Sin
Modern; "gospel church", "gospel worship"); Palestina → Palestine; Colosse → Colossae (BSB); Sabbatism →
Sabbath-keeping, Sabbatical rest → Sabbath rest (card #258 option 1).

LORD → `#smallcaps[Lord]`; Holy Ghost → Holy Spirit; God's pronouns in BSB quotations capitalized as the BSB does,
in Owen's prose as the Classic has them.

## Greek, Hebrew, Latin, rabbinic and patristic quotation

About 120 Greek runs and 100 Hebrew runs (names of the day, Josephus, Philo, the Fathers, Kimchi and the Talmud),
and some 1,000-1,500 words of Latin (Latin poets on the Sabbath in I; long quotations from Owen's opponent
Heddigerus, and from Gomarus, Rivet, Selden, in II-III; Augustine in VI).

- **Every Greek, Hebrew and Latin word is copied exactly as in `chapters/typ`**, accents, points and punctuation
  included. (49 Greek/Hebrew printer's errors are provisional on card #254; whatever the editor answers is applied
  to both editions later. Do not correct them yourself.)
- **Where Owen translates or explains it** (before or after, or the sentence says what it means: "יום השביעי, the
  seventh day"; "Multa quibusdam sunt noxia … Things not evil, yes, good in themselves, may be hurtful to others"),
  **nothing is added**; his rendering is modernized as his own words.
- **Where he leaves it untranslated**, add our translation in square brackets straight after it, escaped:
  `\[…\]`, roman (rules §8.6). One bracket per italic Latin run (after the run's closing `]`, before any reference
  that follows it); a long run of several sentences may take one bracket per sentence. Latin verse (Horace,
  Juvenal, Persius): one bracket after the lines. Translate the Latin faithfully; where the Latin quotes Scripture,
  the bracket follows the BSB as far as the Latin allows; **"Jehovah" inside Latin stays, and the bracket says
  "Yahweh"** (rules §7b).
- **Not translated:** titles of books and citation abbreviations (*de Jur. Gen. apud Heb. lib.* 3. *cap.* 12;
  *Tit. Sab.*; *Con. Faust. Man.*), names of the days that the sentence explains (*Feria prima*, *Dies Dominica*),
  and a single Greek or Hebrew word the sentence glosses.
- Rabbinic and patristic quotations Owen gives in English (Kimchi: "They interpreted it of the world to come …")
  are quotations: roman in quotation marks, his English modernized.

## Names

Austin → Augustine; Hierom → Jerome; Justine martyr → Justin Martyr; Philastrius kept (the usual form); the Rhemists → the
Rheims translators; Alcoran → the Qur'an (*Azoar.* 3 → sura 3); Sion → Zion. Other names as the Classic (Selden,
Heddigerus, Gomarus, Rivet, Polydore Virgil, Cornelius à Lapide, Maimonides, Kimchi, Philo, Josephus, Suetonius,
Horace, Juvenal, Saturn).

## False friends and old words (replaced in the text, never glossed)

The rules §3.6 table and Owen's earlier glossaries apply. This book's, by sense:

| Owen | Modern English |
|---|---|
| peculiar, peculiarly (85) | special, particular, belonging only to, distinctive; specially |
| especial, especially (old sense) | special, particular; especially |
| mere, merely (pure, sole: "depend merely and solely on the will of God") | purely, solely, simply (where "mere" = only, it stays: "a mere description of the day") |
| plead, pleaded, pleas (argue) | argue, urge, claim; arguments |
| pretend, pretended, pretense (claim) | claim, claimed, claim / pretext |
| evince, evinced | prove, show, proved |
| determine, determined (fix: "limited and determined to the first day") | fix, fixed; "indetermined" → not fixed; determine = decide stays |
| sundry | various, several, a number of |
| several (separate) | separate, respective |
| discover, discovery (show) | reveal, show; insight, disclosure |
| apprehension(s) (opinion) | view(s), understanding |
| improve, improvement (use) | use, make use of, exercise; use |
| interest (share: "its interest in the Decalogue") | place, share (interests = self-interest stays) |
| conversation (with the Romans; of the Jews) | dealings; conduct |
| virtue (power) | power ("by virtue of" stays) |
| still (always) | always ("still in force" stays) |
| Catholic (universal: "its observation Catholic", "a Catholic moral command", "Catholic observation") | universal (Catholic only for Rome, rules §3.7) |
| typical (of a type) | typological, a type, figurative |
| entertain, entertainment (opinions; reception) | hold; reception |
| engage(d) into (opinions); engage (oblige) | take up; bind |
| jealous over (ourselves) | watchful over |
| admire | wonder at |
| fond (opinion) | foolish |
| curious | overcurious, elaborate |
| obnoxious to | subject to, liable to |
| occasions (lawful occasions = business) | affairs, business |
| distempered (persons) | unwell |
| acceptation | acceptance |
| disquisition | inquiry |
| cognate to | bound up with, akin to |
| nextly | next |
| unprejudicated | unprejudiced |
| immix (themselves) | mix themselves in |
| withal | with it, also |
| woful | sad, bitter |
| respect unto (regard) | regard to |
| unto, whereunto, whereby, wherein, hereof, thereon | to, to which, by which, in which, of this, on it (rules §2.2) |
| yea | yes, indeed, even (rules §3.11 for "even") |
| the state of innocency | the state of innocence |
| Holy Ghost | Holy Spirit |
| quick (living) | living |
| prevent (go before) | go before |
| let (hinder) | hinder |
| meat (food: Col 2:16 is BSB) | food |
| professors, profession | professing Christians, profession of faith |
| convince (prove to someone by argument) | convince stays (Owen argues); convict only of sin |
| the creature(s) | created things, creatures, by sense |
| scrupulosities | scruples |
| divers | various |
| immediately (without means between: "spoken immediately by God") | directly ("immediately" in time stays) |
| mediately or immediately | indirectly or directly |
| indefinitely (time in general, no fixed portion) | in general |
| by consequence | by implication |
| at large (argued, shown) | at length |
| insist(ed) on (where "demand" would be read) | urge(d), stress(ed), dwell(t) on, rely on, in question, by sense ("insist on" = dwell on kept where it reads rightly) |
| resolve(d) into | trace(d) back to, rest(s) on, come(s) down to |
| estate (condition) | state, condition |
| manners (morals) | conduct |
| legal (of the Mosaic law: "legal and evangelical institutions", "the legal administration") | Mosaic ("legal duty / fear / spirit / obedience" stay) |
| reflections (on persons) | censures |
| approve themselves (in transgressions) | approve of themselves |
| observation (the keeping of a day, a law, a feast) | observance ("observation" kept where Owen means noticing or a remark: of the planets, of the course of the world, "the observation about prefixing ה") |
| primitive (end, institution) | original |
| indulged (left alone in their opinions) | tolerated |
| disappointed (a design) | thwarted |
| proper (own: "its proper end") | own, particular (stays where it reads rightly) |
| confusion (shame, Phil 3:19) | shame |
| immediate (divine institution, authority, direction, communion) | direct ("immediate end, cause, object" stay) |
| church-state, Gospel-church-state | church state, gospel church state (one form) |
| new creature (the regenerate, V) | new creature (kept; "new creation" is the work Christ rests from) |
| spirits (vital: "a supply of spirits") | vigor |
| Topical arguments (from the general heads) | general arguments |
| dreadful (Sinai) | fearful |

## you and you⁺

Every plural you / your / yours / yourselves is marked `you#super[+]` (rules §4.2), in quotations too (§4.5).
Owen writes in the first person plural ("we", "our") and seldom addresses readers; To the Reader speaks to the
single reader ("whose name thou bearest"): plain "you". The plurals are mostly in Scripture (Col 2:16, John 13:17,
Exod 16:29, Heb 4:7, Lev 23:32 "your Sabbath") and in quoted speech to the Jews. A general "you" (= anyone) is plain.

## Yahweh

"Jehovah" occurs once, inside Heddigerus's Latin (II §18): the Latin stays as printed; its bracketed translation
says "Yahweh" (rules §7b). No other divine name needs it.

## From the Classic-suspect check (2026-12-09)

The Classic's corrections against the 1671 page images (work/day-of-sacred-rest-modern/stage4/verdicts.tsv)
carried into the Modern: the seventh month (Lev 23:24), Matt 12:1, Heb 4:3-4, the sixth day, "possessed
without robbery", the Latin and names as the page has them (Syncellus, Autolycum, Anthemius, Manasseh ben
Israel, …). Owen's own slips said as he means them: "the cardinal number for the ordinal" (I §11), Woden,
Apion. Kept: Phaedo (Owen's memory, the passage is Phaedrus 263a), Col 2:16 "or Sabbaths" (his plural),
Ps 16:7, Hegesippus "4. 21".
