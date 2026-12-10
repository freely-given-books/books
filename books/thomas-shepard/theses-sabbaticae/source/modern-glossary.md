# Theses Sabbaticae: Modern English glossary

Binding renderings for the Modern English edition of Thomas Shepard's *Theses Sabbaticae. Or, The Doctrine of the
Sabbath* (London 1650, first printed 1649; Classic from EEBO-TCP A59693, in `chapters/typ`). The general rules are
`MODERN-ENGLISH-RULES.md`. This is the fourth book of the Sabbath series and keeps its shared vocabulary: Owen, *A Day
of Sacred Rest* (`../../john-owen/a-day-of-sacred-rest/source/modern-glossary.md`, branch
`day-of-sacred-rest-modern`), Gouge, *The Sabbath's Sanctification*, and Bunyan, *The Seventh-Day Sabbath*; where
Shepard uses a word in the same sense as Owen, Owen's false-friend table binds here too. Choices marked **FOR THE
EDITOR** shape the whole book and were not settled by an earlier Sabbath glossary: draft with the recommendation
meanwhile. A change here is the editor's.

## Layout kept exactly

- **Paragraph for paragraph**, the same blank-line blocks in the same order.
- **The book's shape:** the Preface of the Author to the Reader (`preface.typ`), then four Parts, each a file with
  its `==` title and its theses as `=== #emph[Thesis] N.` headings (Part I 207, II 44, III 102, IV 20). Keep every
  thesis heading **exactly** (`=== #emph[Thesis] 117.`): "Thesis" is still an English word and the numbers are
  Shepard's. Part titles: "The Morality of the Sabbath" (see FOR THE EDITOR 1), "The Change of the Sabbath", "The
  Beginning of the Sabbath", "The Sanctification of the Sabbath", "The Preface of the Author to the Reader" (stays).
- **Part I's printed argument** (the two paragraphs under its title, "Wherein the chief arguments used by Gomarus …")
  is text: modernized like the rest, italics on the matching words.
- **Numbered points** at a paragraph's start stay exactly as the Classic has them: `1\.`, `2\.`, `First,`
  `Secondly,`, `#emph[1.]` (preface). **List items** `- 1\. …` keep their dash, number and line (Part I Theses 14, 38,
  48, 118, 119; Part II Theses 34, 37; the preface); a two-in-one item (`- 1\. Without … - Or 2. Without …`) stays as one line.
- **Inset points** (Part I Theses 108 and 117): `#pad(left: 2.0em)[#par(first-line-indent: (amount: 12pt, all:
  true))[ … ]]` and the one bare `#par(first-line-indent: …)[ … ]` copied exactly; only the words inside change, and
  the closing `]]` / `]` stays.
- **Footnotes** (127: Part I 104, II 14, III 9; none in the preface or Part IV) are the 1650 margin notes: mostly
  citations of his opponents and authorities in Latin abbreviation (`Prim. #emph[part.] 2. #emph[cap.] 6. #emph[S.]
  24.`, `#emph[Field] of the Church, #emph[chap.] 2.`), some Scripture references, a few Latin sentences or English
  remarks. Keep every footnote, its text as in the Classic except that English words are modernized and a Latin
  sentence gets its bracket (below). **Each footnote marker moves to the end of the sentence or quotation it belongs
  to** (rules §9.1); many Classic notes stand at a paragraph's head (`#footnote[Prim. …] Master Primrose …`): the
  marker goes to the end of that first sentence. No margin point carries a number of the outline (rules §9.2 has
  nothing to bring in), but report any you meet.
- **No Obj./Answ. labels**: Shepard states an opponent's argument in italics, often with "(say some)", "saith he",
  "If any say", and answers in the next sentence or thesis. Keep that shape (see Quotations).
- **"i." / "i. e." / "viz."**: "that is" (after a Latin term he renders: `#emph[Primariò; i.] Primarily` →
  `#emph[Primariò,] that is, primarily`), "namely" for viz. where it introduces a list or a restatement; "to wit" →
  "namely". "etc." stays.
- **"(saith one)", "(say some)"** → "(says one)", "(some say)"; keep the parenthesis where it stands.
- **Hyphenated compounds** → today's spelling: Sabbath-day → Sabbath day, week-day → weekday, Sabbath-services →
  Sabbath services, free-grace → free grace (keep the italics if the Classic has them), Lord's-day → Lord's day.

## Terms kept (Shepard's register; never traded for a vaguer word)

the Sabbath, the Sabbath day, the seventh day, **a seventh part of time** / **a seventh part of weekly time**
(Shepard's own central phrase: never "one-seventh of the time"), **one day in seven**, **a seventh day** vs **the
seventh day** (his distinction between a day in seven and Saturday in particular: never blur the article), the first
day of the week, **the Lord's day** (below), the Christian Sabbath, the Jewish Sabbath, holy rest, the fourth
commandment, the Decalogue, the moral law, the law of nature, the light of nature, **moral / ceremonial / judicial**
(Part I's division of the law), **moral, morally; primarily / secondarily moral; naturally moral; positive** (a law
resting on God's command), **institution, instituted** (God's appointing), ordinance(s), worship, sanctify,
sanctification, the covenant of works, the covenant of grace, evangelical, **legal** (of the law as a covenant:
"legal covenant", "a legal Christian", "legal keeping": the term of the Antinomian debate, kept), the law and the
gospel, justification, free grace, faith, evidence (of a good estate: kept; "estate" → state), rule of life, type,
typical → typological, shadow, substance, rest, the new creation, the work of redemption, **morning midnight** and
**evening** (Part III's two beginnings of the day: his terms), **natural day** (the full day of twenty-four hours:
kept), the primitive churches → the early churches, the Antinomians, the Familists, papists, Ebionites, the Fathers,
the schoolmen. Gendered language stays (man, men, he, brethren).

## Sabbath vocabulary (shared with the series)

| Classic | Modern English | Why |
|---|---|---|
| the Lord's Day / Lord's day (45) | **the Lord's day** | as Owen, Gouge, Bunyan Moderns and Rev 1:10 as quoted there |
| Sabbatism (4) | **Sabbath-keeping** | card #258 option 1 (Owen) |
| Sabbatical (rest) (2) | **Sabbath rest** | card #258 option 1 |
| Sabbatize (1) | keep the Sabbath | as Owen |
| Sabbath-day | Sabbath day | |
| judaical / Mosaical (if met) | Jewish / Mosaic | as Owen |
| the original (noun) of the Sabbath | the origin | as Owen; "original" adjective stays |
| solemn (worship, assemblies) | kept; solemnity → formal ceremony, public celebration | as Owen |
| servile work | kept | the law's term |
| the Jewish Rabbins / Masters | the rabbis | as Owen |
| gospel, Gospel (184) | **gospel**, lowercase throughout | as the Owen Moderns ("the gospel church", "gospel worship") |

## FOR THE EDITOR

1. **"morality" (100×; Part I's title "The Morality of the Sabbath"; "the morality of the fourth commandment").**
   Shepard means the Sabbath's being moral law, binding on all men in all ages, against its being ceremonial. Today
   "morality" first reads as ethics or right conduct. Options: (1) keep **morality** everywhere, the title included:
   it is the name of the question in Reformed writing to this day ("the morality of the Sabbath"), the Preface and
   Part I's opening theses explain it, and the Part title keeps its shape; (2) **moral nature** in the text and
   "The Moral Nature of the Sabbath" as Part I's title ("the moral nature of the fourth commandment"); (3) "moral
   nature" in the text, "Morality" kept in the title. **Recommendation: (1), keep "morality".** It is Shepard's
   technical term (rules §3.3), its sense is given by the book itself, and a reader who learns it here meets it in
   every Sabbath book. Draft with (1).
2. **"artificial day" (23×, Part III) and its partner "natural day" (20×).** Shepard's own gloss: "the artificial
   day, or the daylight", the hours of light, against the natural day of twenty-four hours; Brabourne's argument
   that "day" in Scripture means only the artificial day is the matter of several theses. "Artificial" now reads as
   fake. Options: (1) **"the daylight day"** everywhere, "natural day" kept; (2) keep "artificial day" as his term
   (his own gloss stays where he gives it; no gloss of ours); (3) "the day of daylight". **Recommendation: (1), "the
   daylight day"**: a false friend is replaced, not glossed (rules §3.6), and the pair "the daylight day / the
   natural day" keeps his distinction plain. His own gloss "or the daylight" then reads "the daylight day, or the
   time of light" (his second word kept). Draft with (1).
3. **The Modern's title (stage 8).** The Classic is "Theses Sabbaticae". Options: (1) "Theses Sabbaticae: The
   Doctrine of the Sabbath" (the print's own English subtitle, so an English reader sees what the book is); (2)
   "Theses Sabbaticae" as the Classic; (3) "The Doctrine of the Sabbath" alone. **Recommendation: (1).** Not needed
   for drafting.

## The key verses (BSB, adjusted only where Shepard leans on the word)

The 1650 print sets Scripture in italics; the Modern quotes it in roman in quotation marks (rules §1.4). Quote only
what he quotes; his paraphrases stay his, in modern words; no "…" inside a quotation (rules §5.7). Before keeping a
BSB word, read his next sentences (rules §7.9).

- **Exod 20:8**: "Remember the Sabbath day to keep it holy" (his "Remember" argument, 33×: the word stays; as the
  Owen and Bunyan Moderns).
- **Exod 20:9-10**: BSB, but "**the seventh day is the Sabbath of the #smallcaps[Lord] your God**" (as Owen,
  Gouge), "**within your gates**", "cattle" where he speaks of beasts at rest.
- **Exod 20:11**: "For in six days the #smallcaps[Lord] made the heavens and the earth and the sea and all that is
  in them, but on the seventh day He rested. Therefore the #smallcaps[Lord] blessed **the Sabbath day and sanctified
  it**." (as Owen: Shepard argues that God blessed "the Sabbath day", not only "the seventh day").
- **Gen 2:2-3** (BSB; "sanctified" is the BSB's word): "And by the seventh day God had finished the work He had been
  doing; so on that day He rested from all His work. Then God blessed the seventh day and sanctified it, because on
  that day He rested from all the work of creation that He had accomplished." His short "God blessed and sanctified
  the seventh day" is his paraphrase, kept.
- **Gen 1:5** (Part III, the evening first): "And there was evening, and there was morning—the first day." Where he
  quotes the older order of words to argue it ("the evening and the morning were the first day"), keep **"the
  evening and the morning were the first day"**: his argument is that the evening is named first. One form for each
  use; list the places in your reply.
- **Matt 28:1** (Part III, ὀψὲ σαββάτων): Shepard's case rests on "**In the end of the Sabbath, as it began to dawn
  toward the first day of the week**"; the BSB's "After the Sabbath, at dawn" removes the word he discusses. Keep:
  "At the end of the Sabbath, as it began to dawn toward the first day of the week". His Greek and his own renderings
  of ὀψὲ ("late", "in the end of") stay his.
- **John 20:19**: "**On the evening of that first day of the week**" (BSB "It was the first day of the week, and
  that very evening"; Shepard argues that the evening still belonged to the first day: "the same day at evening,
  being the first day of the week", kept close to his words where he quotes it so).
- **Luke 24:29**: BSB "Stay with us, for it is nearly evening and the day is almost over" (his argument on how late
  it was: keep "toward evening" if his next sentence leans on it).
- **Lev 23:32**: BSB, but where he quotes "**from evening to evening you⁺ shall keep your⁺ Sabbath**", keep that
  (the beginning at evening is his point).
- **Exod 16:23**: BSB ("Tomorrow is to be a day of complete rest, a holy Sabbath to the #smallcaps[Lord]"); where he
  says "tomorrow is the Lord's Sabbath" (Part III), it is his paraphrase.
- **Neh 13:19**: BSB ("When the evening shadows began to fall on the gates of Jerusalem, just before the Sabbath").
- **Acts 20:7**: "On the first day of the week we came together to break bread" (BSB; Part III leans on "until
  midnight": keep it).
- **1 Cor 16:2**: "On the first day of every week" (BSB); **Rev 1:10**: "On the Lord's day I was in the Spirit".
- **Col 2:16-17**: "Therefore let no one judge you⁺ by what you⁺ eat or drink, or **with regard to a holy day**, a
  New Moon, or **Sabbaths**. These are a shadow of the things to come, but the body belongs to Christ." (as Owen.)
- **Gal 4:10**: BSB "You⁺ are observing special days and months and seasons and years!" (plural marked; "special"
  dropped only if he leans on "days" alone). Settled at stage 3: Part I Thesis 73 (his gradation from days up to
  years) quotes "You⁺ are observing days and months and seasons and years", and his talk of the verse follows
  ("from months … to seasons", "observing *seasons*, καίροι"); his short forms are "You⁺ are observing days" and
  (Part II, loose, italic) *You⁺ are observing* (says he) *days and seasons*. **Rom 14:5**: BSB.
- **Mark 2:27-28**: "The Sabbath was made for man, not man for the Sabbath." "the Son of Man is Lord even of the
  Sabbath" (BSB; "even" here is today's sense).
- **Isa 58:13**: BSB, "call the Sabbath a delight, and the #smallcaps[Lord]'s holy day honorable" (as Owen).
- **Matt 24:20**: "Pray that your⁺ flight will not occur in the winter or on the Sabbath."
- **Ps 118:24**: "This is the day that the #smallcaps[Lord] has made; we will rejoice and be glad in it."
- **Ps 92 title**: "A Psalm. A song for the Sabbath day."
- **Deut 5:15; Ezek 20:12, 20; Neh 9:14**: BSB ("sign", "sanctifies" kept: both BSB).
- **Heb 4:9-10** (if quoted): as Owen, "There remains, then, a Sabbath-keeping for the people of God", "he who has
  entered into his rest has himself also ceased from his works, as God did from His own".
- **Rom 3:31** (Part I, the law established): "Do we, then, nullify the law by this faith? Certainly not! Instead,
  we **establish** the law" where he leans on "establish" (BSB "uphold").
- **Gal 3:24**: where he calls the law a "schoolmaster" (7×) and argues from the office, keep **"schoolmaster"**
  in his prose; the quoted verse BSB "the Law became our guardian" adjusted to "schoolmaster" only if his next
  sentence leans on the word.
- **Jer 3:22** (4×, Part I, cited as a command to believe, mostly as a bare reference): where quoted, BSB "Return, O
  faithless children, and I will heal your⁺ faithlessness", plural marked.

LORD → `#smallcaps[Lord]` (the Classic has no small capitals: Shepard's prose "the Lord" stays "the Lord"; only a
quoted verse where the BSB prints LORD takes `#smallcaps[Lord]`). **Jehovah** (11×) → **Yahweh** in Shepard's prose
(rules §7b), Latin left as printed with "Yahweh" in its bracket. Holy Ghost (16×) → Holy Spirit.

## Greek, Hebrew, Latin

About 27 lines with Greek (Part II on ἐν μιᾷ τῶν σαββάτων and κατὰ μίαν σαββάτων; Part III on ὀψὲ and νυχθήμερον)
and 4 with Hebrew. Latin: school terms and short sayings in the text (*Primariò*, *secundariò*, *in numero
numerante*, *gratis dictum*, *Voluntas mandati*, *ratio legis est anima legis*), Latin sentences in a few footnotes,
and citation abbreviations throughout the notes.

- **Every Greek, Hebrew and Latin word is copied exactly as in `chapters/typ`**, accents and points included.
- **Where Shepard renders or explains it** ("i. e. in number numbering"; "ὀψὲ hath a double signification"),
  nothing is added; his rendering is his, modernized.
- **Where he leaves it untranslated, add our translation in square brackets straight after it**, escaped `\[…\]`,
  roman (rules §8.6): one per italic Latin run, after its closing `]`, before any reference. In a footnote too:
  `#emph[Deus qua principium dat esse qua finis firmat & stabilit esse datum:] \[As the source, God gives being; as
  the end, he confirms and establishes the being given:\] Gibbeuf. …`.
- **Not translated:** book titles and citation abbreviations (*de lib. Dei & creat.*, *part.* 2. *cap.* 6.,
  *Invest. Orig. Sab.*), and a single Greek word the sentence glosses.

## Names

Opponents and authorities as the Classic, modern forms: **titles before names follow the Classic (Master / Mr. as
printed)** (the editor, 2026-12-10, reversing stage 3's "Mr." for every Master): Master X stays Master X, Mr. X stays
Mr. X, case by case, never made one form (Master Primrose and Mr. Primrose both stand; David Primrose); the print's
abbreviation "M. X" is read as Master X, Brabourne (Theophilus
Brabourne), Ironside, Broad, Gomarus, Walaeus for
Wallaeus, Rivet, Junius, Ames, Zanchius (also for Zanchy, in the text and the notes), Calvin, Beza, **Heylin** as printed (text and notes; set at
stage 3), Master for every Master / M. (Master Saltmarsh, Master Breerwood, Master Carpenter's), Augustine for Austin, Constantine, Clement (of Alexandria) for Clemens, the Ebionites.
Names in italics stay italic where the Classic has them so.

## False friends and old words (replaced in the text, never glossed)

The rules §3.6 table and Owen's *A Day of Sacred Rest* table apply. Shepard's own, found by scanning the Classic
against `references/false-friends.tsv` (counts are the Classic's; decide by sense in each place):

| Shepard | Modern English |
|---|---|
| even, at even, the even (evening: 87×, Part III above all) | evening, in the evening (never "even" for evening) |
| even (adverb: "even so", "even as", "even X" = namely) | rules §3.11 |
| meet (fitting, 100×; "to meet" verb stays) | fitting, right, proper |
| plead(s), pleaded (argue: "as Master Primrose pleads") | argue, urge, claim |
| prove (75×; prove = demonstrate stays; prove = test) | prove; test |
| argument(s) (= proof, reason) | kept (still read rightly) |
| immediately (58×: in time stays; without means between: "made immediately for God") | at once / directly |
| nextly, lastly, firstly (his paired terms: "made #emph[lastly] for God … #emph[nextly] for man") | ultimately, directly, first (italics kept on the new word) |
| virtue (power; "by virtue of" stays) | power |
| virtually (in power, not in name) | in effect, implicitly (rules §3.5) |
| proper, properly (own; strictly) | own, particular; strictly, in the strict sense |
| mere, merely (pure, sole) | sheer, purely, solely (mere = only stays) |
| want, wants (lack) | lack, need (rules §3.12) |
| estate (condition: "a good estate") | state |
| wit, to wit (mind, cleverness; namely) | mind, cleverness, ingenuity; namely |
| humorous (whimsical) | whimsical, capricious |
| fond (foolish) | foolish |
| conceit (notion) | notion, fancy, idea |
| probable (provable, plausible) | plausible, likely, well grounded |
| considerable (worth considering) | worth considering |
| civil (secular, of a commonwealth: civil use, civil customs, civil magistrate) | kept where read rightly ("civil magistrate", "civil customs"); "civil and common time" → ordinary and common time |
| universal (in all; "universally observed") | kept (read rightly); Catholic = universal → universal |
| creature(s), the creature | creature(s); created things |
| several (separate) | separate, respective |
| sundry (19×) | various, several |
| divers | various |
| peculiar (17×) | special, particular, belonging only to |
| primitive (churches, times) | early |
| suffer (allow) | allow, permit |
| meat (food) | food |
| corn (grain: "rub the ears of corn") | grain |
| convenient (fitting) | fitting, suitable |
| prevent (go before) | go before |
| discover, discoveries (show) | reveal, show; revelations, insights |
| apprehensions (views) | views, understanding |
| improve (use the day well: "improve the day no better than the beasts") | use, make use of |
| interest (share) | share, place |
| conversation (conduct) | conduct |
| convince (convict of sin / prove by argument) | convict (of sin); convince stays where he argues |
| pretend, pretense (claim) | claim, pretext |
| evince (9×) | prove, show |
| determine, determinate, determined (fixed); indeterminate | fixed; not fixed (determine = decide stays) |
| occasionally (Part I title: "occasionally … handled") | incidentally, as the occasion arises |
| largely (at length: "first handled more largely in sermons") | at greater length |
| at large | at length |
| strange (surprising) | kept where read rightly; "it's strange that" stays |
| profaneness | profanity (of the day) / ungodliness, by sense |
| positively (expressly) | expressly, explicitly ("positively moral" kept as term) |
| speculation(s) | kept (read rightly), "shady speculations" stays |
| credit (belief) | belief, credence |
| physic | medicine |
| honest (honorable, decent) | honorable, decent |
| forward (eager) | eager |
| doubted (feared) | feared |
| shifts (evasions) | evasions |
| aggravate (make heavier) | make worse, add weight to |
| and what not | and who knows what else (rules §2.5) |
| abroad (out, widely) | out, widely |
| policy (shrewdness) | cunning, statecraft |
| riot (debauchery) | revelry, excess |
| withal | with it, also |
| unto, whereby, wherein, whereof, thereof, hence (= from here) | rules §2.2; "hence" at a conclusion stays (rules §3.10) |
| 'tis, it's | it is, it's |
| saith, hath, doth, -eth | says, has, does, -s |
| yea, nay | yes, indeed; no, rather |
| thorough (through) | through |
| the Holy Ghost | the Holy Spirit |
| professors, profession | professing Christians, profession of faith |
| security, secure (careless ease) | complacency, complacent |
| motion(s) (of creatures toward man: movement; of sin: stirrings) | movement; stirrings |
| subjects (persons bound by a law) | kept where read rightly; "subjects of the law" stays |

## you and you⁺

Every plural you / your / yours / yourselves is marked `you#super[+]` (rules §4.2), inside quotations too (§4.5).
Shepard writes mostly in the third person and the first person plural ("we", "our"), and the Preface addresses the
single "Christian reader" (plain "you"). The plurals are in Scripture (Col 2:16, Matt 24:20, Lev 23:32, Exod 16,
Jer 3:22, Gal 4:10) and where he turns on his opponents as a group. A general "you" (= anyone) is plain.

## Settled at stage 3 (one rendering per shared term; from the drafters' glossary-gaps)

| Shepard | Modern English | Note |
|---|---|---|
| immediately / mediately (of means) | **directly / through means**; "mediately by faith" → **by means of faith** | Part I ¶48 (laws "mediately" suitable): "less directly". "immediate / mediate" conclusions in logic (Part I, Thesis 195) kept: he explains them |
| comely / comeliness | **becoming / seemliness** | |
| usher (an outward instructor) | **teacher**, **tutor** by sense | not the school's under-master in this book |
| manners (= morals) | **conduct** | |
| equal (= just); rule of equality | **fair**; **rule of equity** | "equal" = the same stays |
| comprehend (under) | **include (under)** | |
| color (= pretext); "any color of proof / reason / Scripture"; "colors and pretenses" | **pretext**; **any show of** proof / reason / Scripture; **disguises and pretexts** | "color and banner" (a flag) stays "colors and banner" |
| observation (of a day) | **observance** | "a right observation" (noticing) stays |
| proper (own; strictly) | **own**, **particular** (against "common"), **strictly** | |
| ceremonials / judicials / morals (nouns) | **ceremonial / judicial / moral laws** (things: ceremonial things) | |
| stinted (time) | **stated** | |
| candor; candidly | **charity**; **fairly** | |
| virtually (of grace, with "meritoriously") | **in power and by merit**; elsewhere **in effect** | |
| significant, significative (of a sign) | **symbolic** | |
| profaneness | **ungodliness**; of the day **profanity** | |
| apparent, apparently | **evident, plainly** | |
| scope | **aim** | "full scope of time" (room) stays; "suit our purpose" stays |
| improper speech | **loose manner of speech** | |
| argue (= show / prove) | **show** or **prove** by sense | |
| credit | **belief**; give credit to → **believe**; "credit" (= trustworthy) by sense | |
| destination, destinated | **designation, designated** | |
| bowels (of Christ) | **tender heart** | "the poisonous bowels of … ingenuity" (an image) stays |
| jot or tittle (Matt 5:18) | **letter or stroke** (BSB); "jot, prick or tittle" → **letter, dot or stroke**; tittle alone → **stroke** | "not a jot" (idiom) stays |
| postillers; proctors | **commentators**; **advocates** | |
| Zanchy; Master / M. X; Mr. X; Wallaeus; Heylin | **Zanchius**; **Master X** (a title, kept; editor 2026-12-10); **Mr. X** where the Classic prints Mr.; **Walaeus**; **Heylin** | |
| Exod 20:9-10 (Part I, Thesis 122) | "Six days you shall labor, but the seventh day is the Sabbath of the #smallcaps[Lord] your God" | Shepard's own splice (as the Classic), the glossary's verse wording |
| Acts 10:43 | "everyone who believes in Him receives **remission** of sins" | the book's word in the argument round it |
| Ps 19:12 | "Who can discern his own errors? **Lord**, cleanse me from my hidden **sins**." | his added "Lord" kept; "sins" (his "secret sins") at stage 5: he argues sins of ignorance are sins |

## Settled at stage 5 (false-friend scan, referent and Scripture checks)

| Shepard | Modern English | Note |
|---|---|---|
| vanity (empty show; trifles) | **emptiness**; **idle fancies**; "vanity of mind" → **futility of mind** (Eph 4:17) | |
| bowels (figurative, of a thing) | **depths** | of Christ: **tender heart** (stage 3) |
| confusion (= ruin) | **ruin**, where it means overthrow | "confusion" = disorder stays |
| resolve into | **reduce to**; "being resolved" (of doubts) → **having their doubts settled** | |
| admire (= wonder at) | **marvel** | |
| offices (of the law) | **functions** | |
| tutors and governors (Gal 4:2) | **guardians and trustees** (BSB) | "schoolmaster" (Gal 3:24) as settled |
| affecting (= effecting) condition | **producing** | |
| profession (= avowal) | **declaration** | profession of faith stays |
| cunning (= skill) | **ingenuity** | "political cunning" (craft) stays |
| per accidens | \[**incidentally**\] | |
| universal (obedience) | **complete** | "universal" = everywhere stays |
| arbitrary (a type) | \[**one chosen at will**\] | |
| sensual (of the senses) | **bodily** | |
| transportation (of colonies) | **relocation** | |
| exercised (Augustine's *exercemur*) | **trained** | |
| X years / days together | **in a row** | |
| just consequence | **sound consequence** | |
| scandal (= stumbling) | **offense** | |
| civil nation(s) (= its civil reckoning) | **the civil custom of the nation(s)** | civil magistrate / civil use stay |
| probable grounds | **well-founded** grounds | "plausible" = only seeming |
| creatures (of their preservation) | **created things** where "creatures" would read as animals | elsewhere "creatures" stays |
| vile (of no account) | **worthless** | |
| pretended (= alleged) | **alleged** | |
| meddle with | **touch** | |
| appearances (of God) | **manifestations** | |
| Ps 119:4 | "You have **commanded** us to keep Your precepts diligently" | he argues "because God had commanded" (Part I ¶220) |
| Ps 92:2 | "and Your faithfulness **every night**" | Part III: "the Hebrew word for every night" |
| 1 John 2:3 | "By this we **know** that we have come to know Him" | he argues "may know" |
| Hos 9:7 (preface) | "your iniquity" (no ⁺) | the Classic's "thine", Israel singular |
