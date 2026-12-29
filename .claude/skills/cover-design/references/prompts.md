# Image-generator prompts (ChatGPT image)

Each prompt has three paragraphs: the subject, the composition, the style.
Keep the composition and style paragraphs as they are; write the subject from
the book's own image. Ask for portrait 2:3 at the largest size offered.

## The two fixed paragraphs

Composition (adjust the subject's place, keep the bands):

```
Composition: tall portrait, 2:3. The [subject] sits in the middle of the
image, slightly below centre. The top third is open, empty sky with almost
nothing in it, because a title will go there. The bottom sixth is plain
ground with little detail, because a small emblem will go there. No other
objects, no people [unless the subject is a person], no animals.
```

Style:

```
Style: 19th-century steel engraving, light and open: fine black ink linework
with sparing cross-hatching, mostly white paper, shading only where needed to
show form, in the manner of Victorian book illustration, black ink on plain
white paper, crisp lines. No colour, no grey wash, no glow, no paper texture,
no vignette shading, no border, no text, no signature.
```

If it comes back heavy: add "lightly drawn, at least two-thirds of the image
white paper". Light, fire and smoke: "drawn only with fine engraved lines,
the paper left white at its centre".

## Prompts that were used

**All of Grace** (Spurgeon ch. 1: "a fountain by the wayside ... a cup near
to it by a little chain"):

```
A humble Victorian wayside drinking fountain set into an old stone wall beside
a dusty country road: a plain stone basin with a simple carved surround, a
spout pouring a thin, steady stream of clear water into the basin, which is
brimming and running over its lip. An iron drinking cup hangs beside the spout
on a little chain, waiting. A hot, still summer day, strong sunlight and short
shadows; a few weeds and wildflowers at the foot of the wall; the road
stretching away behind into the distance. No people.
```
(It came back with mismatched pillars; one edit: "Make the two stone pillars
on either side of the arched niche identical in height and width, with their
capitals level, and the arch springing evenly from both. Change nothing
else.")

**Precious Remedies** (Brooks: "the shield of faith, whereby you shall be
able to quench all the fiery darts of the devil"), the version that worked
after two too busy:

```
A plain kite-shaped shield standing upright on its own, its point set into
bare ground, its face bearing a simple cross. A single arrow is stuck in the
face of the shield, its head buried in the wood, its feathers outward; the
fire on it has gone out, and one thin thread of smoke rises from where it
struck, straight up into still air. The shield is old and worn but whole: a
few scratches, no holes, no cracks. Nothing else: no other arrows, no rocks,
no figures. Still, quiet, the moment after: the dart quenched, the shield
unmoved.
```

**Pilgrim's Progress** (the opening: rags, book, burden; "Do you see yonder
shining light?"):

```
A lone man seen from behind, standing at the near edge of a very wide, open
field: he is clothed in rags, a book open in one hand, and a great burden
bound upon his back, heavy enough to bow his shoulders. His face is turned
away from us and from a small, poor house and cottage roofs just behind him at
the far left edge. Across the field, very far off on the low horizon, stands
a small wicket gate in a long hedge, and above it a single shining light,
drawn as fine rays of engraved lines spreading softly through the sky. A
faint footpath leads from his feet toward it. Vast, quiet, hopeful: the whole
journey ahead of him.
```
(Check: the burden must be a roped bundle, not a backpack; no second figure.)

**The Crook in the Lot** (Boston: "the mountains and the valleys ... the
heights and depths ... in the lot"; "as the morning follows the night"; "the
footsteps of the flock"; the Ettrick hills of an earlier vector design the
editor liked):

```
The rounded, treeless sheep hills of the Scottish Borders at first light,
range behind range receding into the distance. In the foreground a deep,
narrow valley still lies in shadow, its floor dark and quiet. Beyond it, the
sun is just rising behind the farthest hills: drawn only with fine engraved
lines, its light spreads softly up into the sky and down the far slopes,
which are already lit. On the near hillside, at the right, a single shepherd's
crook stands planted upright in the turf, leaning very slightly, its curved
hook clear against the sky. Far off on a middle slope, a small flock of sheep
walks in a thin line along a winding sheep-track, very small. Still, hushed,
the moment the night gives way to morning.
```
(The crook came back as a jointed walking cane; one edit, the staff selected:
"Redraw only the staff standing in the hillside as a traditional shepherd's
crook: one long, plain, slightly irregular wooden staff, the same thickness
all the way up with no joints, rings or bands, rising to a wide, open hook at
the top ... not a tight, closed cane handle. Keep its height, position and
slight lean exactly as they are ... Change nothing else.")

**Grace Abounding** (Bunyan §53-55: "on the sunny side of some high
mountain ... a wall that did compass about this mountain ... a narrow gap,
like a little doorway in the wall"; §37's "three or four poor women sitting
at a door in the sun"). A first, distant version lost the women ("too small,
so it gets lost"); the version used comes from close by:

```
Seen from close by, a few paces from a plain dry-stone wall, chest high, that
runs across the whole picture. Straight ahead, slightly left of centre, the
wall has one narrow gap, no wider than a little doorway, with a worn path of
snow running up to it from our feet. Just beyond the wall, on the lower slope
of a high, rounded mountain, three or four poor seventeenth-century country
women sit together on the grass in full warm sunlight, close enough to see
clearly: plain long dresses, simple white caps and shawls, one with her hands
folded, one leaning toward the others as she speaks, all at rest and talking
together. Behind them the sunlit mountainside rises steeply, its top cropped
by the picture. On our side of the wall it is cold and wintry: snow on the
ground, a few frost-bitten tufts of grass, one bare thorn bush at the right
edge, and low dark cloud only at the far left edge. The light falls on the
women and the mountain, drawn only with fine engraved lines; our side lies in
shadow. No figure on our side of the wall. Still and quiet: the cold outside,
the sun within, and the one narrow way in.
```
(Two edits for the hands, the hands only selected. The first asked for "her
other hand in her lap" for the woman resting her chin on one hand and got a
third hand under her elbow; never ask for both hands of a figure whose one
arm is already in use. The second: "...she rests her chin on one hand; her
other arm and hand are hidden under her shawl, so no second hand shows
anywhere below her elbow or in her lap ... Change nothing else.")

Colouring (Grace Abounding), on the approved engraving, whole image; the
colour only is used, by `art/transfer.py`:

```
Hand-colour this engraving as a Victorian colourist would, with soft
transparent watercolour washes laid under the black lines; keep every line
exactly as it is and change nothing in the drawing. A clear winter morning:
pale blue sky overhead, warming to soft gold low behind the mountain. The
mountain in full sun: its upper slopes warm gold and russet heath with
patches of purple heather, the rocks warm grey, the left flank in cool
violet shadow, the lower slopes and the trees fresh green. The four women
in the sun: one shawl madder red, one indigo, one moss green, one russet,
skirts warm grey-brown, caps white, faces and hands a natural light skin
tone. The stone wall cold grey, its snow white. Our side of the wall in
shadow: the snow pale blue, the grass tufts and the thorn bush cold brown.
Colours clear but gentle, the white of the paper still showing through;
no new lines, no texture, no border, no text.
```

**God Glorified in Man's Dependence** (Edwards: "that River of water of life,
that proceeds from the throne of God and the Lamb", Rev 22:1), 2026-11-15. A
moon first ("as the moon and planets are bright by the Sun's light") came back
with its light inverted (dark side hatched, lit crescent a bare outline); in one
ink, light is blank paper, so a picture that is all light fails. The river:

```
A single clear river winding toward the viewer through a quiet open valley,
its source out of sight beyond a distant rise where the sky is brightest, the
light coming from behind that rise. Low grassy banks, two or three small trees
on the banks, the water drawn with fine horizontal engraved lines and calm
reflections. No buildings, no bridges, no people, no boats.
```
It came back with no light at the source; an edit, the far hills and sky selected:
```
Behind the farthest hills, where the river comes from, add a soft radiance of
light rising from beyond the horizon, drawn only with fine engraved lines
radiating outward, the paper left white at its centre, as if the river's
source were in that light. Change nothing else.
```
The rays came faint; `art/tint.py` darkens them under a feathered mask.
**Religious Affections** (Edwards, Part II, xii: "'Tis the mature fruit which
comes afterwards, and not the beautiful colors and smell of the blossom, that we
must judge by"), 2026-11-15:

```
One apple bough in spring, reaching in from the right, thick with open
blossoms and buds, and among them two or three tiny green apples just setting
where blossoms have fallen. A few fallen petals below. No tree trunk, no
background.
```
The fruit came back with tall star-shaped crowns (pomegranates); an edit, the
three fruits selected:
```
Redraw these three small fruits as young apples just setting after the
blossom: round and smooth, with only a tiny dried tuft of sepals at the tip,
not a tall crown. Same size, same engraved style. Change nothing else.
```
A plate whose drawing reaches its left edge goes in from the spine fold (the
editor: keep art clear of the fold); `art/tint.py` whitens the generated
paper (not quite white) so the plate's paper is exactly the ground.

**The Surest Way of Thriving** (Thomas Gouge, quoting Hammond: "money here like
the widow's oil, the more 'tis poured out, the more it doth increase"), 2026-11-15.
Bread on the waters did not excite the editor, a cruse pouring by itself was "too
abstract"; the scene, written to 2 Kings 4:4-6 (the first try had the door open,
against v. 4):

```
Inside a plain, humble room of an old Eastern house, its heavy wooden door
shut and barred, a poor widow kneels on the floor pouring oil from a small
earthen pot into a large clay vessel. Borrowed vessels of many shapes stand
around her; those already full are set aside against the wall, and her elder
son, a boy of about twelve, carries one more empty jar toward her while his
younger brother stands by the door watching. Soft light falls from a small high
window onto the stream of oil. Calm and quiet, the room simply drawn.
```
Coloured by ChatGPT, its colour then transferred under the approved lines:
```
Hand-colour this engraving as a Victorian colourist would, with soft
transparent watercolour washes laid under the black lines; keep every line
exactly as it is and change nothing in the drawing. A quiet afternoon inside a
humble room of an old Eastern house. The plaster walls warm cream and pale
ochre, a little cooler in the corners; the floor warm sandy stone. A shaft of
soft golden light falls from the small high window across toward the widow.
The heavy door and its bar old weathered wood, warm grey-brown. The widow's
mantle and headcloth a faded indigo blue, her robe beneath it a soft
grey-blue, her face and hands a natural warm skin tone. The elder boy's tunic
undyed linen, oatmeal, his headband faded madder red; the younger boy's
tunic a pale linen white with a little warm shadow. All the jars terracotta
clay in slightly varied warm reds and browns; the jars set against the wall
full to the brim with golden olive oil; the stream of oil she pours a clear
shining gold. Colours clear but gentle, the white of the paper still showing
through; no new lines, no texture, no border, no text.
```

**Morning and Evening** (Spurgeon, 2026-12-07, card #243: "The morning is the gate of the
day", Preface). Two paperbacks and a combined ebook from one scene: the gate open at dawn
(Morning by Morning), shut at night (Evening by Evening), and one day east to west (the
ebook). A first try with hedges, a cartoon sun with ruled rays and a bird was rejected as
congested ("GPT kind of sucks at suns"); the editor asked for a large fence, mountains close,
the astronomy behind them. The engraving:

```
A wide, open wooden farm gate standing open in a long, sturdy post-and-rail
fence that crosses the whole picture from side to side. The gate swings open
toward the viewer, inviting the eye through it along a short grassy track.
Close behind the fence, steep mountains rise near at hand, their ridgeline
strong and simple against the sky, a few rocks and scattered pines on the
lower slopes. Nothing else: an open, quiet, uncluttered scene with plenty of
space.

Composition: tall portrait, 2:3. The gate sits in the middle of the image,
slightly below centre; the mountain ridge runs across a little above the
middle. The top third is completely empty sky, with no sun, no moon, no stars,
no birds and no clouds, because a title and sky will be added there. The
bottom sixth is plain grass with little detail, because a small emblem will
go there. No people, no animals, no buildings.

Style: 19th-century steel engraving, light and open: fine black ink linework
with sparing cross-hatching, mostly white paper, shading only where needed to
show form, in the manner of Victorian book illustration, black ink on plain
white paper, crisp lines. The sky left pure white paper. No colour, no grey
wash, no glow, no light rays, no paper texture, no vignette shading, no
border, no text, no signature.
```

The braces must run from the bottom of the hinge post up to the latch end (the first try had
them backwards). Gate edits, the leaves selected (each redraws the whole picture a little:
same composition, trees and hatching differ in detail):

```
Redraw these two gate leaves closed: the two leaves swung shut so they meet in the middle of the
opening, each still hung on its own post on the same hinges, the path running up to the closed
gates. Each leaf keeps five rails and one diagonal brace running from the bottom of its hinge post
up to the top of its latch end. An iron latch where the two leaves meet. No post, stake or upright
in the middle of the opening: the two leaves meet each other. Same engraving style and line weight
as the rest of the picture. Change nothing else.
```
```
Redraw this gate leaf closed: swung shut across the right half of the opening, in line with the
fence, still hung on its own post on the same hinges, its free end standing free in the middle of
the opening with a small iron latch on it. No post, stake or upright in the middle of the opening.
Five rails and one diagonal brace running from the bottom of its hinge post up to the top of its
latch end. The left gate stays wide open. Same engraving style and line weight as
the rest of the picture. Change nothing else.
```
That put a stake in the middle; "no post in the middle" on its own made ChatGPT open the gate
again. What worked: the stake alone selected on that try,
```
Remove this short post from the middle of the opening. The closed gate's own end stays as it is, its free end standing in the opening with nothing beside it, held shut by an iron drop bolt running down from its lower rail into the ground. Show the grass and path behind where the post was. Change nothing else.
```

Colour: ChatGPT colours far better than Claude's tint ("you're weak at colors"), and here its
colouring is used as it is, no transfer (there is no approved line copy of the edited
versions). The dawn and evening colourings came back on the wrong gates; the gates were then
edited on the coloured pictures, selected only:
```
Hand-colour this engraving as a Victorian colourist would, with soft transparent watercolour
washes laid under the black lines; keep every line exactly as it is and change nothing in the
drawing. Early morning just before sunrise, the sun still hidden behind the mountains: no sun, no
rays, no light beams. The sky pale clear blue overhead, warming through soft cream to a warm gold
and apricot glow low along the ridge. The snowy peaks catching the first light, their tops a
delicate rose-gold, the shadowed faces cool blue-violet. The lower slopes and hills fresh
green-grey, the pine trees deep green, the rocks warm grey. The fence and gates weathered silver-grey
wood with warm brown in the shadows, the iron hinges dark. The path pale sandy earth, the grass
tufts dewy green. Colours clear but gentle, the white of the paper still showing through; no new
lines, no stars, no moon, no birds, no texture, no border, no text.
```
```
Recolour this picture for late evening, the sun long set; keep every line, the gates and the
mountains exactly as they are, and keep the same soft hand-coloured watercolour style. No sun, no
rays, no light beams. The sky a deep clear night blue overhead, lightening to a dusky violet and a
last faint rose afterglow just above the ridge. Leave the sky clean and even: no stars, no moon, no
clouds. The snowy peaks in cool moonlit blue-grey, a little lighter on their upper faces. The hills
dark blue-green, the pines deep green-black, the rocks slate grey. The closed gates and fence
weathered wood in cool grey-brown, the iron latch and hinges dark. The path and grass in soft blue
shadow. Colours deep but still transparent, the lines clearly readable everywhere; no new lines,
no texture, no border, no text.
```
```
Close these two gates: swing both leaves shut so they meet in the middle of the opening, each still hung on its own post on the same hinges, an iron latch where they meet. Each leaf keeps five rails and one diagonal brace running from the bottom of its hinge post up to the top of its latch end. No post, stake or upright in the middle. Same lines and the same evening colours as the rest. Change nothing else.
```
```
Open these two gates: swing both leaves wide open toward the viewer, each still hung on its own post on the same hinges, the path running through the open gateway. Each leaf keeps five rails and one diagonal brace running from the bottom of its hinge post up to the top of its latch end. Same lines and the same morning colours as the rest. Change nothing else.
```
The ebook's, on the left-open, right-shut drawing:
```
Hand-colour this engraving as a Victorian colourist would, with soft transparent watercolour
washes laid under the black lines; keep every line exactly as it is and change nothing in the
drawing. One sky passing from morning on the left to night on the right, as if the whole day were
seen at once. On the left, dawn: pale blue overhead warming to gold and apricot low along the
ridge. Across the middle, over the highest peak, a soft dusk of rose and lavender. On the right,
night: deep clear blue overhead, a little violet near the ridge. The change smooth and gradual
across the whole width, no hard edges or bands. No sun, no rays, no light beams, no stars, no
moon, no clouds. The land follows the sky: the left side's snow and hills in warm morning light,
rose-gold tops and fresh green-grey slopes, the open left gate weathered silver-grey wood; the right
side's snow and hills in cool blue-grey shadow, the closed right gate cool grey-brown. Colours
clear but gentle, the white of the paper still showing through; no new lines, no texture, no
border, no text.
```
No stars or moon in any prompt: they are laid on afterwards from their real places
(`art/stars.py`, RA/Dec to altitude and azimuth from London; `--setting` for a west-facing
sky, `--dark-only` for a sky that runs from day to night, `--clear` boxes so no star sits
behind the type; `art/venus.py` for the morning star).

## Marks and devices: woodcut, not engraving

Fine hatching fills in at a quarter inch, so the press's marks are woodcut
weight: white cut from a solid black roundel, few bold shapes, water as solid
bands, never dashes ("dashes read as a sprinkler"; a plain post with knobs
read as a fire hydrant). No lettering in the image; words are set in type.
The seal that was chosen:

```
A printer's device in the manner of 16th-century woodcut printers' marks: a
solid black roundel with a white fountain cut out of it, perfectly
symmetrical, seen straight on. A wide, shallow lower basin on a short
pedestal; a stout baluster column rising from its centre to a small upper
bowl. From the top a single jet of water rises and falls back in two smooth,
solid, unbroken streams, one to each side, curving down into the lower
basin. A plain cup hangs on a short chain from the centre of the lower
basin's front rim, directly below the column. A thin white ring just inside
the edge of the black roundel.

Few, bold shapes with plenty of black between them; the water drawn as
solid white bands, never dashes, drops or dotted lines. It must read clearly
as a fountain when printed a quarter of an inch tall.

Style: hand-cut woodcut, white cut out of solid black, with the slightly
irregular edges of a cutting knife; only a few cut lines of shading on the
bowls. Pure black and white, no grey, no gradients, no hatching, no
stippling, no texture. No text, letters, banners, people, animals or faces.
```

To keep a second image matching the first (the device's fountain), upload
the first with the prompt: "Using the fountain in the attached image as the
model ...". Pure black-and-white marks trace cleanly:
`magick IN -colorspace gray -filter Lanczos -resize 300% -blur 0x1.2 -threshold 50% bw.pbm`
then `potrace -s --turdsize 20 --alphamax 1.1 --opttolerance 0.3`.

**Christian Economy** (Perkins, 1609; the title page's verse, Prov. 24:3,
"Through wisdom is an house built"), first try, used as it came (2026-10-25):

```
A modest English family house of about 1609, standing on its own: two storeys
of timber-framed walls on a low stone base, a steep tiled roof with one gable
facing us, a single brick chimney with one thin thread of smoke, a plain
oak door in the middle with a small porch, and leaded casement windows on
both floors. The house is sound and well kept, newly finished, its walls
straight and its roof true. A short path leads to the door between low
hedges; a single small tree stands beside the house. A quiet, still morning.
No people.
```
(The house filled more of the height than a four-line title block allows;
the plate is set 0.42in low, which puts the seal on the garden path. Ask for
"the house small in the lower half" when the title is long.)

**A Divine Cordial** (Watson, To the Reader: "I would prescribe them to take
now & then a little of this Cordial"), asked for simple, not highly detailed;
used as it came (2026-11-08), then hand-tinted (art/tint.py):

```
A small seventeenth-century apothecary's cordial bottle standing alone on a
plain table top: a round-bellied glass phial with a short narrow neck, stopped
with a cork, a square of paper tied over the cork with a loop of string, the
bottle about half full of a clear cordial. A simple, quiet object, plainly
drawn, with only a little detail: the curve of the glass shown by a few lines
and one small highlight, no pattern or lettering on the bottle, no label.
```
(With the fixed composition and style paragraphs, plus "Simple and
uncluttered, lightly drawn, at least two-thirds of the image white paper".)

**The Gospel Minister's Maintenance Vindicated** (Keach, 1 Cor 9:7 with Isa 5:1-2: "The
plants are the Lord's, but he useth ministers' hands in the planting of them"; the ox of
1 Cor 9:9 set aside by the editor, a verse twisted today to defend simony). Worked first
time, black and white and a ChatGPT colouring of the same lines (2026-11-29):

```
A small hillside vineyard enclosed by a low dry-stone wall, as in Isaiah 5: a few
rows of old, well-tended grapevines on wooden stakes, heavy with ripe clusters of
grapes among broad leaves. In the near row a plain wooden pruning knife and a
wicker basket half full of picked grapes rest on the ground at the foot of a vine,
as if the vinedresser has just stepped away. A simple stone watchtower stands small
at the top of the slope behind. Warm, still late-summer light. No people.
```

Keach's wrap: the coloured vineyard given back to ChatGPT with this, and accepted as it came:

```
Extend this image to the left so it becomes a wide landscape, about 4:3. Keep the
existing picture exactly as it is on the right-hand side, unchanged. On the new left
side, continue the same hillside: the dry-stone wall running on, a few more rows of
staked vines growing sparser and smaller toward the far left, then open grassy
slope. Keep the new left side quiet and light, with mostly open sky and little
detail, because text will be set over it. The same steel-engraving linework and the
same light colouring (soft greens, purple grapes, pale straw ground). No people, no
new buildings, no text.
```
It came back 1448x1086 (about 124 ppi across the wrap; upscaled 2x): ask for the largest size.

## Lex, Rex (Rutherford, 2026-12-16): the law above the crown

First draw (pages came out blank ruled lines, "an empty journal"):

> A large open book, the written law, propped upright on a plain wooden stand on a table draped with a plain cloth. On the table below the book, at its foot, lie a simple crown and a sceptre, set down. The book's pages show only fine grey ruled lines, no letters. Nothing else on the table. Composition: tall portrait, 2:3. The book and the crown sit in the middle of the image, slightly below centre, with the book clearly higher than the crown. The top third is plain background drawn with only a few fine lines, because a title will go there. The bottom sixth is plain with little detail, because a small emblem will go there. No windows, no beams of light, no halo, no glow, no candles, no curtains. Style: 19th-century steel engraving, light and open: fine black ink linework with sparing cross-hatching, mostly white paper, shading only where needed to show form, in the manner of Victorian book illustration, black ink on plain white paper, crisp lines. No colour, no grey wash, no paper texture, no vignette shading, no border, no text, no signature.

Edit 1 (gave printed pages, but drew a spine with raised bands on the open book's left edge and readable invented headings):

> Edit this image: fill both open pages edge to edge with dense printed text, like a folio statute book of the 1640s. Each page has two columns of small black-letter type, too small to read. Each page has a short heading line at the top, and the left page opens with one large ornamented initial letter. There are a few narrow margin notes beside the columns and numbered paragraphs. Make the book thicker, bound in plain worn calf leather with a heavy page block, so it reads as a great law book, not a notebook. Remove the long horizontal line across the empty sky; the top third stays plain white. Keep everything else as it is: the stand, the table and cloth, the crown and sceptre, the composition and the engraving style. No colour, no grey wash, no border, no signature.

Edit 2 (used):

> Edit this image. The book lies open, so its spine is hidden under the centre fold: remove the leather spine with raised bands from the left side, and draw the left edge like the right edge, the board's edge and the thick page block, both sides matching. Make every bit of writing on the pages unreadable, the headings and margin notes included: keep the layout (two columns, the large initial, the paragraph numbers, the short heading lines and the narrow margin notes), but draw the words as fine grey lines of type texture, with no letters or words that can be read. Keep everything else as it is: the stand, the table and cloth, the crown and sceptre, the empty white top third, the composition and the engraving style. No colour, no grey wash, no border, no signature.

Lesson: ask for printed pages from the start ("dense unreadable type texture in two columns"); "no letters" alone gives blank ruled pages, and "small type" alone gives readable invented words.

## Wyclif, On Simony (2026-12-18)

Gehazi running after Naaman's chariot (2 Kgs 5:20-21; Wyclif's "gehazism", the selling side of simony).

```
Gehazi, the servant of the prophet Elisha, running along a dusty road after the chariot of Naaman the Syrian commander (2 Kings 5:20-21). Gehazi is a lean man in a plain, belted ancient Near Eastern tunic and head-cloth, running hard, one arm stretched out toward the chariot. Ahead of him, a little further along the road, a two-wheeled chariot drawn by two horses has just stopped; Naaman, a bearded soldier in a simple cloak and military dress (no crown, no armour plates), has stepped down from it and turns back toward the running servant. Low hills of Samaria behind, a few olive trees. No halos, no light rays, no angels, no one looking up to heaven.

Composition: tall portrait, 2:3. The road runs from the lower left toward the middle distance; the chariot and Naaman sit right of centre, slightly below the middle; Gehazi is in the left foreground, slightly larger. The top third is open, empty sky with almost nothing in it, because a title will go there. The bottom sixth is plain road and ground with little detail, because a small emblem will go there. No other people, no extra animals beyond the two horses.

Style: a plain 17th-century Protestant Bible engraving in the manner of Matthäus Merian's or Visscher's Bible plates, not 19th-century: fine black ink linework with sparing hatching, mostly white paper, shading only where needed to show form, black ink on plain white paper, crisp lines. No colour, no grey wash, no glow, no paper texture, no vignette shading, no border, no text, no signature.
```

Edit (headband and the gap between chariot and horses selected):
```
Make Naaman's headband a plain cloth band with no letters or markings on it. Add a single wooden chariot pole running forward from the front of the chariot between the two horses to a yoke across their necks. Change nothing else.
```
The edit changed nothing else (region compare). Plate: plain resample 2x, one ink.

Colouring (whole image selected; then art/transfer.py, shift 0,0):
```
Hand-colour this engraving as a Victorian colourist would, with soft transparent watercolour washes laid under the black lines; keep every line exactly as it is and change nothing in the drawing. A clear, dry afternoon in the hills of Samaria. The sky pale clear blue low over the hills, fading to warm cream toward the top. The hills soft sandy ochre with olive-green scrub, the distant town warm stone. The olive trees silvery grey-green, their trunks warm grey-brown. The road pale dusty earth, the stones warm grey. Gehazi's tunic undyed linen, oatmeal, his sash and head-cloth faded indigo blue; Naaman's cloak a deep madder red, his robe cream with a faded red border, his headband plain cream; faces and hands a natural warm skin tone. The chariot warm brown wood with dull bronze fittings; the two horses pale dappled grey, their harness and the yoke dark leather. Colours clear but gentle, the white of the paper still showing through; no new lines, no texture, no border, no text.
```

Redraw (2026-12-18): the two horses came out as one body with two heads, and an edit made it
worse, so the scene was drawn again with one horse side-on, room left at both edges (ChatGPT
still put the heel and the nose at the edges; art/extend.py widens), the plain headband and
the pole written in:
```
Gehazi, the servant of the prophet Elisha, running along a dusty road after the chariot of Naaman the Syrian commander (2 Kings 5:20-21). Gehazi is a lean man in a plain, belted ancient Near Eastern tunic and head-cloth, running hard, one arm stretched out toward the chariot. Ahead of him, a little further along the road, stands a light two-wheeled chariot drawn by a single horse, seen side-on in clear profile, facing right: one head, one neck, four legs, standing still, with a simple collar and harness and one straight wooden pole from the chariot to the horse. Naaman, a bearded soldier in a simple cloak and military dress (no crown, no armour plates), wearing a plain cloth headband with no markings, has stepped down beside the chariot and turns back toward the running servant. Low hills of Samaria behind, a few olive trees. No halos, no light rays, no angels, no one looking up to heaven.

Composition: tall portrait, 2:3. The road runs from the lower left toward the middle distance. Gehazi is in the left foreground, slightly larger, his whole body, both feet and his trailing heel well inside the picture, with a clear strip of open ground between him and the left edge. Naaman and the chariot sit right of centre, slightly below the middle; the horse's nose stops well short of the right edge, with open ground beyond it. The top third is open, empty sky with almost nothing in it, because a title will go there. The bottom sixth is plain road and ground with little detail, because a small emblem will go there. No other people, no other animals.

Style: (as the first prompt)
```
Coloured with the colouring prompt above, "the horse ... its harness and the pole". The
drawing showed the horse's anatomy; the colourist smoothed it away, so art/line.py takes the
belly from the coloured copy.

## Hus, On Simony (2026-12-18)

Two temple-court scenes (an overturned table with doves rising; traders leaving with doves
flying) were rejected for their composition: busy scenes, objects spread evenly, nothing to
lead the eye. A single object drawn large worked first time. Hus ch. 2 (quoting Gregory): "So
the dove is sold when the gift of the Holy Spirit is given for money."

```
A single object, drawn large and centred: an old merchant's hand balance, a simple beam on a short upright stand, with two shallow round pans hanging from it on cords. In the left pan, a small heap of silver coins; in the right pan, a white dove sitting quietly, its wings folded. The beam tips down on the side of the coins. The balance stands on the plain top of a wooden table, of which only a narrow strip is shown. Nothing else: no people, no hands, no other birds, no background scene, no halos, no light rays, no glow.

Composition: tall portrait, 2:3. The balance sits in the middle third and lower middle of the picture, with clear space on both sides. The top third is open, empty paper, because a title will go there. The bottom sixth is plain, because a small emblem will go there.

Style: a plain 17th-century Protestant emblem-book engraving, in the manner of an emblem plate by Wither or Quarles: fine black ink linework with sparing hatching, mostly white paper, shading only where needed to show form, black ink on plain white paper, crisp lines. No colour, no grey wash, no paper texture, no vignette shading, no border, no text, no motto, no signature.
```

Colouring (whole image selected; then art/transfer.py, shift 0,0):
```
Hand-colour this engraving as a Victorian colourist would, with soft transparent watercolour washes laid under the black lines; keep every line exactly as it is and change nothing in the drawing. The balance warm old brass, a little dulled, with darker shadows in the turned stand; the cords natural hemp. The coins pale silver with a slight grey cool. The dove pure soft white with the faintest grey in the wing feathers, its eye dark, its beak and feet a muted pink. The table plain warm brown oak. The background left as plain warm cream paper, with no sky or wall. Colours clear but gentle, the white of the paper still showing through; no new lines, no texture, no border, no text.
```


## Owen, Communion with God (2026-12-28)

A flat sketch of the composition, attached as the reference, gave the right layout the first time.

### Step 1. The drawing

Attach our flat sketch of the composition and paste:

> Redraw the attached sketch as a finished, richly detailed engraving. Keep its composition: one broad apple tree in the centre, its crown a wide, low dome that arches over and comes down on both sides like a shelter, with the trunk and spreading boughs visible beneath it, and a wood of bare trees standing behind it on both sides.
>
> The apple tree: old and strong, with a thick, gnarled trunk, ridged bark, and roots gripping the ground. The crown is full of separate, clearly drawn leaves in natural clusters, with darker hollows between them, and heavy with about twenty-five ripe apples of natural size, some half hidden by leaves. It casts a broad pool of shade on the grass beneath it. Three or four fallen apples lie in the grass.
>
> The wood behind: tall, slender winter trees with no leaves and no fruit, their fine branches and twigs drawn in thin, pale lines, fainter the further back they stand. They rise a little higher than the apple tree. Nothing in them is as dark or as strong as the apple tree, so the one living tree stands out at once.
>
> The ground: a gentle rise of short grass, with a few tufts drawn in detail near the trunk.
>
> Composition: landscape, 3:2, at the largest size. The whole apple tree is inside the picture, with clear space on every side. The bare trees and the grass thin out and fade into plain white paper at the left, right and bottom edges, with no hard edge and no frame. The sky is empty white paper. No people, no animals, no birds, no buildings, no fence, no path, no sun.
>
> Style: 19th-century steel engraving in the manner of Victorian book illustration: fine, crisp black ink lines with cross-hatching and stippling where needed to show form, on plain white paper. No colour, no grey wash, no glow, no light rays, no paper texture, no border, no text, no signature.

Look for: every apple on the apple tree and none on the bare trees; no leaves on the bare trees; boughs that join the trunk naturally; nothing cut off at the sides.

### Step 2. The colour

When the drawing is right, in the same conversation:

> Hand-colour this engraving in soft, natural watercolour. Keep every line exactly as it is: do not redraw, move, add or remove anything. Leaves in several rich greens, lighter where the light falls and deeper in the hollows; apples a warm, ripe red; trunk and boughs dark brown. The bare trees behind stay a pale grey-green, with only the lightest tint. Grass a soft, muted green, deeper in the shade under the tree. The sky and the faded edges stay plain white. No glow, no light rays, no paper texture, no border, no text.
