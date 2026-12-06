# Calvin, Institutes: Modern English glossary (Volume 1, 2026-11-23; Volume 2, Book II, 2026-11-26)

Binding for every drafter, reader and correction pass of the Modern English, every volume (each later volume
adds its own section below; it never forks the earlier ones). Choices marked
**[editor]** shape the whole book and are put to the editor; the recommendation is applied meanwhile.

## The base text

- **The Modern is drafted from the "corrected Beveridge"** (`work/institutes/latin/vol1/corrected/`): Beveridge's
  1845 English with about 500 departures from Calvin's 1559 Latin put right (editor, 2026-11-22/23). The Classic
  (`chapters/typ/vol-1`) stays Beveridge as printed. Where the two differ, the Modern follows the corrected text.
  This is intended; it is not a Classic slip and is never undone.
- **Calvin's Latin of 1559 is the authority for sense** (`work/institutes/latin/vol1/la/`, and for Book I ch. 1-5
  `pilot/latin-1559-ch1-5.md`); his French of 1560 is the tiebreaker (`vol1/fr/`, `pilot/french-1560-ch1-5.md`).
  Where the English is unclear, the Latin decides.
- **Copyright.** No wording from Ford Lewis Battles (1960), McNeill, or any other in-copyright translation, even if
  remembered. Where a Modern sentence comes out the same as a remembered modern translation, reword it from the
  corrected Beveridge and the Latin. Public-domain wording (Beveridge 1845, Allen 1813/1841, Norton 1561) is free.
  Known Battles turns to avoid: "awareness of divinity" (I.3.1; we keep Beveridge's "sense of Deity"), "Nearly all
  the wisdom we possess, that is to say, true and sound wisdom" (I.1.1).

## Beveridge's own material

- **"Sections." synopses and argument paragraphs** at chapter heads are Beveridge's, not Calvin's. They stay,
  modernized like the text, **with no label** (the editor, 2026-11-23, reversing the earlier "Beveridge's summary"
  label): the line `#block(inset: (x: 1em))[#emph[Sections.]]` is copied as it is, and an argument paragraph in a
  `#block` before it is modernized with no added words. Chapter titles are in small capitals as the Classic sets them
  (`#align(center)[#smallcaps(all: true)[…]]`), and a space follows each synopsis (the template's SUMMARY_SPACE).
  Each Book's "Argument" (`book-N-argument.typ`, also Beveridge's) is modernized, unlabeled.
- **Beveridge's notes** (`#footnote[… (Beveridge’s note.)]`): kept as notes, modernized lightly ("See Calvin on
  John 4:10."), the marker "(Beveridge’s note.)" kept exactly. Every note that is Beveridge's own carries it (the
  editor, 2026-11-23; see "Footnotes" below); a note mixing Calvin's margin reference with Beveridge's additions
  ends "(partly Beveridge’s note.)". Notes of bare references (Calvin's margin) stay as
  they are.

## Words kept (Calvin's doctrinal terms: never traded for a vaguer word)

| Term | Latin | Note |
|---|---|---|
| piety | pietas | "By piety I mean that union of reverence and love to God which the knowledge of his benefits inspires" (I.2.1). Never "devotion", "godliness" or "spirituality" in its place. Kept everywhere (the editor, 2026-11-24). |
| religion; true religion; pure and genuine religion | religio | kept |
| knowledge of God; knowledge of ourselves | cognitio / notitia Dei | kept ("knowledge", not "awareness" or "understanding") |
| sense of Deity | sensus divinitatis | Beveridge's term, kept (capital D as he prints it; the editor, 2026-11-24); not "sense of divinity" (the scholars' label) and never Battles's "awareness of divinity". |
| seed of religion | semen religionis | kept |
| conscience | conscientia | kept |
| providence; general / special providence; the secret counsel of God; counsel; decree; will (secret, revealed) | providentia, consilium, decretum | kept. "Counsel" = God's plan, never "advice" |
| permission, bare permission | permissio, nuda permissio | kept (I.18.1) |
| fortune, chance, contingent | fortuna, casus | kept (Calvin's opponents' terms, I.16) |
| essence; the divine essence; substance | essentia, substantia | kept, distinct |
| person; three persons | persona | kept |
| subsistence | subsistentia | kept; "a subsistence in the divine essence" (I.13.6) |
| property; incommunicable property | proprietas | kept, singular where the Latin is singular. Never "subsistence" for proprietas (Beveridge's error, corrected in the base) |
| hypostasis, hypostases; homoousios; consubstantial; ousia | ὑπόστασις, ὁμοούσιος | kept; the Greek and Latin as printed |
| Trinity; Godhead; Deity; deity of the Son / the Spirit | trinitas, deitas, divinitas | kept. "Deity" capitalized where Beveridge capitalizes it of God |
| economy (of the Trinity) | oeconomia | kept (Tertullian's word, I.13.6), the base's own explanation kept |
| image of God; the likeness | imago Dei, similitudo | kept |
| the soul; immortal; faculties of the soul; understanding and will | anima, facultates | kept |
| free will (free choice) | liberum arbitrium | "free will", kept |
| idol, idolatry, superstition, superstitious | idolum, superstitio | kept. Superstition = false or self-made worship |
| worship; religious worship; latria, dulia | cultus, λατρεία, δουλεία | kept, with the Greek |
| the flesh; carnal | caro, carnalis | kept |
| angels; devils; the devil; Satan; evil spirits | | kept |
| the Fathers; the ancient writers | patres, veteres | "the Fathers" (capital) for the church fathers |
| the schoolmen, the scholastics | scholastici | "the schoolmen" kept |
| sophists | sophistae | kept, lowercase: Calvin's scornful word for the Sorbonne theologians; a modern reader takes it rightly (clever false arguers) |
| papists, popish, the papacy | | kept, lowercase "papists" |
| Manichees, Anthropomorphites, Epicureans, Stoics, Arians, Sabellians, Libertines, Anabaptists | | kept |
| Sire; Your Majesty; most glorious King | | Calvin's address to Francis I, kept |
| effectual, efficacy, efficient cause, principle | | kept (rules §3.3) |
| Holy Spirit; Spirit (capital, of God) | Spiritus sanctus | kept |
| catholic church (the church universal) | ecclesia catholica | lowercase unless Rome (editor 2026-11-21) |

## Renderings (recurring)

| Old | Modern |
|---|---|
| viz. | namely |
| #emph[i.e.] | that is |
| #emph[e.g.] | for example |
| nay | indeed / no, / even (by sense; never "nay") |
| hath, doth (the base has both) | has, does |
| ever and anon | again and again, every now and then |
| in so far as | insofar as / to the extent that |
| forthwith | at once |
| endued, endowed with | given, endowed with ("endowed" stays) |
| the vulgar (the common people) | ordinary people, the common people |
| vulgar (common, popular) | common, popular |
| doctors (of the church) | teachers |
| prodigies (portents) | portents |
| specious | plausible |
| artifice | trick, cunning |
| ingenuous, ingenuousness | candid, candor (sincere) |
| obnoxious to (liable) | liable to, exposed to |
| intercourse (dealings) | dealings, fellowship, communion (by sense) |
| affection(s) (feelings, emotions) | feelings, emotions, passions (by sense) |
| genius (spirit, nature) | nature, spirit, guardian spirit (I.14: the pagan "genius" kept with a modern word by sense) |
| fancy, fancies (imagine, imaginings) | imagine, imagination, fantasies (by sense) |
| phrensy / frenzy | madness, frenzy |
| economy (household; God's arrangement) | Trinity: kept (above); otherwise arrangement, order |
| dispensation (God's ordering) | ordering, administration, dispensation (by sense) |
| instrumentality | agency, instruments |
| despatch | carry out |
| curious (prying, overcurious) | overcurious, prying, inquisitive |
| nice (subtle) | subtle, fine |
| admire (wonder at) | wonder at, marvel at |
| entertain (an opinion) | hold |
| want (lack) | lack |
| prevent (go before) | precede, go before; (forestall) prevent stays |
| sensible (aware, felt) | aware, felt, perceptible |
| discover (show) | reveal, show |
| presently (at once) | at once |
| things indifferent (*res mediae*, ἀδιάφορα) | things indifferent, kept (the editor, 2026-11-30) |
| temper (disposition) | disposition, temperament |
| conversation (conduct) | conduct, way of life |
| peculiar (one's own) | special, his own, distinctive |
| censure (judgment) | judgment, verdict |
| magistrate | magistrate (kept: Calvin's term for any civil ruler) |

The skill's false-friend lexicon (`references/false-friends.tsv`) and rules §3.6 apply in full.

## Scripture (editor, 2026-11-23)

1. **Calvin's own form.** The corrected text restores Calvin's own wording of verses he paraphrases, argues from,
   or quotes in his own Latin form (Beveridge had often swapped in the KJV). Where the corrected text's
   quotation **differs from the KJV-style wording of the Classic** at that place, it is Calvin's form: keep it,
   modernized (has, you, today's words), **not** the BSB. Check the Latin where unsure.
2. **A plain quotation** (the corrected text = the Classic = KJV wording, and Calvin's Latin is simply the verse):
   BSB, adjusted lightly where Calvin leans on a word (rules §5, §7.2, §7.9).
3. Quote only what he quotes; a paraphrase stays his words.
4. Book I's leaned-on words to watch: "invisible things … clearly seen" (Rom 1:20, Calvin's "invisible things",
   not only "qualities"); "the worlds were framed" (Heb 11:3, the mirror of invisible things); "in him we live and
   move and have our being" (Acts 17:28); "God is Spirit" (John 4:24); "the heavens declare" (Ps 19:1); the
   attributes of Exod 34:6-7 and Jer 9:24 (I.10.2: Calvin expounds each; keep **mercy**, judgment, righteousness,
   truth where the Latin has misericordia / clementia, iudicium, iustitia, veritas, not the BSB's "loving
   devotion"); "Let us make man in our image, after our likeness" (Gen 1:26, I.15.3: image / likeness); the
   sparrows (Matt 10:29, "without your Father" / "apart from the will of your Father": Calvin's Latin "sine
   voluntate Patris"); "I form the light and create darkness; I make peace and create evil" (Isa 45:7, "evil" =
   adversity: Calvin's own explanation kept); "Shall there be evil in a city, and the Lord has not done it?"
   (Amos 3:6); the lying spirit (1 Kgs 22:20-22); "God sends them strong delusion" (2 Thess 2:11).
5. LORD → `#smallcaps[Lord]`; God's pronouns capitalized in BSB quotations as the BSB; in Calvin's prose as the base
   prints them.
6. Psalm numbers and references as the base prints them (the edition's style, Ps 19:1).

## Persons and address

- **you / you⁺**: every plural you, your, yours, yourselves marked `you#super[+]` (rules §4.2). The letter to King
  Francis is to one man: singular "you" (and "Your Majesty") unmarked; where Calvin turns to the opponents or the
  readers as many, marked. Scripture's "ye" marked.
- **Gendered language kept** (man, men, he, brethren, "no man").
- **Place names** (editor, 2026-11-22): Calvin's or Beveridge's old form kept, today's name in `\[brackets\]` after:
  Basle \[Basel\], Strasburg \[Strasbourg\], Ratisbon \[Regensburg\], Frankfort \[Frankfurt\], Spires \[Speyer\]
  (first time in each file). Ancient and biblical places stay as printed.

## Spelling and style

American spelling (honor, Savior, labor, center, theater, defense). Curly quotes. Gendered language kept.
"God" always capitalized; "Divine" lowercase as an adjective ("the divine essence") unless a title.

## Renderings settled in drafting and audit (2026-11-23)

| Old (Beveridge) | Modern | Note |
|---|---|---|
| the pious (people) | the godly (or "pious" beside "piety") | "piety" itself is kept everywhere |
| vanity (vanitas: emptiness) | emptiness, futility, empty notions/conceit (by sense) | "vanity" kept only beside pride |
| the creature, creatures (created things) | created things; "creatures" kept for living beings | |
| presume (praesumere) | presume (kept: Calvin turns the opponents' "presumption" back on them) | Prefatory Address ¶13 |
| proper to, proper God | belongs only to; properly God | "property" (proprietas) itself kept |
| wonderful (astonishing) | remarkable (where "wonderful" would read as "lovely") | kept where the marvel sense is plain |
| may not (= must not) | must not / should not | purpose "so that … may not" kept |
| for nothing (frustra) | in vain | |
| offices (of Deity, of God) | functions | Christ's offices (munus) kept |
| enthusiasts (ἐνθουσιασταί) | fanatics | ch. 9 title too |
| calumny, calumniator | slander, slanderer | |
| cavil | quibble | |
| contumacy | defiance | |
| infatuation (amentia) | madness, folly | |
| imbecility | weakness | |
| petulance | insolence | |
| felicity | blessedness, happiness | |
| profane (writers, men) | secular; ungodly; pagan (by sense) | "sacrilege" where the Latin is sacrilegium |
| integrity (integritas, of Adam) | kept ("original integrity") | |
| rectitude | uprightness | |
| renovation | renewal | |
| prescience | foreknowledge | |
| inferior causes | lower causes | |
| dispensation (God's ordering) | ordering | |
| virtus set against weakness | strength | ch. 1; elsewhere power |
| fovere (cherish) | nourish, nurture | **[editor]** "cherished" now reads as "loved"; ch. 16 title "STILL NOURISHED AND PROTECTED" |
| electio (choice, ch. 16 §6) | choice | not predestination there |
| indefinitely (indefinite) | without qualification | |
| essentiator | kept, with \[giver of essence\] at first use | |
| eventus (Ecclesiastes) | outcome | |
| Nice (Council of) | Nice \[Nicaea\] at first use in a file | place-name rule |
| Basle, Strasburg, Poictiers, Mira | \[Basel\], \[Strasbourg\], \[Poitiers\], \[Myra\] | first use in a file |
| marmouset (French note) | grotesque figurine | |
| viz., i.e., e.g., &c. | namely, that is, for example, etc. | |

## Scripture settled

- Gal 4:8 "served those who by nature are not gods" (ch. 4 and 12; Calvin's δουλεία argument).
- John 8:44 "speaks from what is his own" (Latin ex propriis; ch. 14).
- 1 Thess 5:20 "Do not despise prophesying" (ch. 9).
- Gen 30:2 "who has withheld from you the fruit of the womb?" (ch. 16).
- Isa 25:9 "Behold, this is our God … This, this is our God" (Calvin's two Latin forms, ch. 13).
- Num 23:19 "that He should change His mind" (Latin ut mutetur); 1 Sam 15:29 "repent" (ch. 17).
- Job 1:21 in Calvin's own (Vulgate) form "as it pleased the Lord, so it has been done" (ch. 18).
- The divine name is printed "Yahweh" in the Modern English (the editor, 2026-11-24, card #167): our added glosses are in square brackets (\[Yahweh\], rules §8.6), and Beveridge's own "(Jehovah)" and every "Jehovah" in his prose become "Yahweh" too. The Classic keeps "Jehovah" as printed.
- Dryden's Virgil (ch. 5) keeps its printed wording (rules §1.5).

## Footnotes (editor, 2026-11-23)

Every footnote that is Beveridge's own ends "(Beveridge’s note.)"; Calvin's own references (his 1559 text or margin)
are unmarked, decided note by note against the 1559 Geneva print (`work/institutes/latin/scan-1559-print`), not only
the 1869 Latin, whose Apparatus holds many of Calvin's margin references. Notes that mix Calvin's margin reference with
Beveridge's additions end "(partly Beveridge’s note.)" (2026-11-23, card Q6). The Classic stays unmarked, as printed.

---

# Volume 2 (Book II: the knowledge of God the Redeemer), 2026-11-26

Everything above holds for Book II. This section adds Book II's own terms and verses. Base: the corrected Beveridge
of Book II (`work/institutes/latin/vol2/corrected/`, 387 fixes against the 1559 Latin, why each in
`vol2/compare/compare-ch*.md`); Latin `vol2/la/`, French (CO3 1865, Calvin's 1560) `vol2/fr/`.

## Book II words kept (never traded for a vaguer word)

| Term | Latin | Note |
|---|---|---|
| original sin; hereditary corruption; hereditary depravity | peccatum originale, haereditaria corruptio / pravitas | kept. **depravity** kept for pravitas; Beveridge's "depravation" → "depravity" (the state) or "corruption" (the act of corrupting), by sense |
| corruption of nature; natural corruption; "natural" (II.1.10-11) | naturalis | kept. Calvin's own distinction stays exact: corruption is "natural" because every man is born with it, **not** because it came from nature as God made it ("an adventitious quality", adventitia). Never smooth it to "inborn by creation" |
| innate, inborn | ingenitus, innatus | kept |
| concupiscence | concupiscentia | kept: Calvin's and Augustine's term (II.1.8, ch. 8 tenth commandment); "lust(s)" where the base says lust |
| free will; free choice | liberum arbitrium | "free will", as vol. 1; "free choice" where the base writes it. Calvin's point that the term is pompous and misleading (II.2.7-8) stays word for word |
| necessity / compulsion (coaction) | necessitas / coactio | kept and **never swapped**: the will sins *by necessity* but *not by compulsion*; "voluntary", "spontaneous" kept. Bernard's three freedoms (from necessity, from sin, from misery) kept exactly |
| the understanding (intellect) and the will; faculties; the reason | intellectus, voluntas, ratio | kept; "intellect" may stay where the base has it |
| natural gifts corrupted, supernatural gifts withdrawn | naturalia corrupta, supernaturalia ablata | Augustine's saying, kept in these words (II.2.12) |
| grace: operating and co-operating; prevenient and subsequent | gratia operans, cooperans; praeveniens, subsequens | the schoolmen's and Augustine's **terms** kept as terms ("prevenient grace", "co-operating grace"); the verb "prevent" (praevenire) → "go before" (never "prevent") |
| merit; merit of congruity, of condignity; the merit of Christ | meritum de congruo / de condigno | kept |
| the Sophists, the schoolmen, the Master of the Sentences (Lombard), the Sorbonnists | | kept, lowercase "sophists" as vol. 1 |
| the law; the moral law; the ceremonial law; the judicial law; the uses (offices) of the law (first, second, third) | lex moralis, caeremonialis, iudicialis; usus legis | kept |
| the Decalogue; the Ten Commandments; the first table / second table (of the law) | decalogus, prior / altera tabula | kept |
| precept, commandment, prohibition; affirmative / negative (of a commandment) | | kept |
| synecdoche (ch. 8 §10) | synecdoche | kept, with Calvin's own explanation |
| the curse of the law; the letter and the spirit | maledictio legis | kept |
| abrogate, abrogation (of the law, II.7.14-17) | abrogare | kept (the term of Calvin's argument); "abolish" where the base says abolish |
| schoolmaster (Gal 3:24, the law as paedagogus) | paedagogus | kept ("schoolmaster" or "tutor" as the base), because Calvin builds on the picture of the child under a tutor |
| covenant; the covenant of grace; the old / new covenant; Old Testament / New Testament | foedus, testamentum | kept. "dispensation" (dispensatio, administratio of the covenant, ch. 10-11) → "administration" where the Latin is administratio, "dispensation" kept where it is dispensatio: one covenant, two administrations |
| ceremonies; ceremonial; rites | caeremoniae | kept |
| types, figures, shadows, the substance (body) | typi, figurae, umbrae, corpus | Calvin's typology terms kept; "shadow" and "substance" never flattened to "symbol" |
| the patriarchs; the fathers (of Israel) | patres | **lowercase "the fathers"** for Israel's fathers (ch. 10-11); capital "the Fathers" only for the church fathers (vol. 1 rule) |
| election (of Israel; of the church); the elect | electio | kept |
| adoption; the Spirit of adoption; the Spirit of bondage | adoptio | kept |
| Mediator; the Redeemer; the Anointed (Christus) | mediator | **Mediator** capitalized for Christ, as the base |
| the offices of Christ: prophet, king, priest; his threefold office | munus triplex | "office(s)" kept for Christ's munus (never "functions", which vol. 1 used only for God's officia) |
| anointing | unctio | Beveridge's "unction" → "anointing" (vol. 1) |
| satisfaction; expiation; propitiation; reconciliation; atonement; sacrifice; ransom; price | satisfactio, expiatio, propitiatio, placatio, reconciliatio | **all kept**, each where the base has it: never one traded for another, never softened to "payment" or "making up for". "appease" / "placate" (placare) kept |
| imputation, impute | imputare | kept |
| the two natures; the person; the union; hypostatic union | naturae, persona, unio | kept |
| communication of properties | communicatio idiomatum, ἰδιωμάτων κοινωνία | kept with the Greek; "properties" (idiomata, proprietates) never "qualities" or "attributes" |
| He descended into hell; the descent into hell | descendit ad inferos | the Creed's words kept; "hell" kept in Calvin's exposition (II.16.8-12); "Limbo" kept as the papists' term |
| the Son of Man; Son of God; the Word; Immanuel; the Second Adam | | kept |
| Manichees, Marcionites, Apollinarians, Nestorius, Eutyches, Pelagians, Celestians, Servetus, Osiander, Menno (Simons), Anabaptists | | kept as printed |

## Book II renderings

| Old (Beveridge) | Modern |
|---|---|
| depravation | depravity (state) / corruption (act), by sense |
| infirmity | weakness (of the flesh: "weakness"); "infirmity" only in a quotation |
| carnal, carnality | carnal (kept, of the flesh); "carnality" → "carnal nature" or "the flesh", by sense |
| the pious | the godly (vol. 1) |
| vicious (of nature: full of vice) | corrupt, sinful, full of vice (never just "cruel") |
| preventing grace / to prevent (go before) | prevenient grace / go before |
| doubtless (= certainly) | certainly, without doubt |
| quicken, quickening | make alive, give life |
| the vulgar (lot), vulgar | ordinary, common |
| intercourse (with God) | dealings, fellowship, communion |
| affection(s) | feelings, desires, passions (by sense) |
| lust (concupiscentia in Augustine's sense) | concupiscence or lust as the base; never "desire" alone where sin is meant |
| notwithstanding of (Scots) | despite, in spite of |
| wot not, wist | do not know, knew |
| rapine | plunder |
| sepulchers | graves (in prose; Rom 3:13 quoted as BSB "open graves") |
| mansion (abode) | dwelling |
| the Paraclete | the Paraclete (kept; a title) |
| the Supper | the Supper (Lord's Supper) |

## Book II verses rendered once (BSB, adjusted only where Calvin leans on a word)

Calvin's own form (where the corrected text differs from KJV wording) is kept, modernized, as in vol. 1. Where a
verse below is quoted plainly, use this form so it reads the same in every chapter:

- **Ps 51:5** "I was brought forth in iniquity, and in sin my mother conceived me" (Calvin leans on "conceived in sin", II.1.5).
- **Rom 5:12** "just as sin entered the world through one man, and death through sin, so also death was passed on to all men, because all sinned" (BSB; "all sinned" is the point, II.1.6-8).
- **Rom 5:19** "through the disobedience of the one man the many were made sinners" (BSB).
- **Eph 2:3** "we were by nature children of wrath" (BSB).
- **Rom 7:14** "the law is spiritual, but I am carnal, sold under sin" (Calvin leans on "carnal").
- **Rom 8:7** "the mind of the flesh is enmity against God; it does not submit to God’s law, nor can it do so" ("enmity", Calvin's inimicitia).
- **Jer 17:9** "the heart is deceitful above all things", the rest as Calvin's Latin gives it ("perverse … who can know it?").
- **Gen 6:5; 8:21** "every imagination of the thoughts of his heart was only evil continually"; "the imagination of man’s heart is evil from his youth" (Calvin leans on "imagination", figmentum; BSB's "inclination" loses it).
- **1 Cor 2:14** "the natural man does not accept the things of the Spirit of God" (BSB; Calvin's "animal man", ψυχικός, explained by him).
- **Rom 9:16** "it does not depend on him who wills, nor on him who runs, but on God who shows mercy" (Calvin leans on "wills" and "runs", II.5.17).
- **2 Cor 3:5** "not that we are sufficient of ourselves to think anything as from ourselves; our sufficiency is from God" ("think", cogitare, II.2.27).
- **Phil 2:13** "it is God who works in you both to will and to do" (both acts, II.3.6).
- **Rom 3:20** "through the law comes the knowledge of sin" (cognitio, II.7.6-7).
- **Gal 3:24** "the law was our schoolmaster to bring us to Christ" (above).
- **Col 2:14** "blotting out the handwriting of ordinances that was against us … nailing it to the cross" (chirographum, II.7.17; II.16.6).
- **Exod 20:5-6** "visiting the iniquity of the fathers on the children to the third and fourth generation of those who hate Me, but showing mercy to thousands of those who love Me and keep My commandments" ("mercy", as vol. 1's Exod 34:6-7; "of those who hate Me" is Calvin's point, II.8.19-20).
- **Exod 20:4** "You shall not make for yourself a carved image, or any likeness" (as vol. 1).
- The other commandments in the BSB's words ("You shall not murder" etc.), except where Calvin's exposition leans on his own Latin form.
- **Isa 53:5** "the chastisement of our peace was upon Him, and by His stripes we are healed" ("chastisement", II.16.5).
- **Acts 2:23-24** "by the determined counsel and foreknowledge of God … having loosed the pains of death" (counsel = God's plan, kept; "pains of death", II.16.11).
- **Gal 4:4** "made of a woman, made under the law" (Calvin's argument against Menno rests on "of a woman", II.13.3).
- **Rom 1:3** "made of the seed of David according to the flesh" ("seed", II.13.3).
- **John 3:13** "the Son of Man who is in heaven" (the BSB drops these words; Calvin's communication of properties rests on them, II.14.2).
- **Acts 20:28** "God purchased the church with His own blood" (II.14.2).
- **John 1:14** "the Word became flesh" (BSB; Calvin's "not by confusion of substance" stays his).
- **1 Tim 2:5** "one Mediator between God and men, the man Christ Jesus" (capital M).
- **Rom 3:25; 1 John 2:2; 4:10** "propitiation" (not the BSB's "atoning sacrifice", where Calvin's word is propitiatio).
- **Heb 5:7** Calvin's own reading of "heard because of his fear" stays his (II.16.11-12).

## Book II renderings settled in drafting and audit (2026-11-26)

| Old (Beveridge) | Modern | Note |
|---|---|---|
| propitious (propitius, of God toward men) | propitious (kept) | tied to propitiation and the Mediator: "God cannot be propitious to the human race without a Mediator" (II.6); never "gracious" there |
| charity (caritas) | love | |
| infidelity (infidelitas) | unbelief | "infidelity" now reads as adultery |
| vicious, viciousness (vitiosus) | sinful, sinfulness | "corruption" kept for corruptio |
| sensual part (of the soul; sensualitas) | sensory part, "the lower or sensory part of the soul" at first use (II.1.8) | "sensual" now reads as sexual |
| confusion (confusio) | shame | |
| legal (of the Mosaic law) | of the Law ("the rites of the Law") | |
| strange gods (alieni) | foreign gods | |
| honesty (honestas) | decency | |
| equity | fairness; "justice and equity" kept as a pair | |
| offices (officia, duties toward men) | duties | Christ's offices (munus) kept |
| minister, ministry (of God's anger, Satan as instrument) | servant, service | |
| the proper / properly (proprius) | his own, strictly, belonging only to (by sense) | |
| immediately (without means) | directly | |
| passion (of Christ) | suffering | |
| amazed (consternatus) | dismayed | |
| visitation (of iniquity, Exod 20:5) | the visiting | the verse's own word |
| humiliation (of Christ, his state) | humiliation (kept: the Reformed term) | "humbling" elsewhere |
| unction | anointing | |
| very God and very man | true God and true man | |
| vicegerent (legatus) | the Father's deputy | |
| earnest (arrhabo) | pledge | |
| quick and dead | the living and the dead | |
| gratuitous | free | |
| specious (speciosus) | showy, plausible (by sense) | |
| tablet (tabula, tableau) | picture | |
| sepulcher | grave, tomb | |
| Supra / Infra in Beveridge's notes | See above / See below | |
| Agar, Sara, Zacharias, Rachab, Emmanuel | Hagar, Sarah, Zechariah, Rahab, Immanuel | Sion kept |
| publicans | tax collectors | |

## Book II verses settled in the audit

- Ps 49:11, 13 (II.10.17) in Calvin's sense: "Their inward thought is that their houses will last forever …"; "This way of theirs is folly" (the BSB reverses the fools' thought he derides).
- Mal 1:6 (II.8.14) in Calvin's own form: "If I am Lord, where is the fear? If I am Father, where is the love?"
- Ps 62:9 (Calvin's 62:10, II.3.2): "altogether lighter than vanity", with "the vanity of man" in his sentence.
- John 1:51 "From now on you⁺ will see heaven open" (posthac, II.9.2); Luke 24:26/46 "thus the Christ had to suffer" (II.12.4).
- Zech 9:11 "I have set your prisoners free" (II.16.9); 1 Sam 2:9 "the wicked are silenced in darkness" (II.10.16).
- Commandment lines: the BSB's words ("You shall not murder"), the second commandment as vol. 1 ("carved image … likeness"), Exod 20:2 "house of bondage".

## Book III, chapters 1–10

| Passage or term | Rendering and reason |
|---|---|
| The Spirit’s work (III.1) | Keep “bond,” “seal,” and “pledge.” Calvin uses a different image for each way the Spirit unites us to Christ and assures us of adoption. The eighth title in the synopsis is “the hand of God,” as in the exposition and the Latin *Dei manus*. |
| Faith (III.2.7) | Retain “knowledge” and “favor” in the definition of faith. Calvin distinguishes the promise in Christ, the Spirit revealing it to the mind, and the Spirit sealing it on the heart. |
| Implicit faith, formed and unformed faith (III.2) | Keep the Schoolmen’s distinct terms throughout Calvin’s objections. Keep “propitious” where he treats God’s disposition toward us in Christ. |
| Repentance (III.3) | Keep “mortification” and “vivification” when Calvin names and defines the two parts of repentance. “Flesh” and “spirit” carry his argument. |
| Penance (III.4) | Use “penance” for the Schoolmen’s system, “repentance” for the turning to God that Calvin describes. Keep their three terms “contrition,” “confession,” and “satisfaction,” and distinguish guilt from punishment. |
| Indulgences (III.5) | Preserve the image of a treasury and the distinction between the merit of Christ and the merits attributed to the saints. |
| Self-denial, bearing the cross, calling (III.7–10) | Retain these terms across the chapter titles, synopses, and exposition. In III.10.6 “calling” includes each man’s assigned duties in life. |

In III.3.15, Paul’s list in 2 Corinthians 7:11 supplies the terms Calvin proceeds to explain. In III.4, retain “redeem” in the appeal to Daniel 4:27 and preserve love as the evidence of forgiveness in the discussion of Luke 7:47. In III.9.5, the words about being clothed rather than unclothed belong to 2 Corinthians 5:4.
