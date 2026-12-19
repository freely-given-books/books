# Rutherford's Letters: Modern English glossary

Binding renderings for the Modern English edition of Samuel Rutherford's *Letters* (*Joshua Redivivus*, 1664; Part III
1675; the later finds), all 365 letters in Bonar's date order (cards #285, #286). The general rules are
`MODERN-ENGLISH-RULES.md`. This is the second Rutherford Modern: where a term is shared with *Lex, Rex*
(`books/samuel-rutherford/lex-rex/source/modern-glossary.md`, signed 12-18) its rendering binds here too, and the rules
§3.6 table binds as everywhere. Written at stage 1 (2026-12-19) from the counts in
`~/Projects/fgbooks/work/rutherford-letters-modern/` (scripts in `tools/`; `scots-counts.tsv`, `bonar-counts.tsv`,
`ff-classic-counts.tsv`, `verse-counts.tsv`, `allusion-counts.tsv`, `address-counts.txt`, `names-counts.txt`,
`latin-runs.tsv`) and a sample read of letters (Classic order) 2, 4, 30-33, 77, 235, 264, 280, 284 and parts of 198,
across 1634-1661, to ladies, ministers, a parish and a laird. **Counts are hits in the Classic's Parts I-II (284
letters, ~227,000 words) as they stood on 12-19, in the print's spelling**; Part III and the later letters (~70,000
words) are not yet counted. A count marked * is a gross count that includes the word's ordinary sense. Only the
editor changes anything here.

The Classic's wording decisions are final. The Modern is drafted from the Classic as it stands after its stage 2
(spelling, references, Bonar order): never from today's machine-pass text.

## The book's voice, and how much Scots (settled at stage 1, 2026-12-19)

The editor (12-19): no trial and no card on the voice or on Scots; settle both by the rules and record the choice here.

- **The voice is kept by keeping his images, not his old words.** Every image, metaphor, proverb, exclamation, sudden
  prayer, endearment and repetition stays, in the order he gives them: the sea, the market and the law court, debts
  and bonds, the bride and the Bridegroom, the cross "perfumed" and "overlaid with gold", "the windy side of the hill",
  "a borrowed fire-side". His long cascading sentences are split into sentences of modern length (rules §2.1), but
  his piling-up stays a piling-up ("my loss is gain, my sadness joyful, my bonds liberty, my tears comforting"), and
  his "O" / "Oh" outbursts stay outbursts. **Never flatten**: "Christ's glooms" is "Christ's frowns", not
  "Christ's displeasure"; "a summer's loan" stays a loan. **Never add**: no fresh image of ours (rules §2.4).
- **No Scots word is kept for flavour.** A Scots word or Scots sense a reader of today's English would not know, or
  would misread, is replaced with the plain modern word that carries his sense (rules §3.2, §3.6), as the table below
  gives it. The Scots *flavour* survives in what the rules keep anyway: his images, his proverbs, his names and
  titles (Kirk, Laird, Provost, Bailie, Lady Kenmure), his places, and the words still current in English ("tryst",
  "lee side", "crabbed"; not "bairn", "brae", "fain": see the table). Reason: rules §3.6 (replace, never
  gloss) and the house aim (ESL readers); a Scots word left in is a word the reader cannot look up in a common
  dictionary, and the Classic beside it keeps every one.
- **Scots proverbs and sayings** ("as we use to say") stay proverbs: the sense in modern words, his image kept,
  never swapped for an English proverb. "Death and Judgment are tides that bide no man" → "Death and Judgment are
  tides that wait for no man"; "dead swier" → "utterly unwilling"; "buy a plea" → "pick a quarrel".
- **Scots grammar** becomes modern grammar: "while ye be riper" → "until you are riper"; "ye are your alone" →
  "you are alone"; "I dow not" → "I cannot"; "casten" → "cast"; "moe" → "more"; "it's like" → "it is likely";
  "conveen" → "convene"; "and" (= if) and "an" → "if"; "nor" / "as" (= than) → "than".

## Layout kept exactly

The Classic is being reordered (stage 1c) into Bonar's order; the stage 2 brief takes the final shape from the files
then. Whatever that shape is, the Modern copies it block for block. Today's shape, and what each block becomes:

- **Paragraph for paragraph**: the same blank-line blocks in the same order. Never merge or split a block.
- **The file title** (`== Letters 1–9` today; the Bonar-order title then) is copied **exactly**.
- **The letter head** (`=== To Mr #emph[ROBERT CUNYNGAME,] Minister of the Gospel at Holywood in Ireland. (Epist. 1.)`;
  after the reorder, Bonar's number and the addressee line as printed): the number is copied exactly; the addressee
  line is modernized like the text: words and spelling (Honourable → Honorable, Parochiners → Parishioners, Provest →
  Provost, Vicountesse → Viscountess, "&" → "and"), the person's name in ordinary capitals and in **Bonar's spelling**
  (`order/bonar-map.tsv`, column `bonar_head`: CUNYNGAME → Cunningham, GILLESPY → Gillespie, McKNAUGHT → M'Naught,
  Card nes → Cardoness), the Classic's italics kept, titles as the Classic ("Mr" → "Mr.", §7b).
- **The salutation** (the first block: "MADAM.", "Reverend & dear Brother.") is modernized in words and spelling,
  its capitals as the Classic (below).
- **`#v(1em)`, `#align(right)[…]` and the dateline** are copied as blocks; the words inside are modernized (below).
- **The old-place note** under each letter (cards #286: "1664, Part I, letter 74") is a block of the Classic, so the
  Modern has it too, in the same words (rules §1.2). It is our note, already modern: copy it exactly.
- **His own square brackets** (425 in 184 letters: `\[as we use to say\]`, `\[if I may speak so\]`) are his asides.
  Square brackets are ours alone in the Modern (rules §8.6, §8.7), so his become **parentheses**: `(as we say)`.
  The Classic keeps them. (Lex, Rex turned its nine into quotation marks, because there they marked quoted words.)
- **Italics.** The 1664 print sets quotations in italics; the Modern sets Scripture and other men's words in roman
  inside curly quotation marks (rules §1.4). His italics of emphasis and of names stay (`#emph[Madam,]`,
  `#emph[Scotland]`, `#emph[Covenant]`, `#emph[my dear Brother,]`).

## Forms of address, closings and datelines

His forms stay his forms: modern spelling and punctuation, his order, his words, and nothing explained.

| Classic (count) | Modern English |
|---|---|
| MADAM. (52), Sir. / Worthy Sir. / Much honoured Sir. (37), Dear Brother. (18), Reverend & dear Brother. (20), Loving / Dear Sister. (9), My Lord. (5), Right honourable. (4) | kept, modern spelling and "and": "Much honored Sir.", "Reverend and dear Brother.", "Right Honorable." |
| **MISTRESS.** (25), Worthy Mistress., Good Mistress (the address to a gentlewoman: 31 hits) | **MADAM.**, "Worthy Madam.", "Good Madam": a false friend (today a man's lover), replaced (rules §3.6). **Before a name** "Mistress" stays, as titles follow the Classic (§7b: Mistress Taylor) |
| Welbeloved, welbeloved (83) | well-beloved; Christ "my Well-beloved" with the Classic's capital where it has one |
| your La:, your La (193), your Lo: (110), his Lo:, your Honour, his Worship | written out: **your Ladyship**, **your Lordship** (possessive "your La: love" → "your Ladyship's love"), your Honor, his Worship (as "M." → Master, §7b) |
| Yours in his sweet Lord Jesus, S. R. (85+) and the other closings | **kept word for word**, spelling modernized: "Yours in his only, only Lord Jesus, S. R."; "Your lawful and loving Pastor, S. R."; "Yours and Christ's prisoner, S. R." |
| Your La: at all obedience in Christ, S. R. (and "at all dutiful / submissive obedience") | **Your Ladyship's, in all obedience in Christ, S. R.** ("at all" = in every way); "Your Lo: obliged Servant" → "Your Lordship's obliged servant" |
| S. R. | **S. R.** (never written out) |
| Grace, mercy and peace be to you | kept (the apostolic greeting) |
| Aberd. March. 9. 1637. (datelines: Aberd. 201, St Andrews 24, Anwoth 22, London 13, Edinb. 5) | **place written out, month written out, no stops after words, the print's order of day and month kept**: "Aberdeen, March 9, 1637."; "Anwoth, 14 January 1632."; "St Andrews, 20 November 1657."; "Edinburgh, May 18, 1651."; a bare "Aberd. 1637." → "Aberdeen, 1637." No date added or moved. |

## Christ as lover, Bridegroom and King (kept as he wrote it)

The Song of Songs language is the heart of the book: **no softening, no explaining, no fresh images** (rules §2.4).

| Classic (hits) | Modern English |
|---|---|
| sweet (602), lovely (96), my Lord, my sweet Lord Jesus, lovely Jesus, that lovely One, my Well-beloved, the fairest of the sons of men, the chief among ten thousand | **kept** |
| the Bridegroom (74), husband (123), spouse (16), bride, wooer, woo, court, marriage, the match between you and Christ, the marriage supper | **kept** |
| kiss, kisses, kissing (97), embrace; "embracements" | kept; embracements → **embraces** |
| love-sick, sick of love, sick for Christ (22) | **lovesick**, **sick with love** (Song 5:8 BSB), sick for Christ |
| ravish, ravished, ravishing (16) | **enrapture, enraptured, enrapturing** (carried away with delight): a false friend today, replaced (rules §3.6, lexicon) |
| Christ's glooms (30) | **frowns** (his "glooms" against the world's joys stay a pair) |
| royal / princely King Jesus, my royal Prince, the King's crown | kept ("King" capital as the Classic) |
| the cross (366), the green / perfumed / sweet cross, crosses | kept |
| clay (140: "clay-idol", "clay-heavens", "this clay") | kept (his image of earth and the body) |
| whorishly, harlot, bastards (of the soul's idol-love) | kept (his biblical words; rules §3.8) |

## His central terms (kept, or rendered one way)

| Classic | Modern English | Note |
|---|---|---|
| Kirk (72; "the Kirk of Scotland", "our mother-kirk") | **the Kirk** (capital) for the Church of Scotland, as in Lex, Rex; "kirks" (congregations, buildings) → **churches** | |
| the Covenant, the National Covenant, Protestation, Reformation | kept (capitals as the Classic) | |
| prelates, prelacy, the forbidden / interdicted Lords (the bishops of the High Commission) | kept | his barbs stay |
| Malignants, Papists, Popery, Arminians, Remonstrators, Resolutioners | kept | |
| the Service Book, ceremonies, the High Commission | kept | |
| Communion (the Lord's Supper), a Communion | kept | |
| the Holy Ghost / holy Ghost | **the Holy Spirit** | |
| Jehovah | **Yahweh** (rules §7b) | |
| Catholick (government, church) | **universal** ("his universal government of the world"); Rome's Catholic kept (rules §3.7) | letter 280 |
| exercise (23: "this is my only exercise"; a trial, a burden) | **concern**, **trouble**, **trial** by sense; "exercise of mind" → "spiritual struggle"; bodily exercise stays | his word for an inward trial |
| tentation(s) (9) | **temptation(s)**, **trial(s)** by sense | |
| challenge(s) (51*; conscience's accusations) | **accusation(s)**, **charges**; "inward challenges of conscience" → "inward accusations of conscience" | the Scots sense, Bonar's glossary |
| the prisoner of Christ, Christ's prisoner, bonds | kept ("bonds" = imprisonment) | |
| witness, testimony, suffer for Christ | kept | |
| debt, debtor, bond, surety, summons, decree, appearing in court (his law-court and market images) | kept as images; the Scots law words in them are replaced (dyvour → debtor, cautioner → surety, compear → appear, summonds → summons, decreet → decree, dittay → indictment, wodset → mortgage, frist → credit) | the image stays a law image |
| Providence | kept | |
| Laird (5; "the Laird your husband"), Lady, Lord, Provost, Bailie, Younger, Elder | kept as titles (Provest → **Provost**; Bailiff → **Bailie**, the Scots magistrate) | names of rank (§7b) |

Gendered language stays (man, men, brethren, "a tired traveler", "sons of God").

## The key verses (BSB, adjusted only where he leans on the word)

His Scripture is mostly **allusion woven into his prose**, not quotation: 280 explicit references in Parts I-II, few
repeated, nearly all bare lists ("Luk. 22. 29. Joh. 17. 24. Rev. 3. 21.") after a paraphrase. **An allusion stays his
words in modern grammar, never BSB** (rules §5.3); only words he sets as a quotation (italic in the 1664, or "as it is
written") become BSB, trimmed to what he quotes. Counts: phrase hits (`allusion-counts.tsv`) + explicit references
(`verse-counts.tsv`).

| Verse (hits) | Rendering when quoted | His allusion |
|---|---|---|
| Song 2:5; 5:8 (22) | Song 5:8 BSB: "I am sick with love"; 2:5 adjusted: "for I am sick with love" (BSB "faint"): he leans on "sick" (love-sickness, "sick for Christ") | "sick with love", "lovesick" |
| Song 2:17; 4:6 (15) | "until the day breaks and the shadows flee away" (BSB "Before the day breaks and shadows flee", adjusted: his "until" and "flee away" are his refrain, rules §5.6) | "until the day breaks and the shadows flee away" |
| Rev 19:7-9 (11) | BSB: "the marriage supper of the Lamb"; "the marriage of the Lamb has come, and His bride has made herself ready" | "the marriage supper of the Lamb" |
| Song 5:10 (2 + 3 refs) | "My beloved is white and ruddy, the chief among ten thousand" (BSB "dazzling … outstanding", adjusted: he leans on "white and ruddy cheek" and on "chief") | "white and ruddy", "the chief among ten thousand" |
| Song 5:16 (5) | BSB: "he is altogether lovely" | "altogether lovely" |
| Song 8:6-7 (5) | "Set me as a seal over your heart … love is as strong as death … many waters cannot quench love" (BSB "Mighty waters", adjusted to "many waters", his refrain) | "a seal on his heart, a bracelet on his arm" (letter 30: his image, kept) |
| Song 2:4 (5) | "He has brought me to the banqueting house, and his banner over me is love" (BSB "house of wine", adjusted: he names the banqueting house) | "banqueting house" |
| 1 Pet 1:8 (5) | BSB: "an inexpressible and glorious joy" | **"joy inexpressible and glorious"**: never "joy unspeakable" (today "unspeakable" means too bad to name: a false friend) |
| Rev 21:4; 7:17 (4) | BSB: "He will wipe away every tear from their eyes" | "wipe away every tear" |
| Rev 2:10 (4 + 2 refs) | BSB: "Be faithful even unto death, and I will give you the crown of life" | "faithful unto death", "the crown of life" |
| Exod 3:2 (6) | BSB: "the bush … was not consumed" | "the bush burning and not consumed" |
| Rev 7:14 (6) | BSB: "they have washed their robes and made them white in the blood of the Lamb" | |
| John 17:24 (5 refs) | BSB: "Father, I want those You have given Me to be with Me where I am, that they may see the glory You gave Me" | |
| Isa 54:11 (3 refs) | BSB, trimmed to what he quotes: "afflicted, lashed by storms, without solace" | "tossed with tempest" → "lashed by storms" |
| Matt 11:30 (2) | BSB: "My yoke is easy and My burden is light" | letter 31 |
| Song 2:6 (2) | "His left hand is under my head, and his right hand embraces me" (BSB "right arm", adjusted: his hands) | |
| Song 1:5 (2) | "I am black, yet lovely … like the tents of Kedar" (BSB "dark", adjusted: he leans on "black and sunburnt") | "comely" → "lovely" |
| Song 2:16 (2) | BSB: "My beloved is mine and I am his" | |
| Gal 6:14; Gal 2:20 (2 refs each) | BSB | |
| Lam 3:52 (letter 2) | BSB: "Without cause my enemies hunted me like a bird" (as far as he quotes) | |

Look every quotation up: `python3 .claude/skills/modern-english/scripts/bsb.py "Song 5:10"`. One verse, one rendering
(rules §5.5); LORD in a BSB quotation → `#smallcaps[Lord]`; no "…" inside a quotation (§5.7).

## Scots words and senses (replaced in the text, never glossed)

Counted by `tools/` against a list built from the sample and from **Bonar's own glossary** (1891, ~680 words:
`~/Projects/fgbooks/work/rutherford-letters-modern/bonar-glossary.tsv`; every headword counted in `bonar-counts.tsv` there, which gives Bonar's definition beside it). A word
not in this table: look it up in `bonar-counts.tsv` / `bonar-glossary.tsv`, render it by the plain modern word for
that sense, and list it in the reply. The brief's examples "wot", "ken", "gar", "thole" do not occur in Parts I-II
(0 hits); "lippen" 4, "dow" 48, "cumber" 15, "fain" 33, "bairns" 60.

| Scots (hits in Parts I-II, letters) | Modern English |
|---|---|
| howbeit, how beit (136, 91) | although |
| while (= until) (100 *, 74) | until (where it means until; "while" = during stays) |
| gate (= way) (65 *, 49) | way, road (the gates of heaven / of hell stay gates) |
| bairn(s) (60, 50) | child, children |
| casten (participle) (54, 48) | cast (cast down, cast off) |
| challenge(s) (of conscience) (51 *, 42) | accusations, charges (of conscience); challenge = summon to account |
| dow, dought (= can, could) (48, 35) | can, could ("I dow not" → "I cannot") |
| green, griening (= long for) (44 *, 35) | long for, yearn |
| fy, alace (39 *, 21) | fie, alas |
| bide (36 *, 32) | wait for, endure, stay |
| fain (33, 30) | gladly, glad |
| glooms, gloom (of Christ) (30, 27) | frowns, frown |
| dyvour(s), dyvour-bill (27, 22) | debtor(s), bankrupt(s) by sense; dyvour-bill → bankrupt's bill |
| feckless (26, 23) | worthless, feeble, useless |
| moe (= more) (26, 24) | more |
| watered, overguilded (plated) (24 *, 23) | plated, gilded |
| bud (= bribe) (23 *, 22) | bribe |
| caution, cautioner, cautionry (22 *, 18) | surety, guarantor, suretyship |
| compear, compearance (21, 18) | appear (in court), appearance |
| summonds (21, 18) | summons |
| rue (upon) (19 *, 19) | regret; rue upon → pity |
| frist (18, 16) | credit, delay ("on frist" → on credit) |
| it's like (= it is likely) (17 *, 14) | it is likely, probably |
| my/your/his alone (= by oneself) (16, 14) | alone, by myself / yourself |
| cumber, cumbersome (15, 10) | trouble, burden; troublesome |
| halfer, halver (13, 10) | equal partner, sharer |
| anent, thereanent (12, 9) | about, concerning |
| niffer (11, 11) | exchange, trade, bargain |
| misken (11, 8) | ignore, overlook, disown |
| brae (11, 10) | hillside, slope; up the brae → uphill |
| propine(s) (10, 8) | gift, present (verb: offer, present) |
| meekle, mickle (9 *, 7) | much, great |
| airth, airt (9, 8) | quarter, direction |
| wodset (9, 8) | mortgage |
| busk, buskings (9, 9) | adorn, dress up; finery |
| plenishing (9, 8) | furnishings, possessions |
| washen, ill-washen (9 *, 9) | washed; unwashed |
| marrow, half-marrow, marrowless (8 *, 8) | match, equal; half-marrow → spouse, partner; marrowless → matchless |
| four-hours (8, 7) | afternoon meal |
| dwine (8, 8) | pine away |
| conveen (7, 6) | convene, gather |
| toom (6, 5) | empty |
| sib (6, 6) | related, akin |
| causey (6, 6) | street |
| alongst (6, 6) | along |
| hereaway, thereaway (6, 6) | here (in this world), there |
| moyen (5, 5) | influence, means |
| dittay (5, 4) | indictment |
| by-board (5, 5) | side table |
| roup (5, 5) | auction, sell at auction |
| hing (5, 5) | hang |
| ware, well-wared (= spend) (5 *, 5) | spend, lay out; well spent |
| windlestrae (5, 5) | blade of straw |
| blenk(s) (5, 5) | glimpse(s), gleam(s) |
| wrack (5, 5) | wreck, ruin |
| lippen (4, 3) | trust, rely on |
| fash, fashery (4, 4) | trouble, bother |
| think long (4, 4) | long, grow weary for |
| pickle (4, 4) | grain |
| ingine (4, 4) | genius, wit |
| fairding, faird (4, 4) | paint (cosmetics), disguise |
| flitting, flitten (4, 4) | moving house; moved |
| wit (= know), wist, wot (3, 3) | know, knew; "to wit" → namely |
| decreet (3, 3) | decree, sentence |
| tine, tint (3, 3) | lose, lost |
| daft (3, 3) | foolish |
| dorts (3, 3) | sulks |
| speat (3, 3) | flood |
| wo (adj.) (3 *, 2) | sorrowful, sad ("woe" the noun stays) |
| lowns (3, 3) | rascals, scoundrels |
| swier, dead swier (3, 3) | reluctant, lazy |
| off-fallings (3, 3) | leftovers, scraps |
| uptaking (3, 3) | understanding |
| stot(s) (3, 3) | rebound, bounce |
| leck (3, 3) | leak |
| tarrow (2, 2) | balk, be reluctant |
| stound (2, 2) | pang, sharp blow |
| loof (2, 2) | palm (of the hand) |
| lith (2, 2) | joint |
| packald, paiks (2, 2) | packs, bundles; paiks → blows |
| jouke (2, 2) | duck, dodge |
| outgate (2, 2) | way out, escape |
| timeous, timously (2, 2) | timely, in good time |
| spunk (2, 2) | spark |
| spelk (2, 2) | splint |
| tocher-good (2, 2) | dowry |
| lea, lying-lay (2 *, 2) | fallow ground |
| wersh (1, 1) | tasteless, insipid |
| speir (1, 1) | ask |
| skaith (1, 1) | harm |
| ben (1, 1) | inside, into the inner room |
| binks (1, 1) | benches |
| coldrife (1, 1) | chilly |
| souple (1, 1) | supple |
| fire-flaught (1, 1) | flash of lightning |
| browden (1, 1) | fond of |
| sicker (1, 1) | firm, sure |

Also by sense, from Bonar's glossary (`bonar-counts.tsv` has the counts): **affect** (= love, desire) → love, long for;
**ado** → business, trouble; **back** (v.) → support, help on; **band**, "take band with" → bond, unite with; **beguile**
(n.) → trick, disappointment; **bemisted**, **misted** → lost in a mist (his image kept); **beside** (= apart from,
against) → apart from, contrary to; **block** → bargain; **blind** (n.) → cheat; **board** → table, "the head of the
board" → the head of the table; **borrow and lend with** → have dealings with; **brook** → enjoy; **by-gones** → past
things; **card** → chart; **clap**, "in a clap" → in a flash; **convoy** → accompany; **court**, "no great court" → no
great favor; **cry down** → disparage; **dear** (price) kept; **decourt** → dismiss from court; **draught** → plan,
sketch; **dry** (= reserved) → distant, cold; **ease-room** → resting room; **ebb** (= shallow) → shallow; **empawn** →
pledge; **eye-sweet** → pleasing to the eye; **fast** (= firm) → firm; **fenced** (a court) → opened; **fetch** (a
place) → reach, make for; **fend** → provide; **feared** → afraid; **fond** (4) → foolish; **forlorn** (10; the prodigal)
→ prodigal, lost; **fraught** → cargo, freight; **gone** (= ruined) → ruined, lost; **grammercy** → thank you; **guide**
(= manage) → manage, use; **handfast** → betroth; **hear** (= treat) → treat; **homely** → familiar, intimate; **honesty**
(kindly dealing) → kindness; **hook** → sickle; **jealousy** (= suspicion) → suspicion (God's jealousy stays);
**kindly** (= natural) → natural; **learn** (= teach) → teach; **like** (= likely) → likely; **lightly** (v.) → make light
of; **lust** (v., = desire) → desire; **mean** (= consider; resource) → consider; means; **mind** (= remember) →
remember; **mint** → attempt; **naughty** (6) → worthless; **nice** → hard to please; **nurture** → discipline;
**odds** → difference; **once** (= one day) → one day, sooner or later; **outcast** (n.) → quarrel; **painful** (7) →
painstaking; **plea** → quarrel, lawsuit; **port** → gate; **quarrelous** → quarrelsome; **quick** (13) → living;
**reckon** → think much of; **rest** (= remainder) → rest; **reversion** → right of future possession; **rights** →
title deeds; **rink** → course, race; **room** → place; **sad** (69*; = settled, serious) → sober, solid, earnest by
sense (sorrowful "sad" stays); **salt** (= bitter) → bitter; **sanded** → run aground; **silly** (10) → poor, frail;
**sink** → sewer; **sometimes** (= formerly) → once, formerly; **spill** → spoil, ruin; **spring** (a tune) → tune;
**still** (= always) → always (rules §3.6); **suit** (= woo) → woo; **sundry** → separate, various; **taking** (=
attractive) → attractive; **tell** (= count) → count; **through-other** → mixed up together; **train** (= entice) →
entice; **tree** (= wood) → wood ("the tree of the cross" kept: his image); **tutor** (24, "Tutour": a guardian) →
**guardian** (as Lex, Rex); **voyage** (= journey) → journey; **want** (188) → lack where it means lack (rules §3.12);
**watch-glass**, **night-glass** → hourglass; **well** (= weal) → welfare, good; **whiles** → at times; **white** (the
target) → the bull's-eye; **win** (= reach) → reach, get to; "win away" → escape; **wit** (= know) → know; "to wit" →
namely; **writ** → writing, document.

## False friends (replaced in the text, never glossed)

The rules §3.6 table and the lexicon (`references/false-friends.tsv`) apply. His own, by `tools/ff_counts.py`
(`ff-classic-counts.tsv`, 202 headwords hit; counts in the print's spelling, so "honour", "tutour", "beleeve" forms
are undercounted). Decide by sense in each place.

| Rutherford (hits) | Modern English |
|---|---|
| suffer (193) | **endure, suffer** kept for enduring (most); = allow → **allow** |
| want (177), wants (18) | **lack, lacks, needs** where it means lack (most); want = desire stays (rules §3.12): "I know he will not want you" → "I know he will not do without you" |
| for him (120), for me (86) | kept where read rightly (most: "suffer for him"); "for all he cared" sense only where the lexicon's idiom is meant |
| no more (104), worth (80), large (20), for nothing (19), strange (34) | kept where read rightly (most); strange = remarkable → **remarkable**; strange land/faces kept |
| beside (82) | **besides**; = apart from, against → **apart from**, **contrary to** |
| the creature(s) (124; "the creature" 20) | created things where it means created things ("love other things beside our Lord", "the creature") → **created things**; a creature = a being stays |
| love to (49) | **love for** (a person: "your love to Christ" → "your love for Christ"); "love to do" stays |
| honest (38), honesty (8) | **honorable, faithful, decent** by sense ("this honest cross" → "this honorable cross"; "be honest to your new husband" → "be faithful to your new husband") |
| glass (37) | **mirror**; the hour-glass → **hourglass**; "glass" the material stays |
| credit (36) | **credit** kept for money and trust ("live upon credit"); = reputation → **reputation** |
| stock (26) | **capital**, **store**, **funds** (a merchant's stock he trades on) |
| apprehension(s) (49), apprehend (10) | **perception(s)**, **grasp**, **sense of**; apprehend → **grasp**, **perceive**; = arrest → **arrest** |
| meat (26) | **food** (Scripture's "meat" too, as the BSB) |
| professor(s) (46), profession (21) | **professing Christian(s)**, **profession of faith** (Professors of Christ in Ireland, letter 3's head: "Professing Christians … in Ireland") |
| interest (22), interest in (4) | **share (in Christ)**, **claim**; Christ's interest = **cause** |
| estate (17) | **state**, **condition**; land → **estate** |
| forward (16) | **eager**, **zealous**; direction stays |
| corn (16) | **grain** |
| bowels (16) | **heart**, **tender mercies**, **compassion** ("Christ's bowels" → "Christ's tender heart"; Scripture as the BSB) |
| visitation (16) | **visit** (a friend's, God's kindness) or **trial**, **affliction** (God's judgment) by sense |
| resolve (15) | **answer**, **assure**, **settle** (a doubt) by sense; = decide stays |
| may not (15) | **cannot** where it means cannot (Scots); = must not stays |
| security (13), secure (3) | **complacency, complacent** (careless ease, most); "peace and security within" (letter 32) → "peace and assurance within" |
| own (13), owning (3) (= acknowledge) | **acknowledge**, **stand by** ("own Christ" → "acknowledge Christ") |
| quick (13), quicken (8) | **living**; **make alive**, **revive** |
| jealous (10), jealousy (7) | God's or Christ's jealousy **kept**; = suspicious, suspicion → **suspicious**, **suspicion** |
| engage (17) | **bind**, **pledge**, **commit** |
| commendation(s) (10) | **greetings** ("my hearty commendations to him" → "my warmest greetings to him"); Rom 5:8 sense → **proof** |
| motion(s) (14) | **stirring(s)**, **prompting(s)**; a proposal → **proposal** |
| fairness (9) | **beauty** |
| humiliation (8) | **humbling** |
| charity (8) | **love** |
| confounded (8) | **put to shame** (biblical sense), **thrown into confusion** |
| policy (7) | **statecraft**, **scheming** |
| abroad (7) | **out**, **far and wide**; overseas stays |
| virtue (6) | **power** (Christ's virtue) |
| prevent (6) | **go before**, **anticipate** |
| presently (6), anon | **at once**, **now**; **soon** |
| let (6) (= hinder) | **hinder** |
| conceit(s) (6) | **notion(s)**, **opinion(s)**; "in my own conceit" → "in my own estimation" |
| enlarged (6), enlargement (5) | **set free, freedom** (of a prisoner); a heart enlarged → **opened**, **set free** |
| entertain (7) | **receive**, **welcome**, **treat** |
| admire (5) | **marvel at**, **wonder at** (2 Thess 1:10 as the BSB: "regarded with wonder") |
| wanton (4) | **spoiled**, **willful** (a wanton child), **lustful** (by sense) |
| nice (4) | **hard to please**, **fastidious** |
| lively (4) | **living**, **vivid** |
| stout (3) | **stubborn**, **bold** by sense |
| sensible (3) | **felt**, **aware** |
| awful (3) | **awe-inspiring**, **fearful** |
| discover (7) | **reveal**, **show** |
| conviction(s) (4), convince (6) | **conviction** of sin kept; convince (= convict, refute) → **convict**, **refute** |
| scandal (3) | **offense**, **stumbling block** |
| fancy (3) | **imagine**, **notion** |
| vote (5) | **wish**, **vow** (Latin votum) |
| study (5) | **strive**, **seek earnestly** |
| close (5), close with (3) | **embrace**, **accept** (close with Christ); = secret → **secret** |
| watching (10) | keeping watch (vigils) kept where read rightly |
| parts (8) | **gifts**, **abilities** |
| the stone (11) | the kidney stone only where it is the disease; the stone (rock) stays |
| put off (4) | **disown**, **put away** by sense |
| fall to (4) | **set to**, **begin** |
| espousals (2) | **betrothal** |
| transportation(s) (2) | **rapture(s)**, **being carried away** |
| husbandry (2) | **farm**, **cultivated field** |
| desert (2) (= deserving) | **deserving**, **merit** |
| convenient (2) | **fitting** |
| backward (2) | **reluctant** |
| complacency (1) (= delight) | **delight** |
| civility (1) | **outward decency** (the Puritan sense: morality without grace) |
| bravery, brave (2) | **finery**, **fine** |
| curious (1), cunning (1) | **elaborate**, **skillful** |
| uncomfortable (1) | **comfortless** |
| improve (1) | **make use of** |
| temper (2), passion (2), communicate (3) | **disposition**, **anger**/**suffering**, **impart** (as the rules table) |
| comfortable (= strengthening) | **comforting** (rules §3.5: "my tears comfortable" → "my tears comforting") |
| crabbed (the cross) | kept (still read: harsh, gnarled) |
| unspeakable (joy) | **inexpressible** (above) |
| doubt (= fear) | **fear** where it means fear |
| fie, alas | **shame on** ("Fy upon us" → "Shame on us"); **alas** kept |
| howbeit (136) | **although** |
| yea (as "indeed"), nay | **yes, indeed**; **no**, **rather** |
| betwixt, amongst, whilst, thereof, whereof, withal, -eth, hath, doth, saith | modern forms (rules §2.2, §3.1) |
| therefore, hence, then (at his conclusions) | **kept** (rules §3.10) |
| even (archaic) | rules §3.11: "even to suffer for his name" → "that is, to suffer for his name" |

## Latin, Greek and verse

- **Latin in the letters is rare** (`latin-runs.tsv`): one long passage in a letter to a minister on kneeling at
  Communion (Classic order 198, ~150 words of Latin, with one Greek word πρωτοτυπὸν), and short tags elsewhere
  ("conclamatum est", "id est", "praedicatio Dei & Christi, non laudatio aut benedictio Dei", "Proprium quarto modo").
  Every untranslated Latin run gets **our translation in square brackets** straight after it (rules §8.6; Lex, Rex
  card #282 option 1): one bracket per sentence in the long passage. "id est" → no bracket (dictionary Latin), as
  "etc." Where he translates it himself, nothing is added. Copy Latin and Greek **exactly**, accents included; list a
  suspected misprint, do not mend it.
- **The Latin poem** *Ad Lectorem in Epistolas* (front matter, 16 couplets): the Latin stays as printed; after each
  couplet, in the same block as its second line, our plain English rendering of the couplet in square brackets.
  Not verse of ours, not rhymed.
- **Verse in the letters:** none found in Parts I-II. A hymn or psalm verse he quotes keeps its printed wording
  (rules §1.5).
- **M'Ward's preface** "To the Christian Reader" (~19,600 words) is modernized like the letters, by this glossary.

## Names

- **People:** in the text, one spelling per person, **Bonar's** (`order/bonar-map.tsv`); the Classic's own spellings
  stay in the Classic. Lady Kenmure (Jane Campbell, Viscountess of Kenmure), Marion M'Naught, Robert Cunningham,
  George Gillespie, David Dickson, Robert Blair, John Gordon of Cardoness, the Laird of Earlstoun, Alexander Gordon of
  Knockgray, Lord Lorne (later Argyll), Lady Boyd, John Fleming (Bailie of Leith), William Fullerton (Provost of
  Kirkcudbright).
- **Titles follow the Classic** (rules §7b): Mr. stays Mr. ("Mr" → "Mr."), Master stays Master, "M." → Master;
  Mistress before a name stays; my Lady, my Lord, Lady Kenmure as printed.
- **Places:** today's spelling where only the spelling differs, no bracket (Aberd., Aberden → Aberdeen;
  Kircudbright → Kirkcudbright; St Andrewes → St Andrews; Edinb. → Edinburgh; Card nes → Cardoness). An old place
  name that is a different name today keeps it, with today's in brackets (rules §8.7: "Norliche \[Northleach\]");
  none found in Parts I-II (Anwoth 39, Aberdeen 238, Kirkcudbright 8, St Andrews 28, Galloway 14, Holywood, Ayr,
  Leith, Earlstoun, Knockgray, Knockbrex, Ardwell, Rusco, Craighall all still bear their names). Part III's places
  are checked at stage 2. Zion / Sion → **Zion**; Babylon, Rome kept.
- Biblical names in the BSB's form (Elias → Elijah, Esay → Isaiah).

## You and you⁺

Every plural you / your / yours / yourselves is marked `you#super[+]` (rules §4.2), inside quotations too (§4.5).

- **His "ye" and "you" to one person are singular** (the polite singular of 1630s Scots and English): Lady Kenmure,
  Marion M'Naught, a minister, a laird. Plain **you**, no mark. This is most of the book.
- **Plural:** a letter to more than one person (Classic order 2 "To his Parishioners", 3 "To the … Professors of
  Christ … in Ireland", 283 "To his reverend and dear Brethren": plural throughout; Part III has more), "you and your
  husband", "you all", "all of you", "ye who …" to a group, Scripture's "ye", and a word to the addressee's household.
  Mark each.
- "thou" (rare: to God, to his own soul, in Scripture) → you, unmarked.
- A general "you" (= anyone) is plain.

## Glossary gaps

Recurring words a drafter renders that are not here: list them in the reply with the rendering used; stage 3 settles
one form for the book, and adds it here.
