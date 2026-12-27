# Editorial settings for Gill, Song of Solomon.
import layout
T = "{http://www.tei-c.org/ns/1.0}"
DROP_CAP_CASE = True
EXPAND_ETC = True         # "&c." -> "etc.", as on the rest of the shelf (editor 12-20)

def LAYOUT(root):
    divs = layout.top_divs(root)
    return [{"file": "song-of-solomon.typ", "title": "Song of Solomon", "parts": layout.sections(d)} for d in divs[:1]] + \
           [{"file": f"song-of-solomon-{k}.typ", "title": f"Song of Solomon {k}", "parts": layout.sections(d)} for k, d in enumerate(divs[1:], 1)]

EPUB = {"title": "Song of Solomon", "author": "John Gill", "file": "song-of-solomon.epub"}
PRINT = ["song-of-solomon.typ"]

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
SPELLING = {"sleight": "sleight", "vates": "vates", "unrighteousnesses": "unrighteousnesses", "jesse": "Jesse", "booz": "Booz", "ammonitess": "Ammonitess", "jona": "Jona", "lv": "lv",
            "nagge": "Nagge", "nachor": "Nachor", "elisaie": "Elisaie", "eliseus": "Eliseus", "similie": "simile", "risee": "risee", "grie": "grie", "al": "al",
            "hese": "hese", "rege": "rege", "righteousnesses": "righteousnesses", "uncleannesses": "uncleannesses", "sampson": "Sampson", "polyglott": "polyglott"}  # names, P5; P7: names of John 3 and 4:27
SPELLING.update({w: w.capitalize() for w in "acte argonautes briges cale cataractes chares danae doe dynastes euarestus gades iera ion isidore littorales orationes myrrhe saches salmone sandes hillell".split()})
SPELLING.update({"cv": "cv", "carcases": "carcases"})  # P9: names of Acts; Psalm cv.
SPELLING.update({"bee": "bee"})   # P11: the insect, not "be"
KEEP_DOUBLED_ETH = True   # committeth, untie, Joses stay (colophon, 12-21); on for every new book

# P20 (12-22): the second half of a word divided over a page break ("communica-/tive", "thank-/ful") is not an old spelling of its own
SPELLING.update({"tive": "tive", "ful": "ful"})

# old spellings the machine list does not know yet (Isaiah, 12-23)
SPELLING.update(dict(x.split(">") for x in """battel>battle battels>battles sycomore>sycamore sycomores>sycamores eccho>echo friers>friars chuseth>chooseth falshoods>falsehoods
 milstones>millstones waggons>wagons villany>villainy controuled>controlled cooly>coolly cholic>colic chymists>chemists almanack>almanac atchievements>achievements stilness>stillness
 saphire>sapphire saphires>sapphires inthroned>enthroned inclose>enclose centinels>sentinels loathsomness>loathsomeness enflaming>inflaming hinderances>hindrances descendents>descendants
 descendent>descendant pransing>prancing bullrush>bulrush flaggon>flagon disanul>disannul inchanting>enchanting inchantment>enchantment faln>fallen fixt>fixed sheding>shedding turbant>turban
 ministring>ministering incontestible>incontestable inlightened>enlightened matts>mats antedote>antidote oaker>ochre plaistered>plastered potsheard>potsherd potsheards>potsherds rhiming>rhyming
 rapin>rapine streighten>straiten streightened>straitened streightens>straitens streights>straits cloaths>clothes offsprey>osprey evenesses>evennesses extracter>extractor champain>champaign
 casia>cassia drinesses>drynesses denuntiations>denunciations burthens>burdens burthen>burden cloke>cloak beckning>beckoning becken>beckon avaritious>avaricious embassadors>ambassadors embassador>ambassador embassage>embassy enflamed>inflamed grashoppers>grasshoppers grashopper>grasshopper ideots>idiots incircled>encircled inclosure>enclosure indearing>endearing lightned>lightened musick>music plaister>plaster schismaticks>schismatics hereticks>heretics watry>watery physick>physic publick>public dunghils>dunghills dunghil>dunghill fitt>fit lingring>lingering recal>recall wandred>wandered wandrings>wanderings wandring>wandering satyrical>satirical hobling>hobbling yern>yearn yerned>yearned yerning>yearning archbishoprick>archbishopric bishoprick>bishopric""".split()))
# the same for Jeremiah (12-23); halves of words divided over a page break and names stay
SPELLING.update({"tice": "tice", "lages": "lages", "lage": "lage", "snite": "snite"})
SPELLING.update(dict(x.split(">") for x in """babling>babbling batchelors>bachelors cuckow>cuckoo glewed>glued sope>soap allum>alum lanthorn>lantern gugling>guggling phrensy>frenzy penn>pen fansied>fancied
 frightned>frightened hainousness>heinousness leudness>lewdness noisomness>noisomeness marr>mar driness>dryness motly>motley risquing>risking surprizingly>surprisingly visiters>visitors
 injoin>enjoin ingraven>engraven inclosers>enclosers inclosing>enclosing enclining>inclining substraction>subtraction woful>woeful forborn>forborne backsliden>backslidden liquified>liquefied
 dextrous>dexterous apostatised>apostatized pransings>prancings clipt>clipped defraid>defrayed cashire>cashier behoves>behooves reconcileable>reconcilable housholdgoods>household-goods
 chears>cheers aking>aching teized>teased suspence>suspense sirname>surname putrify>putrefy prophaning>profaning gulph>gulf plowmen>plowmen compleated>completed""".split()))
# ezekiel
SPELLING.update(dict(x.split(">") for x in """ancle>ankle ancles>ankles brouse>browse cabbin>cabin caterpillers>caterpillars chimnies>chimneys cropt>cropped drest>dressed despightful>despiteful fansy>fancy fansies>fancies fansying>fancying fouly>foully
 gallies>galleys grosly>grossly hastning>hastening hight>height hutts>huts inchanted>enchanted pourtray>portray pourtraying>portraying pourtrayed>portrayed shrowd>shroud secresy>secrecy satyrizing>satirizing sollicit>solicit sheards>shards
 turky>turkey unsheath>unsheathe ascendent>ascendant acknowledgements>acknowledgments merchandized>merchandised housholdfurniture>household-furniture battelarray>battle-array churchstate>church-state sheprophets>she-prophets swadled>swaddled
 cieling>ceiling ruines>ruins patrole>patrol threatnings>threatenings vallies>valleys mizen>mizzen intrusted>entrusted exstacy>ecstasy enterprizes>enterprises downfal>downfall deficiences>deficiencies straitned>straitened""".split()))
# daniel
SPELLING.update({"mendes": "Mendes", "comme": "comme", "laudes": "laudes", "fittest": "fittest"})
SPELLING.update(dict(x.split(">") for x in """oneirocriticks>oneirocritics pluckt>plucked teddered>tethered incroaching>encroaching frolicks>frolics mathematicks>mathematics streights>straits strengthned>strengthened substracting>subtracting substracted>subtracted tunick>tunic remembring>remembering politick>politic""".split()))
# hosea
SPELLING.update(dict(x.split(">") for x in """aked>ached annise>anise baulk>balk controuled>controlled fantasm>phantasm frensies>frenzies inraged>enraged incloses>encloses smalness>smallness yern>yearn dovehouse>dove-house potcompanions>pot-companions holyday>holiday rabdomancy>rhabdomancy loathsomness>loathsomeness""".split()))
# joel
SPELLING.update(dict(x.split(">") for x in """asswaging>assuaging caterpiller>caterpillar catterpiller>caterpillar checquered>checkered wonderously>wondrously""".split()))
# amos
SPELLING.update(dict(x.split(">") for x in """ingendring>engendering oker>ocher matrass>mattress matrasses>mattresses vermine>vermin buffetted>buffeted sycomore>sycamore""".split()))
# obadiah
SPELLING.update(dict(x.split(">") for x in """cruise>cruse champain>champaign""".split()))
# jonah
SPELLING.update(dict(x.split(">") for x in """deafning>deafening plantane>plantain""".split()))
# micah
SPELLING.update(dict(x.split(">") for x in """catholicks>catholics scriech>screech jackalls>jackals cieled>ceiled""".split()))
# nahum
SPELLING.update(dict(x.split(">") for x in """brickkilns>brick-kilns pranse>prance ratling>rattling inriching>enriching""".split()))
# habakkuk
SPELLING.update(dict(x.split(">") for x in """atchievements>achievements characteristicks>characteristics journied>journeyed scrowl>scroll scymiter>scimitar prole>prowl glitering>glittering incompassed>encompassed""".split()))
# zephaniah
SPELLING.update(dict(x.split(">") for x in """fansy>fancy fansied>fancied humanely>humanly pinacles>pinnacles watry>watery noisomness>noisomeness""".split()))
# haggai
SPELLING.update(dict(x.split(">") for x in """ciel>ceil embarassed>embarrassed embassador>ambassador fansies>fancies battels>battles""".split()))
# zechariah
SPELLING.update(dict(x.split(">") for x in """grizled>grizzled nusances>nuisances moats>motes secresy>secrecy streights>straits pluckt>plucked hereticks>heretics oneirocriticks>oneirocritics turbant>turban inclosure>enclosure embassadors>ambassadors""".split()))
# deuteronomy
SPELLING.update(dict(x.split(">") for x in """talness>tallness dwels>dwells elswhere>elsewhere lothed>loathed lothing>loathing inchants>enchants implyed>implied harrass>harass lanthern>lantern couragious>courageous relicks>relics tunicks>tunics thorow>through pennyless>penniless aul>awl stept>stepped stopt>stopped stupifying>stupefying decyphering>deciphering enquirest>inquirest burthened>burdened champain>champaign inforcing>enforcing antilope>antelope""".split()))
# joshua
SPELLING.update(dict(x.split(">") for x in """battel>battle leudness>lewdness secresy>secrecy driness>dryness falshoods>falsehoods smalness>smallness centinels>sentinels merchandizes>merchandises stoney>stony accessaries>accessories bely>belie""".split()))
# judges
SPELLING.update(dict(x.split(">") for x in """indispensible>indispensable parlayed>parleyed rasor>razor teazing>teasing unweildy>unwieldy ancle>ankle pransed>pranced pranse>prance grashoppers>grasshoppers insnared>ensnared embarassed>embarrassed ferule>ferrule descendents>descendants descendent>descendant tranquility>tranquillity""".split()))
# 1samuel
SPELLING.update(dict(x.split(">") for x in """cheared>cheered bruitish>brutish feasable>feasible averdupois>avoirdupois preceeding>preceding ambassy>embassy encountring>encountering battle-aray>battle-array battlearay>battle-array rere>rear""".split()))
# psalms
SPELLING.update(dict(x.split(">") for x in """angred>angered asswage>assuage banquettings>banquetings chastizes>chastises clamourous>clamorous cognisance>cognizance encline>incline extasy>ecstasy imbitter>embitter incamp>encamp inchant>enchant instructers>instructors intangled>entangled intitles>entitles intitling>entitling inventers>inventors prophecied>prophesied reproveable>reprovable mowen>mown slipt>slipped straitning>straitening strengthning>strengthening subtil>subtle sattest>satest thundrings>thunderings tygers>tigers uncontrolable>uncontrollable weakned>weakened withold>withhold burdensomness>burdensomeness chastned>chastened chastning>chastening chastnings>chastenings compleats>completes copyer>copier corruptors>corrupters ecchoed>echoed havocks>havocs hearkned>hearkened idolators>idolaters insnaring>ensnaring intitle>entitle inveloped>enveloped murthers>murders noisom>noisome nusance>nuisance perversly>perversely practises>practices shriking>shrieking sheard>sherd skreens>screens smoaky>smoky vulcanos>volcanoes weakning>weakening whisp>wisp wonderous>wondrous choaks>chokes voluntier>volunteer poized>poised chace>chase reconcileable>reconcilable millenium>millennium jailer>jailer""".split()))
# proverbs
SPELLING.update(dict(x.split(">") for x in """becken>beckon brightning>brightening depretiating>depreciating disspirited>dispirited distributer>distributor falshoods>falsehoods frolicks>frolics housewifry>housewifery incircled>encircled incroach>encroach indispensible>indispensable inriching>enriching intitle>entitle intitles>entitles intrust>entrust invironed>environed judgement>judgment judgements>judgments leach>leech leaches>leeches lightneth>lighteneth lothing>loathing mimicks>mimics mispends>misspends oeconomy>economy oeconomics>economics lattess>lattice lattes>lattice inriched>enriched sympathise>sympathize pedlar>peddler perversly>perversely sympathises>sympathizes sympathising>sympathizing stupifying>stupefying surloin>sirloin teazed>teased woful>woeful bellyfull>bellyful beach>beech cloke>cloak counsellers>counsellors causless>causeless cloaths>clothes cloathing>clothing""".split()))
# ecclesiastes
SPELLING.update(dict(x.split(">") for x in """loadstone>lodestone frolicksome>frolicsome aukward>awkward sensless>senseless panegyricks>panegyrics granados>grenades unfrustable>unfrustrable huzza’d>huzzaed""".split()))
# song-of-solomon
SPELLING.update(dict(x.split(">") for x in """fragant>fragrant cheared>cheered strengthned>strengthened boney>bony fauns>fawns earings>earrings jessamin>jessamine bridemaids>bridesmaids ribbands>ribbons""".split()))

# the house style for Scripture references ("Rom. x. 16." -> "Rom 10:16"), put on as the last step of the build
REFSTYLE = {"chains": True, "here": "Song of Solomon"}
