# Freely Given Books: release 2026.12.31

Get it: `git clone --recursive -b stable https://github.com/freely-given-books/books.git`, then `./fgb build`.

Every book here has been signed off by the editor: a signed tag
`<author>/<book>/vN` on the commit it was checked at (a Modern English
edition, its own paperback with its own Lulu revisions, has its own:
`<author>/<book>/modern/vN`), and the book's files are as they were
signed off (a book's two editions are signed off one by one; each tag
covers its edition's own files and the shared ones). Each book was checked again for
this release: its sources match the checksums in its `RELEASE.toml`, the
TEI rebuilds as committed (verify.py), every review edit is applied, the
print PDFs keep Lulu's rules and the EPUBs pass epubcheck. A book changed
since its sign-off and not yet signed off again is carried: its signed
version, built from its tag (it was checked when it was signed off).

Check a sign-off yourself:

```sh
git -c gpg.ssh.allowedSignersFile=allowed_signers tag -v <author>/<book>/vN
git diff --stat <author>/<book>/vN stable -- books/<author>/<book>   # that edition's: nothing
sha256sum -c SHA256SUMS                                         # the downloads
```

Built with colophon 0.95.0.

| Book | Author | Edition | Version | Signed off |
| --- | --- | --- | --- | --- |
| [The 1689 Baptist Confession of Faith: With Catechisms](#the-1689-baptist-confession-of-faith-with-catechisms) | Particular Baptist Churches | Classic | v2 | 2026-11-18 |
| [The Anatomy of Simon Magus](#the-anatomy-of-simon-magus) | Anonymous | Classic | v7.1 (between Lulu revisions) | 2026-12-29 |
| [The Apostolic Fathers](#the-apostolic-fathers) | Clement, Ignatius, Polycarp, and Others | Classic | v1 | 2026-12-29 |
| [The Apostolic Fathers (Modern English)](#the-apostolic-fathers-modern-english) | Clement, Ignatius, Polycarp, and Others | Modern English | v1 | 2026-12-29 |
| [Against the Heathen and On the Incarnation](#against-the-heathen-and-on-the-incarnation) | Athanasius | Classic | v1 | 2026-12-29 |
| [Against the Heathen and On the Incarnation (Modern English)](#against-the-heathen-and-on-the-incarnation-modern-english) | Athanasius | Modern English | v1 | 2026-12-29 |
| [Confessions](#confessions) | Augustine | Classic | v1 | 2026-12-31 |
| [Confessions (Modern English)](#confessions-modern-english) | Augustine | Modern English | v1 | 2026-12-31 |
| [The Enchiridion and Other Books on the Faith](#the-enchiridion-and-other-books-on-the-faith) | Augustine | Classic | v1 | 2026-12-31 |
| [The Enchiridion and Other Books on the Faith (Modern English)](#the-enchiridion-and-other-books-on-the-faith-modern-english) | Augustine | Modern English | v1 | 2026-12-31 |
| [Homilies on First John](#homilies-on-first-john) | Augustine | Classic | v1 | 2026-12-29 |
| [Homilies on First John (Modern English)](#homilies-on-first-john-modern-english) | Augustine | Modern English | v1 | 2026-12-29 |
| [Homilies on the Songs of Ascents](#homilies-on-the-songs-of-ascents) | Augustine | Classic | v1 | 2026-12-29 |
| [Homilies on the Songs of Ascents (Modern English)](#homilies-on-the-songs-of-ascents-modern-english) | Augustine | Modern English | v1 | 2026-12-29 |
| [On Christian Doctrine](#on-christian-doctrine) | Augustine | Classic | v1 | 2026-12-31 |
| [On Christian Doctrine (Modern English)](#on-christian-doctrine-modern-english) | Augustine | Modern English | v1 | 2026-12-31 |
| [On Lying and Other Books on the Christian Life](#on-lying-and-other-books-on-the-christian-life) | Augustine | Classic | v1 | 2026-12-31 |
| [On Lying and Other Books on the Christian Life (Modern English)](#on-lying-and-other-books-on-the-christian-life-modern-english) | Augustine | Modern English | v1 | 2026-12-31 |
| [On Marriage and Virginity](#on-marriage-and-virginity) | Augustine | Classic | v1 | 2026-12-31 |
| [On Marriage and Virginity (Modern English)](#on-marriage-and-virginity-modern-english) | Augustine | Modern English | v1 | 2026-12-31 |
| [On the Trinity, Volume I](#on-the-trinity-volume-i) | Augustine | Classic | v1 | 2026-12-31 |
| [On the Trinity, Volume I (Modern English)](#on-the-trinity-volume-i-modern-english) | Augustine | Modern English | v1 | 2026-12-31 |
| [On the Trinity, Volume II](#on-the-trinity-volume-ii) | Augustine | Classic | v1 | 2026-12-31 |
| [On the Trinity, Volume II (Modern English)](#on-the-trinity-volume-ii-modern-english) | Augustine | Modern English | v1 | 2026-12-31 |
| [Writings on Grace, Volume I](#writings-on-grace-volume-i) | Augustine | Classic | v1 | 2026-12-31 |
| [Writings on Grace, Volume I (Modern English)](#writings-on-grace-volume-i-modern-english) | Augustine | Modern English | v1 | 2026-12-31 |
| [Writings on Grace, Volume II](#writings-on-grace-volume-ii) | Augustine | Classic | v1 | 2026-12-31 |
| [Writings on Grace, Volume II (Modern English)](#writings-on-grace-volume-ii-modern-english) | Augustine | Modern English | v1 | 2026-12-31 |
| [Writings on Grace, Volume III](#writings-on-grace-volume-iii) | Augustine | Classic | v1 | 2026-12-31 |
| [Writings on Grace, Volume III (Modern English)](#writings-on-grace-volume-iii-modern-english) | Augustine | Modern English | v1 | 2026-12-31 |
| [Writings on Grace, Volume IV](#writings-on-grace-volume-iv) | Augustine | Classic | v1 | 2026-12-31 |
| [Writings on Grace, Volume IV (Modern English)](#writings-on-grace-volume-iv-modern-english) | Augustine | Modern English | v1 | 2026-12-31 |
| [The Gospel Minister’s Maintenance Vindicated](#the-gospel-ministers-maintenance-vindicated) | Benjamin Keach | Classic | v1 | 2026-12-05 |
| [The Gospel Minister’s Maintenance Vindicated (Modern English)](#the-gospel-ministers-maintenance-vindicated-modern-english) | Benjamin Keach | Modern English | v1 | 2026-12-05 |
| [All of Grace](#all-of-grace) | Charles Spurgeon | Classic | v17 | 2026-11-18 |
| [All of Grace (Modern English)](#all-of-grace-modern-english) | Charles Spurgeon | Modern English | v3 | 2026-12-31 |
| [Morning and Evening](#morning-and-evening) | Charles Spurgeon | Classic | v1 | 2026-12-07 |
| [Morning and Evening](#morning-and-evening) | Charles Spurgeon | Modern English | v1.1 (between Lulu revisions) | 2026-12-12 |
| [The Unity of the Catholic Church and Other Treatises](#the-unity-of-the-catholic-church-and-other-treatises) | Cyprian | Classic | v1 | 2026-12-31 |
| [The Unity of the Catholic Church and Other Treatises (Modern English)](#the-unity-of-the-catholic-church-and-other-treatises-modern-english) | Cyprian | Modern English | v1 | 2026-12-31 |
| [On Simony](#on-simony) | Gregory the Great | Classic | v1 | 2026-12-29 |
| [On Simony (Modern English)](#on-simony-modern-english) | Gregory the Great | Modern English | v1 | 2026-12-29 |
| [The Pastoral Rule](#the-pastoral-rule) | Gregory the Great | Classic | v1 | 2026-12-29 |
| [The Pastoral Rule (Modern English)](#the-pastoral-rule-modern-english) | Gregory the Great | Modern English | v1 | 2026-12-29 |
| [On Simony](#on-simony) | Jan Hus | Classic | v1 | 2026-12-18 |
| [On Simony (Modern English)](#on-simony-modern-english) | Jan Hus | Modern English | v1 | 2026-12-18 |
| [Commentary on the Minor Prophets](#commentary-on-the-minor-prophets) | Jerome | Classic | v1 | 2026-12-29 |
| [Grace Abounding to the Chief of Sinners](#grace-abounding-to-the-chief-of-sinners) | John Bunyan | Classic | v3.1 (between Lulu revisions) | 2026-12-11 |
| [Grace Abounding to the Chief of Sinners (Modern English)](#grace-abounding-to-the-chief-of-sinners-modern-english) | John Bunyan | Modern English | v2 | 2026-11-22 |
| [The Pilgrim's Progress](#the-pilgrims-progress) | John Bunyan | Classic | v17 | 2026-11-27 |
| [The Pilgrim's Progress (Modern English)](#the-pilgrims-progress-modern-english) | John Bunyan | Modern English | v1 | 2026-11-22 |
| [The Resurrection of the Dead and Eternal Judgment](#the-resurrection-of-the-dead-and-eternal-judgment) | John Bunyan | Classic | v2 | 2026-12-31 |
| [The Resurrection of the Dead and Eternal Judgment (Modern English)](#the-resurrection-of-the-dead-and-eternal-judgment-modern-english) | John Bunyan | Modern English | v1 | 2026-12-05 |
| [Questions about the Nature and Perpetuity of the Seventh-Day Sabbath](#questions-about-the-nature-and-perpetuity-of-the-seventh-day-sabbath) | John Bunyan | Classic | v1 | 2026-12-11 |
| [Questions about the Nature and Perpetuity of the Seventh-Day Sabbath (Modern English)](#questions-about-the-nature-and-perpetuity-of-the-seventh-day-sabbath-modern-english) | John Bunyan | Modern English | v1 | 2026-12-11 |
| [Institutes of the Christian Religion](#institutes-of-the-christian-religion) | John Calvin | Classic | v2 | 2026-12-29 |
| [Institutes of the Christian Religion (Modern English)](#institutes-of-the-christian-religion-modern-english) | John Calvin | Modern English | v2 | 2026-12-29 |
| [Exposition of the New Testament](#exposition-of-the-new-testament) | John Gill | Classic | v1 | 2026-12-26 |
| [Exposition of the Old Testament](#exposition-of-the-old-testament) | John Gill | Classic | v1 | 2026-12-26 |
| [A Day of Sacred Rest](#a-day-of-sacred-rest) | John Owen | Classic | v1 | 2026-12-11 |
| [A Day of Sacred Rest (Modern English)](#a-day-of-sacred-rest-modern-english) | John Owen | Modern English | v1 | 2026-12-11 |
| [Communion with God](#communion-with-god) | John Owen | Classic | v1 | 2026-12-29 |
| [Communion with God (Modern English)](#communion-with-god-modern-english) | John Owen | Modern English | v1 | 2026-12-29 |
| [Indwelling Sin](#indwelling-sin) | John Owen | Classic | v3.1 (between Lulu revisions) | 2026-12-11 |
| [Indwelling Sin (Modern English)](#indwelling-sin-modern-english) | John Owen | Modern English | v1 | 2026-11-22 |
| [Of Temptation](#of-temptation) | John Owen | Classic | v3.1 (between Lulu revisions) | 2026-12-11 |
| [Of Temptation (Modern English)](#of-temptation-modern-english) | John Owen | Modern English | v1 | 2026-11-22 |
| [Owen on Sin](#owen-on-sin) | John Owen | Classic | v2.1 (between Lulu revisions) | 2026-12-11 |
| [Owen on Sin (Modern English)](#owen-on-sin-modern-english) | John Owen | Modern English | v1 | 2026-11-22 |
| [The Death of Death in the Death of Christ](#the-death-of-death-in-the-death-of-christ) | John Owen | Classic | v4 | 2026-12-08 |
| [The Death of Death in the Death of Christ (Modern English)](#the-death-of-death-in-the-death-of-christ-modern-english) | John Owen | Modern English | v2 | 2026-12-08 |
| [The Mortification of Sin](#the-mortification-of-sin) | John Owen | Classic | v4.1 (between Lulu revisions) | 2026-12-11 |
| [The Mortification of Sin (Modern English)](#the-mortification-of-sin-modern-english) | John Owen | Modern English | v1 | 2026-11-22 |
| [On Simony](#on-simony) | John Wyclif | Classic | v1 | 2026-12-18 |
| [On Simony (Modern English)](#on-simony-modern-english) | John Wyclif | Modern English | v1 | 2026-12-18 |
| [A Surprising Work of God](#a-surprising-work-of-god) | Jonathan Edwards | Classic | v1.1 (between Lulu revisions) | 2026-12-05 |
| [A Surprising Work of God (Modern English)](#a-surprising-work-of-god-modern-english) | Jonathan Edwards | Modern English | v1 | 2026-12-05 |
| [Religious Affections](#religious-affections) | Jonathan Edwards | Classic | v1.1 (between Lulu revisions) | 2026-12-11 |
| [Religious Affections (Modern English)](#religious-affections-modern-english) | Jonathan Edwards | Modern English | v2.1 (between Lulu revisions) | 2026-12-11 |
| [Sinners in the Hands of an Angry God](#sinners-in-the-hands-of-an-angry-god) | Jonathan Edwards | Classic | v10 | 2026-11-18 |
| [Sinners in the Hands of an Angry God (Modern English)](#sinners-in-the-hands-of-an-angry-god-modern-english) | Jonathan Edwards | Modern English | v2 | 2026-11-22 |
| [The Bruised Reed and Smoking Flax](#the-bruised-reed-and-smoking-flax) | Richard Sibbes | Classic | v2.1 (between Lulu revisions) | 2026-12-11 |
| [The Bruised Reed and Smoking Flax (Modern English)](#the-bruised-reed-and-smoking-flax-modern-english) | Richard Sibbes | Modern English | v1 | 2026-12-05 |
| [The Glorious Feast of the Gospel](#the-glorious-feast-of-the-gospel) | Richard Sibbes | Classic | v16.1 (between Lulu revisions) | 2026-12-11 |
| [The Glorious Feast of the Gospel (Modern English)](#the-glorious-feast-of-the-gospel-modern-english) | Richard Sibbes | Modern English | v1 | 2026-11-22 |
| [Letters](#letters) | Samuel Rutherford | Classic | v1 | 2026-12-22 |
| [Letters](#letters) | Samuel Rutherford | Modern English | v1 | 2026-12-22 |
| [Lex, Rex](#lex-rex) | Samuel Rutherford | Classic | v2 | 2026-12-31 |
| [Lex, Rex (Modern English)](#lex-rex-modern-english) | Samuel Rutherford | Modern English | v2 | 2026-12-31 |
| [The Apology and Other Writings](#the-apology-and-other-writings) | Tertullian | Classic | v1 | 2026-12-31 |
| [The Apology and Other Writings (Modern English)](#the-apology-and-other-writings-modern-english) | Tertullian | Modern English | v1 | 2026-12-31 |
| [The Crook in the Lot](#the-crook-in-the-lot) | Thomas Boston | Classic | v3 | 2026-11-27 |
| [The Crook in the Lot (Modern English)](#the-crook-in-the-lot-modern-english) | Thomas Boston | Modern English | v2 | 2026-11-27 |
| [Precious Remedies Against Satan’s Devices](#precious-remedies-against-satans-devices) | Thomas Brooks | Classic | v3.1 (between Lulu revisions) | 2026-12-11 |
| [Precious Remedies Against Satan’s Devices (Modern English)](#precious-remedies-against-satans-devices-modern-english) | Thomas Brooks | Modern English | v2 | 2026-12-31 |
| [The Secret Key of Heaven](#the-secret-key-of-heaven) | Thomas Brooks | Classic | v9.1 (between Lulu revisions) | 2026-12-11 |
| [The Secret Key of Heaven (Modern English)](#the-secret-key-of-heaven-modern-english) | Thomas Brooks | Modern English | v1 | 2026-11-22 |
| [The Surest and Safest Way of Thriving](#the-surest-and-safest-way-of-thriving) | Thomas Gouge | Classic | v2.1 (between Lulu revisions) | 2026-12-11 |
| [The Surest and Safest Way of Thriving (Modern English)](#the-surest-and-safest-way-of-thriving-modern-english) | Thomas Gouge | Modern English | v2 | 2026-11-22 |
| [The Young Man's Guide](#the-young-mans-guide) | Thomas Gouge | Classic | v1 | 2026-12-12 |
| [The Young Man's Guide (Modern English)](#the-young-mans-guide-modern-english) | Thomas Gouge | Modern English | v1 | 2026-12-12 |
| [Theses Sabbaticae](#theses-sabbaticae) | Thomas Shepard | Classic | v1 | 2026-12-11 |
| [Theses Sabbaticae (Modern English)](#theses-sabbaticae-modern-english) | Thomas Shepard | Modern English | v1 | 2026-12-11 |
| [A Divine Cordial](#a-divine-cordial) | Thomas Watson | Classic | v3 | 2026-11-18 |
| [A Divine Cordial (Modern English)](#a-divine-cordial-modern-english) | Thomas Watson | Modern English | v2 | 2026-11-22 |
| [The Commonitory, with Phoebadius and Leporius](#the-commonitory-with-phoebadius-and-leporius) | Vincent of Lérins | Classic | v1 | 2026-12-31 |
| [The Commonitory, with Phoebadius and Leporius (Modern English)](#the-commonitory-with-phoebadius-and-leporius-modern-english) | Vincent of Lérins | Modern English | v1 | 2026-12-31 |
| [Of Domestical Duties](#of-domestical-duties) | William Gouge | Classic | v4.1 (between Lulu revisions) | 2026-12-11 |
| [Of Domestical Duties (Modern English)](#of-domestical-duties-modern-english) | William Gouge | Modern English | v1 | 2026-11-22 |
| [The Sabbath’s Sanctification](#the-sabbaths-sanctification) | William Gouge | Classic | v1 | 2026-12-11 |
| [The Sabbath’s Sanctification (Modern English)](#the-sabbaths-sanctification-modern-english) | William Gouge | Modern English | v1 | 2026-12-11 |
| [Christian Economy](#christian-economy) | William Perkins | Classic | v5 | 2026-11-22 |
| [Christian Economy (Modern English)](#christian-economy-modern-english) | William Perkins | Modern English | v2 | 2026-12-31 |

## The 1689 Baptist Confession of Faith: With Catechisms

The Second London Baptist Confession of Faith (1677, owned in 1689), with the Baptist Catechism (1695) and An Orthodox Catechism (1680), from SVRBC's symbolics-data, with the confession's preface and closing statement transcribed for this edition.

- folder: `books/1689-baptist-confession/1689-baptist-confession`
- version v2: tag `1689-baptist-confession/1689-baptist-confession/v2`, signed off 2026-11-18 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 2 of this paperback
- source: SVRBC symbolics-data (the symbolics-data submodule, commit c6853c8): confessions/lbcf1689, catechisms/bc1695 and catechisms/aoc1680, laid out as ThML by source/make_thml.py with no change of words, with our transcription of the preface and closing (source/transcription/) <https://gitlab.com/svrbc/symbolics-data>, `source/lbcf1689.thml.xml` (sha256 `3037183196dd304f…`)
- files: `1689-baptist-confession-v2.pdf`, `1689-baptist-confession-v2-cover.pdf`, `1689-baptist-confession-v2-cover-front.png`, `1689-baptist-confession-v2.epub`, `1689-baptist-confession-v2-reader.html`, `1689-baptist-confession-v2-compare.html`, `1689-baptist-confession-v2-cover-back.webp`, `1689-baptist-confession-v2-cover-spine.webp`, `1689-baptist-confession-v2-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 40,321 printed words; 95.8% as printed
- changed in form only (spelling, case, punctuation): 1,671 words (4.1%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 22 words (0.1%); 48 words added, 5 removed
- gaps in the transcription: none
- notes: 0 added by the editor, 1 printed notes left out

## The Anatomy of Simon Magus

The 1700 printing in modern spelling and grammar, with translations of the Latin, a foreword and an abbreviations guide; two slips of the author's corrected (Jehu the Seer, Apollos).

- folder: `books/anonymous/the-anatomy-of-simon-magus`
- version v7.1: tag `anonymous/the-anatomy-of-simon-magus/v7.1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 7 of this paperback
- a point version: an improved ebook after Lulu revision 7; the print PDFs are that revision's (v7, built from its tag)
- sign-off note: Print: changed since v7 (cover.pdf: 1 page(s) differ: 1); not a Lulu revision.
- source: EEBO-TCP A25330: The Anatomy of Simon Magus, or, The Sin of Simony Laid Open (London, Charles Brome, 1700) <https://github.com/textcreationpartnership/A25330>, `source/A25330.tcp.xml` (sha256 `3a437401c8512841…`)
- files: `the-anatomy-of-simon-magus-v7-cover-front.png`, `the-anatomy-of-simon-magus-v7.1.epub`, `the-anatomy-of-simon-magus-v7.pdf`, `the-anatomy-of-simon-magus-v7-cover.pdf`, `the-anatomy-of-simon-magus-v7.1-reader.html`, `the-anatomy-of-simon-magus-v7.1-compare.html`, `the-anatomy-of-simon-magus-v7-cover-back.webp`, `the-anatomy-of-simon-magus-v7-cover-spine.webp`, `the-anatomy-of-simon-magus-v7-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 30,558 printed words; 68.7% as printed
- changed in form only (spelling, case, punctuation): 8,763 words (28.7%)
- grammar modernized (hath -> has, thou -> you): 404 words (1.3%)
- changed in wording (emendations): 383 words (1.3%); 43 words added, 89 removed
- gaps in the transcription: 11, 11 restored, 0 left open
- notes: 4 added by the editor, 1 printed notes left out

## The Apostolic Fathers

The Apostolic Fathers in J. B. Lightfoot's English with his introductions, transcribed from the 1891 printing: 1 and 2 Clement, the seven letters of Ignatius, Polycarp, the Martyrdom of Polycarp, the Didache, Barnabas and To Diognetus.

- folder: `books/apostolic-fathers/the-apostolic-fathers`
- version v1: tag `apostolic-fathers/the-apostolic-fathers/v1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of this paperback
- source: Our transcription of the English translations and introductions in The Apostolic Fathers, ed. J. B. Lightfoot and J. R. Harmer (London: Macmillan, 1891) (CC0): the translations begun from CCEL's text and corrected to the 1891 pages, the introductions typed from them. Method: source/SOURCES.md <https://archive.org/details/apostolicfathers00lighuoft>, `source/lightfoot-1891.thml.xml` (sha256 `f850b909e88afa57…`)
- witness: The 1907 reprint of the same book: pp. 98-99, missing in the 1891 scan, and a check of the introductions <https://archive.org/details/cu31924024254744>
- files: `the-apostolic-fathers-v1-cover-front.png`, `the-apostolic-fathers-v1-cover.pdf`, `the-apostolic-fathers-v1.epub`, `the-apostolic-fathers-v1.pdf`, `the-apostolic-fathers-v1-reader.html`, `the-apostolic-fathers-v1-compare.html`, `the-apostolic-fathers-v1-cover-back.webp`, `the-apostolic-fathers-v1-cover-spine.webp`, `the-apostolic-fathers-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 60,779 printed words; 99.6% as printed
- changed in form only (spelling, case, punctuation): 230 words (0.4%)
- grammar modernized (hath -> has, thou -> you): 3 words (0.0%)
- changed in wording (emendations): 4 words (0.0%); 0 words added, 2 removed
- gaps in the transcription: none
- notes: 2 added by the editor, 0 printed notes left out

## The Apostolic Fathers (Modern English)

A new translation of the Apostolic Fathers from the Greek of Karl Bihlmeyer's edition (Tübingen, 1924), in modern English: 1 and 2 Clement, the seven letters of Ignatius, Polycarp, the Martyrdom of Polycarp, the Didache, Barnabas and To Diognetus, with notes, and with J. B. Lightfoot's introductions of 1891.

- folder: `books/apostolic-fathers/the-apostolic-fathers`
- version v1: tag `apostolic-fathers/the-apostolic-fathers/modern/v1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (apostolic-fathers/the-apostolic-fathers/v1).
- files: `the-apostolic-fathers-v1-cover-modern-front.png`, `the-apostolic-fathers-v1-cover-modern.pdf`, `the-apostolic-fathers-v1-modern.epub`, `the-apostolic-fathers-v1-modern.pdf`, `the-apostolic-fathers-v1-modern-reader.html`, `the-apostolic-fathers-v1-cover-modern-back.webp`, `the-apostolic-fathers-v1-cover-modern-spine.webp`, `the-apostolic-fathers-v1-cover-modern-front.webp`

## Against the Heathen and On the Incarnation

Athanasius's Against the Heathen and On the Incarnation in the English of Archibald Robertson, with his introductions and notes, corrected to the printing of 1892.

- folder: `books/athanasius/on-the-incarnation`
- version v1: tag `athanasius/on-the-incarnation/v1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of this paperback
- source: Our text of Archibald Robertson's translation in A Select Library of Nicene and Post-Nicene Fathers, second series, vol. IV (New York: The Christian Literature Company, 1892) (CC0): begun from CCEL's text and corrected to scans of the print. Method: source/SOURCES.md <https://archive.org/details/selectlibraryofn0004henr>, `source/robertson-1892.thml.xml` (sha256 `2293033470d22802…`)
- witness: A second scan of the same volume <https://archive.org/details/selectlibraryofn04schauoft>
- witness: A third scan of the same volume <https://archive.org/details/niceneandpostnic04unknuoft>
- files: `on-the-incarnation-v1-cover-front.png`, `on-the-incarnation-v1-cover.pdf`, `on-the-incarnation-v1.epub`, `on-the-incarnation-v1.pdf`, `on-the-incarnation-v1-reader.html`, `on-the-incarnation-v1-compare.html`, `on-the-incarnation-v1-cover-back.webp`, `on-the-incarnation-v1-cover-spine.webp`, `on-the-incarnation-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 60,466 printed words; 99.2% as printed
- changed in form only (spelling, case, punctuation): 477 words (0.8%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 29 words (0.0%); 0 words added, 1 removed
- gaps in the transcription: none

## Against the Heathen and On the Incarnation (Modern English)

Athanasius's Against the Heathen and On the Incarnation in modern English: Archibald Robertson's translation of 1892, modernized, and corrected from the Greek of Migne and of Robertson's edition of 1893, with notes.

- folder: `books/athanasius/on-the-incarnation`
- version v1: tag `athanasius/on-the-incarnation/modern/v1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (athanasius/on-the-incarnation/v1).
- files: `on-the-incarnation-v1-cover-modern-front.png`, `on-the-incarnation-v1-cover-modern.pdf`, `on-the-incarnation-v1-modern.epub`, `on-the-incarnation-v1-modern.pdf`, `on-the-incarnation-v1-modern-reader.html`, `on-the-incarnation-v1-cover-modern-back.webp`, `on-the-incarnation-v1-cover-modern-spine.webp`, `on-the-incarnation-v1-cover-modern-front.webp`

## Confessions

Augustine's Confessions, all thirteen books, with our own English translation: the Latin of Knöll's critical edition (Vienna, 1896), typed from the printed page, and a new translation into modern English checked against it, with notes.

- folder: `books/augustine/confessions`
- version v1: tag `augustine/confessions/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of Confessionum libri tredecim, ed. P. Knöll, CSEL 33 (Vienna, 1896), corrected from the manuscripts he reports. Method and list: source/SOURCES.md <https://archive.org/details/corpusscriptoru11wiengoog>, `source/confessiones-1896.thml.xml` (sha256 `be4609d1c4c4dcaa…`)
- witness: J. Gibb and W. Montgomery, The Confessions of Augustine (Cambridge, 1908): the check on Knöll's use of the manuscripts
- witness: A second copy of Knöll's edition, read by machine and compared word by word <https://archive.org/details/corpusscriptorum0033unse>
- files: `confessions-v1.epub`, `confessions-v1.pdf`, `confessions-v1-cover-front.png`, `confessions-v1-cover.pdf`, `confessions-v1-reader.html`, `confessions-v1-compare.html`, `confessions-v1-parallel.html`, `confessions-v1-cover-back.webp`, `confessions-v1-cover-spine.webp`, `confessions-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 79,592 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 8 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## Confessions (Modern English)

Our English translation of Augustine's Confessions, all thirteen books, made from the Latin of Knöll's critical edition (Vienna, 1896) and checked against it section by section, with notes.

- folder: `books/augustine/confessions`
- version v1: tag `augustine/confessions/modern/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (augustine/confessions/v1).
- files: `confessions-v1-modern.epub`, `confessions-v1-modern.pdf`, `confessions-v1-cover-modern-front.png`, `confessions-v1-cover-modern.pdf`, `confessions-v1-modern-reader.html`, `confessions-v1-cover-modern-back.webp`, `confessions-v1-cover-modern-spine.webp`, `confessions-v1-cover-modern-front.webp`

## The Enchiridion and Other Books on the Faith

Six works in which Augustine teaches the faith simply, the Enchiridion first, with our own English translation: the Latin typed from the best public-domain editions, and a new translation into modern English checked against it, with notes.

- folder: `books/augustine/enchiridion-and-other-books-on-the-faith`
- version v1: tag `augustine/enchiridion-and-other-books-on-the-faith/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of six works of Augustine on the faith (Krabinger, 1861; Patrologia Latina 40, 1845; CSEL 25, 1, 1891, and 41, 1900). Method and list: source/SOURCES.md <https://archive.org/details/saureliiaugusti01augugoog>, `source/enchiridion-and-other-books.thml.xml` (sha256 `391a8732486ea7f4…`)
- witness: The Benedictines' text in Migne, Patrologia Latina 40 (Paris, 1845), compared word by word, and the source of the chapter and section numbers <https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_40>
- files: `enchiridion-and-other-books-on-the-faith-v1-cover-front.png`, `enchiridion-and-other-books-on-the-faith-v1-cover.pdf`, `enchiridion-and-other-books-on-the-faith-v1.epub`, `enchiridion-and-other-books-on-the-faith-v1.pdf`, `enchiridion-and-other-books-on-the-faith-v1-reader.html`, `enchiridion-and-other-books-on-the-faith-v1-compare.html`, `enchiridion-and-other-books-on-the-faith-v1-parallel.html`, `enchiridion-and-other-books-on-the-faith-v1-cover-back.webp`, `enchiridion-and-other-books-on-the-faith-v1-cover-spine.webp`, `enchiridion-and-other-books-on-the-faith-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 60,582 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## The Enchiridion and Other Books on the Faith (Modern English)

Our English translation of six works in which Augustine teaches the faith simply, the Enchiridion first, made from the Latin of the best public-domain editions and checked against it section by section, with notes.

- folder: `books/augustine/enchiridion-and-other-books-on-the-faith`
- version v1: tag `augustine/enchiridion-and-other-books-on-the-faith/modern/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (augustine/enchiridion-and-other-books-on-the-faith/v1).
- files: `enchiridion-and-other-books-on-the-faith-v1-cover-modern-front.png`, `enchiridion-and-other-books-on-the-faith-v1-cover-modern.pdf`, `enchiridion-and-other-books-on-the-faith-v1-modern.epub`, `enchiridion-and-other-books-on-the-faith-v1-modern.pdf`, `enchiridion-and-other-books-on-the-faith-v1-modern-reader.html`, `enchiridion-and-other-books-on-the-faith-v1-cover-modern-back.webp`, `enchiridion-and-other-books-on-the-faith-v1-cover-modern-spine.webp`, `enchiridion-and-other-books-on-the-faith-v1-cover-modern-front.webp`

## Homilies on First John

Augustine's ten homilies on the First Epistle of John, with our own English translation: the Latin of the Benedictines of Saint-Maur (1680, reprinted 1845), typed from the printed page, and a new translation into modern English checked against it, with explanatory notes.

- folder: `books/augustine/homilies-on-first-john`
- version v1: tag `augustine/homilies-on-first-john/v1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of In Epistolam Joannis ad Parthos Tractatus X, Migne, Patrologia Latina 35 (Paris, 1845), cols. 1977-2062, the Benedictine text. Method: source/SOURCES.md <https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_35>, `source/tractatus-in-epistolam-joannis-1845.thml.xml` (sha256 `18ab3c94ffdcba79…`)
- witness: The Benedictines' own edition, Sancti Aurelii Augustini Opera, vol. III (Paris, 1680), cols. 825 ff.: decides where the 1845 reprint slipped <https://archive.org/details/A2110952>
- files: `homilies-on-first-john-v1-cover-front.png`, `homilies-on-first-john-v1-cover.pdf`, `homilies-on-first-john-v1.epub`, `homilies-on-first-john-v1.pdf`, `homilies-on-first-john-v1-reader.html`, `homilies-on-first-john-v1-compare.html`, `homilies-on-first-john-v1-parallel.html`, `homilies-on-first-john-v1-cover-back.webp`, `homilies-on-first-john-v1-cover-spine.webp`, `homilies-on-first-john-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 39,535 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## Homilies on First John (Modern English)

Our English translation of Augustine's ten homilies on the First Epistle of John, made from the Benedictines' Latin (1680, reprinted 1845) and checked against it section by section, with explanatory notes.

- folder: `books/augustine/homilies-on-first-john`
- version v1: tag `augustine/homilies-on-first-john/modern/v1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (augustine/homilies-on-first-john/v1).
- files: `homilies-on-first-john-v1-cover-modern-front.png`, `homilies-on-first-john-v1-cover-modern.pdf`, `homilies-on-first-john-v1-modern.epub`, `homilies-on-first-john-v1-modern.pdf`, `homilies-on-first-john-v1-modern-reader.html`, `homilies-on-first-john-v1-cover-modern-back.webp`, `homilies-on-first-john-v1-cover-modern-spine.webp`, `homilies-on-first-john-v1-cover-modern-front.webp`

## Homilies on the Songs of Ascents

Augustine's sermons on the fifteen Songs of Ascents (Psalms 120-134), with our own English translation: the Latin of the Benedictines of Saint-Maur (1681, reprinted 1845), typed from the printed page, and a new translation into modern English checked against it, with explanatory notes.

- folder: `books/augustine/homilies-on-the-songs-of-ascents`
- version v1: tag `augustine/homilies-on-the-songs-of-ascents/v1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of Enarrationes in Psalmos 119-133, Migne, Patrologia Latina 37 (Paris, 1845), cols. 1596-1738, the Benedictine text. Method: source/SOURCES.md <https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_37>, `source/enarrationes-in-psalmos-119-133-1845.thml.xml` (sha256 `0b04dbd6adc0f33e…`)
- witness: The Benedictines' own edition, Sancti Aurelii Augustini Opera, vol. IV (Paris, 1681): decides where the 1845 reprint slipped <https://archive.org/details/A211096>
- files: `homilies-on-the-songs-of-ascents-v1-cover-front.png`, `homilies-on-the-songs-of-ascents-v1-cover.pdf`, `homilies-on-the-songs-of-ascents-v1.epub`, `homilies-on-the-songs-of-ascents-v1.pdf`, `homilies-on-the-songs-of-ascents-v1-reader.html`, `homilies-on-the-songs-of-ascents-v1-compare.html`, `homilies-on-the-songs-of-ascents-v1-parallel.html`, `homilies-on-the-songs-of-ascents-v1-cover-back.webp`, `homilies-on-the-songs-of-ascents-v1-cover-spine.webp`, `homilies-on-the-songs-of-ascents-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 65,761 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## Homilies on the Songs of Ascents (Modern English)

Our English translation of Augustine's sermons on the fifteen Songs of Ascents (Psalms 120-134), made from the Benedictines' Latin (1681, reprinted 1845) and checked against it section by section, with explanatory notes.

- folder: `books/augustine/homilies-on-the-songs-of-ascents`
- version v1: tag `augustine/homilies-on-the-songs-of-ascents/modern/v1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (augustine/homilies-on-the-songs-of-ascents/v1).
- files: `homilies-on-the-songs-of-ascents-v1-cover-modern-front.png`, `homilies-on-the-songs-of-ascents-v1-cover-modern.pdf`, `homilies-on-the-songs-of-ascents-v1-modern.epub`, `homilies-on-the-songs-of-ascents-v1-modern.pdf`, `homilies-on-the-songs-of-ascents-v1-modern-reader.html`, `homilies-on-the-songs-of-ascents-v1-cover-modern-back.webp`, `homilies-on-the-songs-of-ascents-v1-cover-modern-spine.webp`, `homilies-on-the-songs-of-ascents-v1-cover-modern-front.webp`

## On Christian Doctrine

Augustine's four books On Christian Doctrine, with our own English translation: the Benedictines' Latin, typed from the printed page, and a new translation into modern English checked against it, with notes.

- folder: `books/augustine/on-christian-doctrine`
- version v1: tag `augustine/on-christian-doctrine/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of De doctrina christiana, Patrologia Latina 34 (Paris, 1845). Method and list: source/SOURCES.md <https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_34>, `source/de-doctrina-christiana-1845.thml.xml` (sha256 `8fab10137c398e24…`)
- witness: Other machine readings of the same volume, compared word by word
- files: `on-christian-doctrine-v1-cover-front.png`, `on-christian-doctrine-v1-cover.pdf`, `on-christian-doctrine-v1.epub`, `on-christian-doctrine-v1.pdf`, `on-christian-doctrine-v1-reader.html`, `on-christian-doctrine-v1-compare.html`, `on-christian-doctrine-v1-parallel.html`, `on-christian-doctrine-v1-cover-back.webp`, `on-christian-doctrine-v1-cover-spine.webp`, `on-christian-doctrine-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 40,599 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## On Christian Doctrine (Modern English)

Our English translation of Augustine's four books On Christian Doctrine, made from the Benedictines' Latin and checked against it section by section, with notes.

- folder: `books/augustine/on-christian-doctrine`
- version v1: tag `augustine/on-christian-doctrine/modern/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (augustine/on-christian-doctrine/v1).
- files: `on-christian-doctrine-v1-cover-modern-front.png`, `on-christian-doctrine-v1-cover-modern.pdf`, `on-christian-doctrine-v1-modern.epub`, `on-christian-doctrine-v1-modern.pdf`, `on-christian-doctrine-v1-modern-reader.html`, `on-christian-doctrine-v1-cover-modern-back.webp`, `on-christian-doctrine-v1-cover-modern-spine.webp`, `on-christian-doctrine-v1-cover-modern-front.webp`

## On Lying and Other Books on the Christian Life

Augustine's works on lying, manual work, patience and care for the dead, with our own English translation: the Latin of the Vienna critical edition (1900), typed from the printed page, and a new translation into modern English checked against it, with notes.

- folder: `books/augustine/on-lying-and-other-books`
- version v1: tag `augustine/on-lying-and-other-books/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of De mendacio, Contra mendacium, De opere monachorum, De patientia and De cura pro mortuis gerenda, ed. Zycha, CSEL 41 (Vienna, 1900). Method and list: source/SOURCES.md <https://archive.org/details/sanctiavreliavg01zychgoog>, `source/de-mendacio-et-alia-1900.thml.xml` (sha256 `c16998845b7578fb…`)
- witness: The Benedictines' text in Migne, Patrologia Latina 40 (Paris, 1845), compared by machine word by word <https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_40>
- files: `on-lying-and-other-books-v1-cover-front.png`, `on-lying-and-other-books-v1-cover.pdf`, `on-lying-and-other-books-v1.epub`, `on-lying-and-other-books-v1.pdf`, `on-lying-and-other-books-v1-reader.html`, `on-lying-and-other-books-v1-compare.html`, `on-lying-and-other-books-v1-parallel.html`, `on-lying-and-other-books-v1-cover-back.webp`, `on-lying-and-other-books-v1-cover-spine.webp`, `on-lying-and-other-books-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 48,671 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## On Lying and Other Books on the Christian Life (Modern English)

Our English translation of Augustine's works on lying, manual work, patience and care for the dead, made from the Latin of the Vienna critical edition (1900) and checked against it section by section, with notes.

- folder: `books/augustine/on-lying-and-other-books`
- version v1: tag `augustine/on-lying-and-other-books/modern/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (augustine/on-lying-and-other-books/v1).
- files: `on-lying-and-other-books-v1-cover-modern-front.png`, `on-lying-and-other-books-v1-cover-modern.pdf`, `on-lying-and-other-books-v1-modern.epub`, `on-lying-and-other-books-v1-modern.pdf`, `on-lying-and-other-books-v1-modern-reader.html`, `on-lying-and-other-books-v1-cover-modern-back.webp`, `on-lying-and-other-books-v1-cover-modern-spine.webp`, `on-lying-and-other-books-v1-cover-modern-front.webp`

## On Marriage and Virginity

Augustine's works on marriage, virginity, widowhood and continence, with our own English translation: the Latin of the Vienna critical edition (1900), typed from the printed page, and a new translation into modern English checked against it, with notes.

- folder: `books/augustine/on-marriage-and-virginity`
- version v1: tag `augustine/on-marriage-and-virginity/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of De bono coniugali, De sancta uirginitate, De bono uiduitatis and De continentia, ed. Zycha, CSEL 41 (Vienna, 1900). Method and list: source/SOURCES.md <https://archive.org/details/sanctiavreliavg01zychgoog>, `source/de-coniugio-et-uirginitate-1900.thml.xml` (sha256 `328d76470e4d1b3f…`)
- witness: The Benedictines' text in Migne, Patrologia Latina 40 (Paris, 1845), compared by machine word by word <https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_40>
- files: `on-marriage-and-virginity-v1-cover-front.png`, `on-marriage-and-virginity-v1-cover.pdf`, `on-marriage-and-virginity-v1.epub`, `on-marriage-and-virginity-v1.pdf`, `on-marriage-and-virginity-v1-reader.html`, `on-marriage-and-virginity-v1-compare.html`, `on-marriage-and-virginity-v1-parallel.html`, `on-marriage-and-virginity-v1-cover-back.webp`, `on-marriage-and-virginity-v1-cover-spine.webp`, `on-marriage-and-virginity-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 37,643 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## On Marriage and Virginity (Modern English)

Our English translation of Augustine's works on marriage, virginity, widowhood and continence, made from the Latin of the Vienna critical edition (1900) and checked against it section by section, with notes.

- folder: `books/augustine/on-marriage-and-virginity`
- version v1: tag `augustine/on-marriage-and-virginity/modern/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (augustine/on-marriage-and-virginity/v1).
- files: `on-marriage-and-virginity-v1-cover-modern-front.png`, `on-marriage-and-virginity-v1-cover-modern.pdf`, `on-marriage-and-virginity-v1-modern.epub`, `on-marriage-and-virginity-v1-modern.pdf`, `on-marriage-and-virginity-v1-modern-reader.html`, `on-marriage-and-virginity-v1-cover-modern-back.webp`, `on-marriage-and-virginity-v1-cover-modern-spine.webp`, `on-marriage-and-virginity-v1-cover-modern-front.webp`

## On the Trinity, Volume I

Books 1 to 8 of Augustine's On the Trinity, with our own English translation: the Benedictines' Latin, typed from the printed page, and a new translation into modern English checked against it, with notes.

- folder: `books/augustine/on-the-trinity-1`
- version v1: tag `augustine/on-the-trinity-1/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of De Trinitate, books 1 to 8, Patrologia Latina 42 (Paris, 1886 printing). Method and list: source/SOURCES.md <https://archive.org/details/patrologiaecursu0042mign>, `source/de-trinitate-1-1886.thml.xml` (sha256 `d09b82a5bd3c8cc1…`)
- witness: The first printing of the same volume (Paris, 1845), compared word by word <https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_42>
- files: `on-the-trinity-1-v1-cover-front.png`, `on-the-trinity-1-v1-cover.pdf`, `on-the-trinity-1-v1.epub`, `on-the-trinity-1-v1.pdf`, `on-the-trinity-1-v1-reader.html`, `on-the-trinity-1-v1-compare.html`, `on-the-trinity-1-v1-parallel.html`, `on-the-trinity-1-v1-cover-back.webp`, `on-the-trinity-1-v1-cover-spine.webp`, `on-the-trinity-1-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 59,380 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## On the Trinity, Volume I (Modern English)

Our English translation of books 1 to 8 of Augustine's On the Trinity, made from the Benedictines' Latin and checked against it section by section, with notes.

- folder: `books/augustine/on-the-trinity-1`
- version v1: tag `augustine/on-the-trinity-1/modern/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (augustine/on-the-trinity-1/v1).
- files: `on-the-trinity-1-v1-cover-modern-front.png`, `on-the-trinity-1-v1-cover-modern.pdf`, `on-the-trinity-1-v1-modern.epub`, `on-the-trinity-1-v1-modern.pdf`, `on-the-trinity-1-v1-modern-reader.html`, `on-the-trinity-1-v1-cover-modern-back.webp`, `on-the-trinity-1-v1-cover-modern-spine.webp`, `on-the-trinity-1-v1-cover-modern-front.webp`

## On the Trinity, Volume II

Books 9 to 15 of Augustine's On the Trinity, with our own English translation: the Benedictines' Latin, typed from the printed page, and a new translation into modern English checked against it, with notes.

- folder: `books/augustine/on-the-trinity-2`
- version v1: tag `augustine/on-the-trinity-2/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of De Trinitate, books 9 to 15, Patrologia Latina 42 (Paris, 1886 printing). Method and list: source/SOURCES.md <https://archive.org/details/patrologiaecursu0042mign>, `source/de-trinitate-2-1886.thml.xml` (sha256 `4af0dec5224bbb74…`)
- witness: The first printing of the same volume (Paris, 1845), compared word by word <https://archive.org/details/bim_early-english-books-1641-1700_patrologiae-cursus-completus-_1845_42>
- files: `on-the-trinity-2-v1-cover-front.png`, `on-the-trinity-2-v1-cover.pdf`, `on-the-trinity-2-v1.epub`, `on-the-trinity-2-v1.pdf`, `on-the-trinity-2-v1-reader.html`, `on-the-trinity-2-v1-compare.html`, `on-the-trinity-2-v1-parallel.html`, `on-the-trinity-2-v1-cover-back.webp`, `on-the-trinity-2-v1-cover-spine.webp`, `on-the-trinity-2-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 57,703 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## On the Trinity, Volume II (Modern English)

Our English translation of books 9 to 15 of Augustine's On the Trinity, made from the Benedictines' Latin and checked against it section by section, with notes.

- folder: `books/augustine/on-the-trinity-2`
- version v1: tag `augustine/on-the-trinity-2/modern/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (augustine/on-the-trinity-2/v1).
- files: `on-the-trinity-2-v1-cover-modern-front.png`, `on-the-trinity-2-v1-cover-modern.pdf`, `on-the-trinity-2-v1-modern.epub`, `on-the-trinity-2-v1-modern.pdf`, `on-the-trinity-2-v1-modern-reader.html`, `on-the-trinity-2-v1-cover-modern-back.webp`, `on-the-trinity-2-v1-cover-modern-spine.webp`, `on-the-trinity-2-v1-cover-modern-front.webp`

## Writings on Grace, Volume I

Augustine's first three works on grace, On the Merits and Forgiveness of Sins, On the Spirit and the Letter, and On Nature and Grace, with our own English translation: the Latin of the Vienna critical edition (1913), typed from the printed page, and a new translation into modern English checked against it, with notes.

- folder: `books/augustine/writings-on-grace-1`
- version v1: tag `augustine/writings-on-grace-1/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of De peccatorum meritis et remissione, De spiritu et littera and De natura et gratia, ed. Urba and Zycha, CSEL 60 (Vienna, 1913). Method and list: source/SOURCES.md <https://archive.org/details/corpusscriptorum60auguuoft>, `source/writings-on-grace-1-1913.thml.xml` (sha256 `22a5e79eee86691d…`)
- witness: The Benedictines' text in Migne, Patrologia Latina 44 (Paris, 1845), compared by machine word by word <https://archive.org/details/patrologiaecursu0044mign>
- files: `writings-on-grace-1-v1-cover-front.png`, `writings-on-grace-1-v1-cover.pdf`, `writings-on-grace-1-v1.epub`, `writings-on-grace-1-v1.pdf`, `writings-on-grace-1-v1-reader.html`, `writings-on-grace-1-v1-compare.html`, `writings-on-grace-1-v1-parallel.html`, `writings-on-grace-1-v1-cover-back.webp`, `writings-on-grace-1-v1-cover-spine.webp`, `writings-on-grace-1-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 69,685 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## Writings on Grace, Volume I (Modern English)

Our English translation of Augustine's first three works on grace, On the Merits and Forgiveness of Sins, On the Spirit and the Letter, and On Nature and Grace, made from the Latin of the Vienna critical edition (1913) and checked against it section by section, with notes.

- folder: `books/augustine/writings-on-grace-1`
- version v1: tag `augustine/writings-on-grace-1/modern/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (augustine/writings-on-grace-1/v1).
- files: `writings-on-grace-1-v1-cover-modern-front.png`, `writings-on-grace-1-v1-cover-modern.pdf`, `writings-on-grace-1-v1-modern.epub`, `writings-on-grace-1-v1-modern.pdf`, `writings-on-grace-1-v1-modern-reader.html`, `writings-on-grace-1-v1-cover-modern-back.webp`, `writings-on-grace-1-v1-cover-modern-spine.webp`, `writings-on-grace-1-v1-cover-modern-front.webp`

## Writings on Grace, Volume II

Augustine's four books on the soul and its origin and his four against two letters of the Pelagians, with our own English translation: the Latin of the Vienna critical edition (1913), typed from the printed page, and a new translation into modern English checked against it, with notes.

- folder: `books/augustine/writings-on-grace-2`
- version v1: tag `augustine/writings-on-grace-2/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of De anima et eius origine and Contra duas epistulas Pelagianorum, ed. Urba and Zycha, CSEL 60 (Vienna, 1913). Method and list: source/SOURCES.md <https://archive.org/details/corpusscriptorum60auguuoft>, `source/writings-on-grace-2-1913.thml.xml` (sha256 `cdefcbd3daeea0f5…`)
- witness: The Benedictines' text in Migne, Patrologia Latina 44 (Paris, 1845), compared by machine word by word <https://archive.org/details/patrologiaecursu0044mign>
- files: `writings-on-grace-2-v1-cover-front.png`, `writings-on-grace-2-v1-cover.pdf`, `writings-on-grace-2-v1.epub`, `writings-on-grace-2-v1.pdf`, `writings-on-grace-2-v1-reader.html`, `writings-on-grace-2-v1-compare.html`, `writings-on-grace-2-v1-parallel.html`, `writings-on-grace-2-v1-cover-back.webp`, `writings-on-grace-2-v1-cover-spine.webp`, `writings-on-grace-2-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 64,238 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## Writings on Grace, Volume II (Modern English)

Our English translation of Augustine's four books on the soul and its origin and his four against two letters of the Pelagians, made from the Latin of the Vienna critical edition (1913) and checked against it section by section, with notes.

- folder: `books/augustine/writings-on-grace-2`
- version v1: tag `augustine/writings-on-grace-2/modern/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (augustine/writings-on-grace-2/v1).
- files: `writings-on-grace-2-v1-cover-modern-front.png`, `writings-on-grace-2-v1-cover-modern.pdf`, `writings-on-grace-2-v1-modern.epub`, `writings-on-grace-2-v1-modern.pdf`, `writings-on-grace-2-v1-modern-reader.html`, `writings-on-grace-2-v1-cover-modern-back.webp`, `writings-on-grace-2-v1-cover-modern-spine.webp`, `writings-on-grace-2-v1-cover-modern-front.webp`

## Writings on Grace, Volume III

Augustine's four works against Pelagius and his followers in the order of the critical edition, from On Man's Perfection in Righteousness to On Marriage and Desire, with our own English translation: the Latin of the Vienna critical edition (1902), typed from the printed page, and a new translation into modern English checked against it, with notes.

- folder: `books/augustine/writings-on-grace-3`
- version v1: tag `augustine/writings-on-grace-3/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of De perfectione iustitiae hominis, De gestis Pelagii, De gratia Christi et de peccato originali and De nuptiis et concupiscentia, ed. Urba and Zycha, CSEL 42 (Vienna, 1902). Method and list: source/SOURCES.md <https://archive.org/details/CorpusScriptorumEcclesiasticorumLatinorum42>, `source/writings-on-grace-3-1902.thml.xml` (sha256 `cb70acee99c247a3…`)
- witness: The Benedictines' text in Migne, Patrologia Latina 44 (Paris, 1845), compared by machine word by word <https://archive.org/details/patrologiaecursu0044mign>
- files: `writings-on-grace-3-v1-cover-front.png`, `writings-on-grace-3-v1-cover.pdf`, `writings-on-grace-3-v1.epub`, `writings-on-grace-3-v1.pdf`, `writings-on-grace-3-v1-reader.html`, `writings-on-grace-3-v1-compare.html`, `writings-on-grace-3-v1-parallel.html`, `writings-on-grace-3-v1-cover-back.webp`, `writings-on-grace-3-v1-cover-spine.webp`, `writings-on-grace-3-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 68,964 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## Writings on Grace, Volume III (Modern English)

Our English translation of Augustine's four works against Pelagius and his followers in the order of the critical edition, from On Man's Perfection in Righteousness to On Marriage and Desire, made from the Latin of the Vienna critical edition (1902) and checked against it section by section, with notes.

- folder: `books/augustine/writings-on-grace-3`
- version v1: tag `augustine/writings-on-grace-3/modern/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (augustine/writings-on-grace-3/v1).
- files: `writings-on-grace-3-v1-cover-modern-front.png`, `writings-on-grace-3-v1-cover-modern.pdf`, `writings-on-grace-3-v1-modern.epub`, `writings-on-grace-3-v1-modern.pdf`, `writings-on-grace-3-v1-modern-reader.html`, `writings-on-grace-3-v1-cover-modern-back.webp`, `writings-on-grace-3-v1-cover-modern-spine.webp`, `writings-on-grace-3-v1-cover-modern-front.webp`

## Writings on Grace, Volume IV

Augustine's last four books on grace, with our own English translation: the Benedictines' Latin, typed from the printed page, and a new translation into modern English checked against it, with notes.

- folder: `books/augustine/writings-on-grace-4`
- version v1: tag `augustine/writings-on-grace-4/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of four books of Augustine on grace, Patrologia Latina 44-45 (Paris, 1845). Method and list: source/SOURCES.md <https://archive.org/details/patrologiaecursu0044mign>, `source/writings-on-grace-4-1845.thml.xml` (sha256 `12a0970434b38c62…`)
- witness: Other machine readings of the same volumes, compared word by word <https://archive.org/details/patrologiaecursu0045mign>
- files: `writings-on-grace-4-v1-cover-front.png`, `writings-on-grace-4-v1-cover.pdf`, `writings-on-grace-4-v1.epub`, `writings-on-grace-4-v1.pdf`, `writings-on-grace-4-v1-reader.html`, `writings-on-grace-4-v1-compare.html`, `writings-on-grace-4-v1-parallel.html`, `writings-on-grace-4-v1-cover-back.webp`, `writings-on-grace-4-v1-cover-spine.webp`, `writings-on-grace-4-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 54,344 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## Writings on Grace, Volume IV (Modern English)

Our English translation of Augustine's last four books on grace, made from the Benedictines' Latin and checked against it section by section, with notes.

- folder: `books/augustine/writings-on-grace-4`
- version v1: tag `augustine/writings-on-grace-4/modern/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (augustine/writings-on-grace-4/v1).
- files: `writings-on-grace-4-v1-cover-modern-front.png`, `writings-on-grace-4-v1-cover-modern.pdf`, `writings-on-grace-4-v1-modern.epub`, `writings-on-grace-4-v1-modern.pdf`, `writings-on-grace-4-v1-modern-reader.html`, `writings-on-grace-4-v1-cover-modern-back.webp`, `writings-on-grace-4-v1-cover-modern-spine.webp`, `writings-on-grace-4-v1-cover-modern-front.webp`

## The Gospel Minister’s Maintenance Vindicated

Keach's The Gospel Minister's Maintenance Vindicated from the printing of 1689, EEBO-TCP A47561, the transcription's slips corrected from the page images.

- folder: `books/benjamin-keach/the-gospel-ministers-maintenance-vindicated`
- version v1: tag `benjamin-keach/the-gospel-ministers-maintenance-vindicated/v1`, signed off 2026-12-05 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 1 of this paperback
- source: EEBO-TCP A47561 <https://github.com/textcreationpartnership/A47561>, `source/A47561.tcp.xml` (sha256 `d32ccf28ea10724b…`)
- source: Our corrections to the TCP transcription (CC0), each read on the page images of the 1689 printing the TCP was keyed from; the TCP file itself is untouched <https://archive.org/details/bim_early-english-books-1641-1700_the-gospel-ministers-ma_knollys-hanserd_1689>, `source/A47561.supplied.xml` (sha256 `e9ad9d8458ea41ca…`)
- files: `the-gospel-ministers-maintenance-vindicated-v1.pdf`, `the-gospel-ministers-maintenance-vindicated-v1-cover.pdf`, `the-gospel-ministers-maintenance-vindicated-v1-cover-front.png`, `the-gospel-ministers-maintenance-vindicated-v1.epub`, `the-gospel-ministers-maintenance-vindicated-v1-reader.html`, `the-gospel-ministers-maintenance-vindicated-v1-compare.html`, `the-gospel-ministers-maintenance-vindicated-v1-cover-back.webp`, `the-gospel-ministers-maintenance-vindicated-v1-cover-spine.webp`, `the-gospel-ministers-maintenance-vindicated-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 23,854 printed words; 70.4% as printed
- changed in form only (spelling, case, punctuation): 6,920 words (29.0%)
- grammar modernized (hath -> has, thou -> you): 4 words (0.0%)
- changed in wording (emendations): 126 words (0.5%); 34 words added, 61 removed
- gaps in the transcription: 392, 392 restored, 0 left open

## The Gospel Minister’s Maintenance Vindicated (Modern English)

Keach's The Gospel Minister's Maintenance Vindicated from the printing of 1689, EEBO-TCP A47561, the transcription's slips corrected from the page images.

- folder: `books/benjamin-keach/the-gospel-ministers-maintenance-vindicated`
- version v1: tag `benjamin-keach/the-gospel-ministers-maintenance-vindicated/modern/v1`, signed off 2026-12-05 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (benjamin-keach/the-gospel-ministers-maintenance-vindicated/v1).
- files: `the-gospel-ministers-maintenance-vindicated-v1-modern.pdf`, `the-gospel-ministers-maintenance-vindicated-v1-cover-modern.pdf`, `the-gospel-ministers-maintenance-vindicated-v1-cover-modern-front.png`, `the-gospel-ministers-maintenance-vindicated-v1-modern.epub`, `the-gospel-ministers-maintenance-vindicated-v1-modern-reader.html`, `the-gospel-ministers-maintenance-vindicated-v1-cover-modern-back.webp`, `the-gospel-ministers-maintenance-vindicated-v1-cover-modern-spine.webp`, `the-gospel-ministers-maintenance-vindicated-v1-cover-modern-front.webp`

## All of Grace

Spurgeon's All of Grace in the words of the 1886 printing (New York, Robert Carter & Brothers), newly transcribed from the page images, in place of CCEL's reworded text.

- folder: `books/charles-spurgeon/all-of-grace`
- version v17: tag `charles-spurgeon/all-of-grace/v17`, signed off 2026-11-18 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 17 of this paperback
- source: Our transcription (CC0) of All of Grace (New York: Robert Carter & Brothers, 1886): Kraken OCR of the archive.org scan corrected by four witnesses and the page images: source/SOURCES.md <https://archive.org/details/allofgraceearnes00spur>, `source/grace.thml.xml` (sha256 `2ca49ee46a82525d…`)
- witness: Monergism's PDF (2015), which follows CCEL's text: source/proofread-report.md <https://www.monergism.com/>
- witness: CCEL ThML of All of Grace, a modernized revision that rewords and drops passages, kept as source/grace.ccel.witness.xml: source/SOURCES.md <https://www.ccel.org/ccel/s/spurgeon/grace.xml>
- witness: GLM-OCR, Tesseract and archive.org's OCR of the 1886 scan, voters in the transcription (2026-11-01): source/SOURCES.md <https://archive.org/details/allofgraceearnes00spur>
- files: `all-of-grace-v17.pdf`, `all-of-grace-v17-cover.pdf`, `all-of-grace-v17-cover-front.png`, `all-of-grace-v17.epub`, `all-of-grace-v17-reader.html`, `all-of-grace-v17-compare.html`, `all-of-grace-v17-cover-back.webp`, `all-of-grace-v17-cover-spine.webp`, `all-of-grace-v17-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 34,717 printed words; 99.7% as printed
- changed in form only (spelling, case, punctuation): 98 words (0.3%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 17 words (0.0%); 1 words added, 1 removed
- gaps in the transcription: none

## All of Grace (Modern English)

Spurgeon's All of Grace in the words of the 1886 printing (New York, Robert Carter & Brothers), newly transcribed from the page images, in place of CCEL's reworded text.

- folder: `books/charles-spurgeon/all-of-grace`
- version v3: tag `charles-spurgeon/all-of-grace/modern/v3`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 3 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v17
- sign-off note: Based on: the Classic v17 (charles-spurgeon/all-of-grace/v17).
- files: `all-of-grace-v3-modern.epub`, `all-of-grace-v3-modern.pdf`, `all-of-grace-v3-cover-modern-front.png`, `all-of-grace-v3-cover-modern.pdf`, `all-of-grace-v3-modern-reader.html`, `all-of-grace-v3-cover-modern-back.webp`, `all-of-grace-v3-cover-modern-spine.webp`, `all-of-grace-v3-cover-modern-front.webp`

## Morning and Evening

Spurgeon's Morning by Morning (1866) and Evening by Evening (1868) in their first text, newly transcribed from the first New York printings' page images with the London first printings' wording, in place of the later revised text most editions follow; one ebook day by day, two paperbacks.

- folder: `books/charles-spurgeon/morning-and-evening`
- version v1: tag `charles-spurgeon/morning-and-evening/v1`, signed off 2026-12-07 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of this paperback
- source: The two transcriptions below in one ThML book, day by day (source/transcription/combine.py): the file the pipeline reads, `source/morning-and-evening.thml.xml` (sha256 `dfdb0845522af24c…`)
- source: Our transcription (CC0) of Morning by Morning (New York: Sheldon and Company, 1866): Kraken OCR of the archive.org scan voted on with Tesseract, other copies' OCR, London 1866 and CCEL, doubts read on the page images; London's wording where it differs: work/morning-and-evening/transcription/REPORT.md <https://archive.org/details/morningbymorning01spur>, `source/transcription/morning-1866.thml.xml` (sha256 `9df4d77ac7935dbb…`)
- source: Our transcription (CC0) of Evening by Evening (New York: Robert Carter and Brothers, 1868), made the same way with London 1868 ("Fifteenth Thousand"): work/morning-and-evening/transcription-evening/REPORT.md <https://archive.org/details/eveningbyevenin00spur>, `source/transcription/evening-1868.thml.xml` (sha256 `5b54da0679f9be64…`)
- source: CCEL ThML of Morning and Evening, Spurgeon's later revised text, kept untouched as a witness only (it voted on words in the transcription) <https://www.ccel.org/ccel/s/spurgeon/morneve.xml>, `source/morneve.ccel.witness.xml` (sha256 `3512797ae879d4fd…`)
- witness: Morning by Morning, London: Passmore and Alabaster, 1866 (Google Books Fec_AAAAcAAJ, its OCR text): the wording where it differs from New York's <https://books.google.com/books?id=Fec_AAAAcAAJ>
- witness: Evening by Evening, London: Passmore and Alabaster, 1868, "Fifteenth Thousand" (Google Books tddf9C4dlUMC, its OCR text): the wording where it differs from New York's <https://books.google.com/books?id=tddf9C4dlUMC>
- witness: Tesseract and archive.org's OCR of other New York copies, voters in the transcription (2026-12-06): work/morning-and-evening/transcription*/REPORT.md <https://archive.org/details/eveningbyevenin00spur>
- files: `morning-and-evening-v1-cover-front.png`, `morning-and-evening-v1-cover-vol-1-front.png`, `morning-and-evening-v1-cover-vol-1.pdf`, `morning-and-evening-v1-cover-vol-2-front.png`, `morning-and-evening-v1-cover-vol-2.pdf`, `morning-and-evening-v1-vol-1.pdf`, `morning-and-evening-v1-vol-2.pdf`, `morning-and-evening-v1.epub`, `morning-and-evening-v1-reader.html`, `morning-and-evening-v1-compare.html`, `morning-and-evening-v1-daily.html`, `morning-and-evening-v1-cover-vol-1-back.webp`, `morning-and-evening-v1-cover-vol-1-spine.webp`, `morning-and-evening-v1-cover-vol-1-front.webp`, `morning-and-evening-v1-cover-vol-2-back.webp`, `morning-and-evening-v1-cover-vol-2-spine.webp`, `morning-and-evening-v1-cover-vol-2-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 266,336 printed words; 99.0% as printed
- changed in form only (spelling, case, punctuation): 2,302 words (0.9%)
- grammar modernized (hath -> has, thou -> you): 7 words (0.0%)
- changed in wording (emendations): 230 words (0.1%); 3 words added, 106 removed
- gaps in the transcription: none

## Morning and Evening

Spurgeon's Morning by Morning and Evening by Evening in modern English, from the first text of 1866 and 1868: every reading whole, his voice kept, Scripture from the Berean Standard Bible and plural you marked you⁺; one ebook day by day, two paperbacks.

- folder: `books/charles-spurgeon/morning-and-evening`
- version v1.1: tag `charles-spurgeon/morning-and-evening/modern/v1.1`, signed off 2026-12-12 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- a point version: an improved ebook after Lulu revision 1; the print PDFs are that revision's (v1, built from its tag)
- sign-off note: Based on: the Classic v1 (charles-spurgeon/morning-and-evening/v1).

Tools: the folder as at v1; the ebook as colophon 0.84.0 builds it (morning-and-evening-modern.epub: 128 files changed).

Print: the same as v1, page for page (Lulu revision 1).
- files: `morning-and-evening-v1-cover-modern-front.png`, `morning-and-evening-v1.1-modern.epub`, `morning-and-evening-v1-cover-vol-1-modern.pdf`, `morning-and-evening-v1-cover-vol-2-modern.pdf`, `morning-and-evening-v1-vol-1-modern.pdf`, `morning-and-evening-v1-vol-2-modern.pdf`, `morning-and-evening-v1.1-modern-reader.html`, `morning-and-evening-v1.1-modern-daily.html`, `morning-and-evening-v1-cover-vol-1-modern-back.webp`, `morning-and-evening-v1-cover-vol-1-modern-spine.webp`, `morning-and-evening-v1-cover-vol-1-modern-front.webp`, `morning-and-evening-v1-cover-vol-2-modern-back.webp`, `morning-and-evening-v1-cover-vol-2-modern-spine.webp`, `morning-and-evening-v1-cover-vol-2-modern-front.webp`

## The Unity of the Catholic Church and Other Treatises

Eleven treatises of Cyprian of Carthage, among them The Unity of the Catholic Church, On the Lapsed, On the Lord's Prayer, On Mortality and On Works and Alms, with our own English translation: the Latin of Hartel's critical edition (1868), typed from the printed page, and a new translation into modern English checked against it, with notes.

- folder: `books/cyprian/on-the-unity-of-the-church`
- version v1: tag `cyprian/on-the-unity-of-the-church/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of eleven treatises of Cyprian, ed. Hartel, CSEL 3.1 (Vienna, 1868). Method and list: source/SOURCES.md <https://archive.org/details/sthascicaecilic00hartgoog>, `source/tractatus-1868.thml.xml` (sha256 `60584016ebb637d8…`)
- witness: Another machine reading of the same print, compared word by word
- files: `on-the-unity-of-the-church-v1-cover-front.png`, `on-the-unity-of-the-church-v1-cover.pdf`, `on-the-unity-of-the-church-v1.epub`, `on-the-unity-of-the-church-v1.pdf`, `on-the-unity-of-the-church-v1-reader.html`, `on-the-unity-of-the-church-v1-compare.html`, `on-the-unity-of-the-church-v1-parallel.html`, `on-the-unity-of-the-church-v1-cover-back.webp`, `on-the-unity-of-the-church-v1-cover-spine.webp`, `on-the-unity-of-the-church-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 50,977 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## The Unity of the Catholic Church and Other Treatises (Modern English)

Our English translation of eleven treatises of Cyprian of Carthage, made from the Latin of Hartel's critical edition (1868) and checked against it section by section, with notes.

- folder: `books/cyprian/on-the-unity-of-the-church`
- version v1: tag `cyprian/on-the-unity-of-the-church/modern/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (cyprian/on-the-unity-of-the-church/v1).
- files: `on-the-unity-of-the-church-v1-cover-modern-front.png`, `on-the-unity-of-the-church-v1-cover-modern.pdf`, `on-the-unity-of-the-church-v1-modern.epub`, `on-the-unity-of-the-church-v1-modern.pdf`, `on-the-unity-of-the-church-v1-modern-reader.html`, `on-the-unity-of-the-church-v1-cover-modern-back.webp`, `on-the-unity-of-the-church-v1-cover-modern-spine.webp`, `on-the-unity-of-the-church-v1-cover-modern-front.webp`

## On Simony

What Gregory the Great preached and wrote against simony, 590-603: his homily to the bishops in the English of Patrick Boyle (1908) and thirty-seven letters in the English of James Barmby (1895, 1898).

- folder: `books/gregory-the-great/on-simony`
- version v1: tag `gregory-the-great/on-simony/v1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of this paperback
- source: Our text of James Barmby's translation of thirty-seven letters in A Select Library of Nicene and Post-Nicene Fathers, second series, vols. XII and XIII (New York: The Christian Literature Company, 1895 and 1898), begun from CCEL's text and corrected to scans of the prints, and of Patrick Boyle's A Homily of Saint Gregory the Great on the Pastoral Office (Dublin: M. H. Gill and Son, 1908), from a scan (CC0). Method: source/SOURCES.md <https://archive.org/details/selectlibraryofn12scha>, `source/barmby-boyle.thml.xml` (sha256 `e7f310ed658e18d5…`)
- witness: Boyle's homily, 1908, the scan our text of it was made from <https://archive.org/details/homilystgregory00greguoft>
- witness: Vol. XII, a second scan <https://archive.org/details/selectlibraryofn12schauoft>
- witness: Vol. XIII <https://archive.org/details/selectlibraryofn13schaff>
- witness: Vol. XIII, the printing of 1905 <https://archive.org/details/selectlibraryofn0013phil>
- files: `on-simony-v1-cover-front.png`, `on-simony-v1-cover.pdf`, `on-simony-v1.epub`, `on-simony-v1.pdf`, `on-simony-v1-reader.html`, `on-simony-v1-compare.html`, `on-simony-v1-cover-back.webp`, `on-simony-v1-cover-spine.webp`, `on-simony-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 33,514 printed words; 99.1% as printed
- changed in form only (spelling, case, punctuation): 261 words (0.8%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 50 words (0.1%); 8 words added, 9 removed
- gaps in the transcription: none

## On Simony (Modern English)

Two homilies, the decree of the council at Rome in 595 and thirty-seven letters of Gregory the Great against simony, in modern English: the letters are James Barmby's translation, modernized and corrected from the Latin of the Monumenta Germaniae Historica (Ewald and Hartmann) and of Migne; the homilies and the decree are newly translated, with notes.

- folder: `books/gregory-the-great/on-simony`
- version v1: tag `gregory-the-great/on-simony/modern/v1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (gregory-the-great/on-simony/v1).
- files: `on-simony-v1-cover-modern-front.png`, `on-simony-v1-cover-modern.pdf`, `on-simony-v1-modern.epub`, `on-simony-v1-modern.pdf`, `on-simony-v1-modern-reader.html`, `on-simony-v1-cover-modern-back.webp`, `on-simony-v1-cover-modern-spine.webp`, `on-simony-v1-cover-modern-front.webp`

## The Pastoral Rule

Gregory the Great's Pastoral Rule in the English of James Barmby, with his preface, corrected to the printing of 1895.

- folder: `books/gregory-the-great/the-pastoral-rule`
- version v1: tag `gregory-the-great/the-pastoral-rule/v1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of this paperback
- source: Our text of James Barmby's translation in A Select Library of Nicene and Post-Nicene Fathers, second series, vol. XII (New York: The Christian Literature Company, 1895) (CC0): begun from CCEL's text and corrected to scans of the print. Method: source/SOURCES.md <https://archive.org/details/selectlibraryofn12scha>, `source/barmby-1895.thml.xml` (sha256 `fd48fde95aa417f8…`)
- witness: A second scan of the same volume <https://archive.org/details/selectlibraryofn12schauoft>
- files: `the-pastoral-rule-v1-cover-front.png`, `the-pastoral-rule-v1-cover.pdf`, `the-pastoral-rule-v1.epub`, `the-pastoral-rule-v1.pdf`, `the-pastoral-rule-v1-reader.html`, `the-pastoral-rule-v1-compare.html`, `the-pastoral-rule-v1-cover-back.webp`, `the-pastoral-rule-v1-cover-spine.webp`, `the-pastoral-rule-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 68,480 printed words; 98.6% as printed
- changed in form only (spelling, case, punctuation): 894 words (1.3%)
- grammar modernized (hath -> has, thou -> you): 1 words (0.0%)
- changed in wording (emendations): 96 words (0.1%); 6 words added, 6 removed
- gaps in the transcription: none

## The Pastoral Rule (Modern English)

Gregory the Great's Pastoral Rule in modern English: James Barmby's translation of 1895, modernized, and corrected from the Latin of the Benedictine edition as H. R. Bramley (Oxford, 1874) and Migne print it, with notes.

- folder: `books/gregory-the-great/the-pastoral-rule`
- version v1: tag `gregory-the-great/the-pastoral-rule/modern/v1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (gregory-the-great/the-pastoral-rule/v1).
- files: `the-pastoral-rule-v1-cover-modern-front.png`, `the-pastoral-rule-v1-cover-modern.pdf`, `the-pastoral-rule-v1-modern.epub`, `the-pastoral-rule-v1-modern.pdf`, `the-pastoral-rule-v1-modern-reader.html`, `the-pastoral-rule-v1-cover-modern-back.webp`, `the-pastoral-rule-v1-cover-modern-spine.webp`, `the-pastoral-rule-v1-cover-modern-front.webp`

## On Simony

Jan Hus's Czech treatise On Simony (1413), with our own English translation: the Czech of Václav Novotný's edition (1907), transcribed and checked word by word against the printed page, and a new translation into modern English with Novotný's notes and our own, every note checked against a source.

- folder: `books/jan-hus/hus-on-simony`
- version v1: tag `jan-hus/hus-on-simony/v1`, signed off 2026-12-18 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 1 of this paperback
- source: Our transcription of Mistr Jan Hus, O svatokupectví, ed. Václav Novotný (Prague: J. Otto, 1907), pp. 3-156 (CC0): begun from the Simony Reading Room's transcription and corrected word by word against the page images and then read a second time in full (about 2,130 corrections, with two OCR readings of the scan as witnesses), Novotný's section letters as each chapter's divisions. Method: source/SOURCES.md <https://simony.sellingjesus.org/d/hus-simony.pdf>, `source/o-svatokupectvi-1907.thml.xml` (sha256 `a1042bc4d541bbdc…`)
- witness: The Simony Reading Room (Conley Owens): a Czech transcription and an English translation of O svatokupectví, both public domain by its author's wish; the transcription was the starting text of ours, the translation a cross-check of ours, chapter by chapter <https://simony.sellingjesus.org/readings>
- witness: Mistra Jana Husi Sebrané spisy české, ed. K. J. Erben, vol. 1 (Prague, 1865): an earlier edition, consulted at hard places <https://archive.org/details/sebranespisyesk01husjuoft>
- files: `hus-on-simony-v1-cover-front.png`, `hus-on-simony-v1-cover.pdf`, `hus-on-simony-v1-on-simony.epub`, `hus-on-simony-v1-on-simony.pdf`, `hus-on-simony-v1-on-simony-reader.html`, `hus-on-simony-v1-on-simony-compare.html`, `hus-on-simony-v1-on-simony-parallel.html`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 32,157 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 12 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## On Simony (Modern English)

Our English translation of Jan Hus's On Simony (1413) from the Old Czech of Václav Novotný's edition (1907), in modern English: Scripture from the Berean Standard Bible, Novotný's section letters, his notes and our own explanatory notes in the footnotes, every note checked against a source.

- folder: `books/jan-hus/hus-on-simony`
- version v1: tag `jan-hus/hus-on-simony/modern/v1`, signed off 2026-12-18 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (jan-hus/hus-on-simony/v1).
- files: `hus-on-simony-v1-cover-modern-front.png`, `hus-on-simony-v1-cover-modern.pdf`, `hus-on-simony-v1-on-simony-modern.epub`, `hus-on-simony-v1-on-simony-modern.pdf`, `hus-on-simony-v1-on-simony-modern-reader.html`, `hus-on-simony-v1-cover-modern-back.webp`, `hus-on-simony-v1-cover-modern-spine.webp`, `hus-on-simony-v1-cover-modern-front.webp`

## Commentary on the Minor Prophets

Jerome's commentaries on the twelve Minor Prophets, in two paperback volumes: a new English translation from the Latin of Migne's Patrologia Latina, volume 25 (1865), with notes and an index of Scripture.

- folder: `books/jerome/commentary-on-the-minor-prophets`
- version v1: tag `jerome/commentary-on-the-minor-prophets/v1`, signed off 2026-12-29 by Courtney
- template: -
- print: Lulu revision 1 of this paperback
- a print set: paperbacks only, no ebook
- source: Commentary on Hosea; Latin of Migne, Patrologia Latina 25 (the 1865 printing), columns 815-946, with a new English translation, for Common Weal Press, `../commentaries/hosea/source/hosea.tei.xml` (sha256 `a96e9fd1b63f2cfb…`)
- source: Commentary on Joel; Latin of Migne, Patrologia Latina 25 (the 1865 printing), columns 947-988, with a new English translation, for Common Weal Press, `../commentaries/joel/source/joel.tei.xml` (sha256 `8e01e2c2d6ee3895…`)
- source: Commentary on Amos; Latin of Migne, Patrologia Latina 25 (the 1865 printing), columns 989-1096, with a new English translation, for Common Weal Press, `../commentaries/amos/source/amos.tei.xml` (sha256 `09dba2d9496998a4…`)
- source: Commentary on Obadiah; Latin of Migne, Patrologia Latina 25 (the 1865 printing), columns 1097-1118, with a new English translation, for Common Weal Press, `../commentaries/obadiah/source/obadiah.tei.xml` (sha256 `4aede880edf45587…`)
- source: Commentary on Jonah; Latin of Migne, Patrologia Latina 25 (the 1865 printing), columns 1117-1152, with a new English translation, for Common Weal Press, `../commentaries/jonah/source/jonah.tei.xml` (sha256 `bf0bec5688e2821c…`)
- source: Commentary on Micah; Latin of Migne, Patrologia Latina 25 (the 1865 printing), columns 1151-1230, with a new English translation, for Common Weal Press, `../commentaries/micah/source/micah.tei.xml` (sha256 `eef5646c28529944…`)
- source: Commentary on Nahum; Latin of Migne, Patrologia Latina 25 (the 1865 printing), columns 1231-1272, with a new English translation, for Common Weal Press, `../commentaries/nahum/source/nahum.tei.xml` (sha256 `a06b8e03153eb8d7…`)
- source: Commentary on Habakkuk; Latin of Migne, Patrologia Latina 25 (the 1865 printing), columns 1273-1338, with a new English translation, for Common Weal Press, `../commentaries/habakkuk/source/habakkuk.tei.xml` (sha256 `1b7081cd5f648146…`)
- source: Commentary on Zephaniah; Latin of Migne, Patrologia Latina 25 (the 1865 printing), columns 1337-1388, with a new English translation, for Common Weal Press, `../commentaries/zephaniah/source/zephaniah.tei.xml` (sha256 `719e02fd7472002f…`)
- source: Commentary on Haggai; Latin of Migne, Patrologia Latina 25 (the 1865 printing), columns 1387-1416, with a new English translation, for Common Weal Press, `../commentaries/haggai/source/haggai.tei.xml` (sha256 `e66618c3e9738733…`)
- source: Commentary on Zechariah; Latin of Migne, Patrologia Latina 25 (the 1865 printing), columns 1415-1542, with a new English translation, for Common Weal Press, `../commentaries/zechariah/source/zechariah.tei.xml` (sha256 `f338a21a4a04a56a…`)
- source: Commentary on Malachi; Latin of Migne, Patrologia Latina 25 (the 1865 printing), columns 1541-1578, with a new English translation, for Common Weal Press, `../commentaries/malachi/source/malachi.tei.xml` (sha256 `b6c638015f6e9680…`)
- files: `commentary-on-the-minor-prophets-v1-vol-1.pdf`, `commentary-on-the-minor-prophets-v1-vol-2.pdf`, `commentary-on-the-minor-prophets-v1-cover-vol-1-front.png`, `commentary-on-the-minor-prophets-v1-cover-vol-1.pdf`, `commentary-on-the-minor-prophets-v1-cover-vol-2-front.png`, `commentary-on-the-minor-prophets-v1-cover-vol-2.pdf`, `commentary-on-the-minor-prophets-v1-cover-vol-1-back.webp`, `commentary-on-the-minor-prophets-v1-cover-vol-1-spine.webp`, `commentary-on-the-minor-prophets-v1-cover-vol-1-front.webp`, `commentary-on-the-minor-prophets-v1-cover-vol-2-back.webp`, `commentary-on-the-minor-prophets-v1-cover-vol-2-spine.webp`, `commentary-on-the-minor-prophets-v1-cover-vol-2-front.webp`

## Grace Abounding to the Chief of Sinners

Bunyan's Grace Abounding to the Chief of Sinners in the words and italics of the sixth edition (1688), the last printed in his lifetime, newly transcribed from the page images, in modern spelling, with the passages that edition cut kept from the first (1666).

- folder: `books/john-bunyan/grace-abounding`
- version v3.1: tag `john-bunyan/grace-abounding/v3.1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 3 of this paperback
- a point version: an improved ebook after Lulu revision 3; the print PDFs are that revision's (v3, built from its tag)
- sign-off note: Print: the same as v3, page for page (Lulu revision 3).
- source: Our transcription (CC0) of Grace Abounding, the sixth edition (London: Nath. Ponder, 1688): Kraken OCR of the British Library copy (EEBO microfilm, archive.org) corrected by six witnesses and the page images, the words the film lost in the gutter supplied from the 1692 copy, the 1666 first edition or the RTS text: source/transcription-report.md <https://archive.org/details/bim_early-english-books-1641-1700_grace-abounding-to-the-c_bunyan-john_1688>, `source/grace-abounding-1688.tcp.xml` (sha256 `e0d3b26abe8f9df5…`)
- source: EEBO-TCP A30143: Grace Abounding to the Chief of Sinners (London, George Larkin, 1666), the first edition, a witness and the text of the passages 1688 cut: source/witness-report.md <https://github.com/textcreationpartnership/A30143>, `source/A30143.witness.xml` (sha256 `6d927ab6622091da…`)
- witness: CCEL ThML of Grace Abounding (a later printing's text), the previous edition's source, kept as source/grace.ccel.witness.xml: source/witness-report.md <https://www.ccel.org/ccel/b/bunyan/grace.xml>
- witness: Grace Abounding (London, Robert Ponder, 1692), the seventh edition, a photograph of a printed copy (archive.org bunyangraceabounding5ed), read with Kraken: the witness for the words the 1688 film lost in the gutter: source/transcription-report.md <https://archive.org/details/bunyangraceabounding5ed>
- witness: GLM-OCR, Tesseract and archive.org's OCR of the 1688 scan, voters in the transcription (2026-11-01; the GLM and Tesseract texts in source/ocr/): source/transcription-report.md <https://archive.org/details/bim_early-english-books-1641-1700_grace-abounding-to-the-c_bunyan-john_1688>
- witness: The Works of John Bunyan, ed. George Offor (1855), vol. 1, archive.org scan and OCR, the witness for the passages added after 1666 (previous edition): source/proofread-report.md <https://archive.org/details/worksofjohnbunya01buny>
- witness: Grace Abounding, Religious Tract Society edition (1905), 'as nearly as possible' the eighth edition: Project Gutenberg #654, transcribed by David Price; a voter in the transcription: source/transcription-report.md <https://www.gutenberg.org/ebooks/654>
- files: `grace-abounding-v3-cover-front.png`, `grace-abounding-v3.1.epub`, `grace-abounding-v3.pdf`, `grace-abounding-v3-cover.pdf`, `grace-abounding-v3.1-reader.html`, `grace-abounding-v3.1-compare.html`, `grace-abounding-v3-cover-back.webp`, `grace-abounding-v3-cover-spine.webp`, `grace-abounding-v3-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 44,253 printed words; 88.5% as printed
- changed in form only (spelling, case, punctuation): 3,659 words (8.3%)
- grammar modernized (hath -> has, thou -> you): 20 words (0.0%)
- changed in wording (emendations): 1,413 words (3.2%); 307 words added, 439 removed
- gaps in the transcription: none

## Grace Abounding to the Chief of Sinners (Modern English)

Bunyan's Grace Abounding to the Chief of Sinners in the words and italics of the sixth edition (1688), the last printed in his lifetime, newly transcribed from the page images, in modern spelling, with the passages that edition cut kept from the first (1666).

- folder: `books/john-bunyan/grace-abounding`
- version v2: tag `john-bunyan/grace-abounding/modern/v2`, signed off 2026-11-22 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 2 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v3
- sign-off note: Based on: the Classic v3 (john-bunyan/grace-abounding/v3).
- files: `grace-abounding-v2-modern.pdf`, `grace-abounding-v2-cover-modern.pdf`, `grace-abounding-v2-cover-modern-front.png`, `grace-abounding-v2-modern.epub`, `grace-abounding-v2-modern-reader.html`, `grace-abounding-v2-cover-modern-back.webp`, `grace-abounding-v2-cover-modern-spine.webp`, `grace-abounding-v2-cover-modern-front.webp`

## The Pilgrim's Progress

Bunyan's Pilgrim's Progress, both parts, as CCEL gives it (Logos's text of the 1853 Auburn edition), with CCEL's slips and lost words corrected against the first edition of Part I (1678) and a 1732 printing of Part II.

- folder: `books/john-bunyan/the-pilgrims-progress`
- version v17: tag `john-bunyan/the-pilgrims-progress/v17`, signed off 2026-11-27 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 17 of this paperback
- source: CCEL ThML: John Bunyan, The Pilgrim's Progress, Parts I and II (Logos's text of the 1853 Auburn edition) <https://www.ccel.org/ccel/b/bunyan/pilgrim.xml>, `source/pilgrim.thml.xml` (sha256 `1ebdfd4db68990f3…`)
- source: EEBO-TCP A30170: The Pilgrim's Progress (London, Nath. Ponder, 1678), the first edition of Part I, a witness: source/witness-report.md <https://github.com/textcreationpartnership/A30170>, `source/A30170.witness.xml` (sha256 `14c3c96cab3e5a57…`)
- witness: The Pilgrim's Progress, Part II (London, 1732), archive.org scan, checked for Part II: source/proofread-report.md <https://archive.org/details/bim_eighteenth-century_the-pilgrims-progress-_bunyan-john_1732>
- witness: biblebb.com's Pilgrim's Progress Part 2, a modern copy, compared only
- files: `the-pilgrims-progress-v17.pdf`, `the-pilgrims-progress-v17-cover.pdf`, `the-pilgrims-progress-v17-cover-front.png`, `the-pilgrims-progress-v17.epub`, `the-pilgrims-progress-v17-reader.html`, `the-pilgrims-progress-v17-compare.html`, `the-pilgrims-progress-v17-cover-back.webp`, `the-pilgrims-progress-v17-cover-spine.webp`, `the-pilgrims-progress-v17-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 110,974 printed words; 99.8% as printed
- changed in form only (spelling, case, punctuation): 158 words (0.1%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 72 words (0.1%); 22 words added, 18 removed
- gaps in the transcription: none

## The Pilgrim's Progress (Modern English)

Bunyan's Pilgrim's Progress, both parts, as CCEL gives it (Logos's text of the 1853 Auburn edition), with CCEL's slips and lost words corrected against the first edition of Part I (1678) and a 1732 printing of Part II.

- folder: `books/john-bunyan/the-pilgrims-progress`
- version v1: tag `john-bunyan/the-pilgrims-progress/modern/v1`, signed off 2026-11-22 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v16
- sign-off note: Based on: the Classic v16 (john-bunyan/the-pilgrims-progress/v16).
- files: `the-pilgrims-progress-v1-modern.pdf`, `the-pilgrims-progress-v1-cover-modern.pdf`, `the-pilgrims-progress-v1-cover-modern-front.png`, `the-pilgrims-progress-v1-modern.epub`, `the-pilgrims-progress-v1-modern-reader.html`, `the-pilgrims-progress-v1-cover-modern-back.webp`, `the-pilgrims-progress-v1-cover-modern-spine.webp`, `the-pilgrims-progress-v1-cover-modern-front.webp`

## The Resurrection of the Dead and Eternal Judgment

Bunyan's The Resurrection of the Dead, and Eternal Judgment in the words and italics of the first edition (1665), the only one printed in his lifetime: the EEBO-TCP transcription checked against the page images, its slips and gaps read from the page, in modern spelling.

- folder: `books/john-bunyan/the-resurrection-of-the-dead`
- version v2: tag `john-bunyan/the-resurrection-of-the-dead/v2`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 2 of this paperback
- source: EEBO-TCP A30200: The Resurrection of the Dead, and Eternall Judgement (London: Francis Smith, [1665]; Wing B5581), the first edition, keyed from the British Library copy (EEBO image set 102285): source/SOURCES.md <https://github.com/textcreationpartnership/A30200>, `source/A30200.tcp.xml` (sha256 `d1ccc8339760d53e…`)
- source: Our corrections to the transcription (CC0): 42 places where the TCP differs from the 1665 page, each read on the page image of the same British Library copy, with its evidence <https://archive.org/details/bim_early-english-books-1641-1700_the-resurrection-of-the-_bunyan-john_1665>, `source/A30200.supplied.xml` (sha256 `9693dfd1e869982b…`)
- witness: The 1665 first edition, EEBO microfilm of the British Library copy (archive.org, 199 page images), read with Kraken and Tesseract for the light pass; every gap and unread mark filled from it: source/SOURCES.md <https://archive.org/details/bim_early-english-books-1641-1700_the-resurrection-of-the-_bunyan-john_1665>
- witness: The Greatness of the Soul, Sighs from Hell, and The Resurrection of the Dead (Philadelphia: American Baptist Publication Society, [1850]), a modernized reprint, archive.org OCR; places to look only <https://archive.org/details/greatnessofsouls00buny>
- witness: The Works of John Bunyan, ed. George Offor (Glasgow: Blackie, 1853-55), vol. 2, archive.org OCR; places to look only <https://archive.org/details/worksofjohnbunya02buny>
- witness: Monergism's ebook of The Resurrection of the Dead (an Offor-type modernized text), read through the Wayback Machine, 2026-12-01; places to look only <https://www.monergism.com/thethreshold/sdg/bunyan/>
- files: `the-resurrection-of-the-dead-v2-cover-front.png`, `the-resurrection-of-the-dead-v2-cover.pdf`, `the-resurrection-of-the-dead-v2.epub`, `the-resurrection-of-the-dead-v2.pdf`, `the-resurrection-of-the-dead-v2-reader.html`, `the-resurrection-of-the-dead-v2-compare.html`, `the-resurrection-of-the-dead-v2-cover-back.webp`, `the-resurrection-of-the-dead-v2-cover-spine.webp`, `the-resurrection-of-the-dead-v2-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 46,025 printed words; 89.0% as printed
- changed in form only (spelling, case, punctuation): 4,810 words (10.5%)
- grammar modernized (hath -> has, thou -> you): 3 words (0.0%)
- changed in wording (emendations): 267 words (0.6%); 50 words added, 121 removed
- gaps in the transcription: 113, 113 restored, 0 left open

## The Resurrection of the Dead and Eternal Judgment (Modern English)

Bunyan's The Resurrection of the Dead, and Eternal Judgment in the words and italics of the first edition (1665), the only one printed in his lifetime: the EEBO-TCP transcription checked against the page images, its slips and gaps read from the page, in modern spelling.

- folder: `books/john-bunyan/the-resurrection-of-the-dead`
- version v1: tag `john-bunyan/the-resurrection-of-the-dead/modern/v1`, signed off 2026-12-05 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1.1
- sign-off note: Based on: the Classic v1.1 (john-bunyan/the-resurrection-of-the-dead/v1.1).
- files: `the-resurrection-of-the-dead-v1-modern.pdf`, `the-resurrection-of-the-dead-v1-cover-modern.pdf`, `the-resurrection-of-the-dead-v1-cover-modern-front.png`, `the-resurrection-of-the-dead-v1-modern.epub`, `the-resurrection-of-the-dead-v1-modern-reader.html`, `the-resurrection-of-the-dead-v1-cover-modern-back.webp`, `the-resurrection-of-the-dead-v1-cover-modern-spine.webp`, `the-resurrection-of-the-dead-v1-cover-modern-front.webp`

## Questions about the Nature and Perpetuity of the Seventh-Day Sabbath

Bunyan's Questions about the Nature and Perpetuity of the Seventh-Day Sabbath in the words and italics of the 1685 printing, the only one in his lifetime: the EEBO-TCP transcription checked against the page images, its slips and gaps read from the page, in modern spelling.

- folder: `books/john-bunyan/the-seventh-day-sabbath`
- version v1: tag `john-bunyan/the-seventh-day-sabbath/v1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of this paperback
- source: EEBO-TCP A30197: Questions about the Nature and Perpetuity of the Seventh-day-Sabbath (London: for Nath. Ponder, 1685; Wing B5587), keyed from the British Library copy (EEBO image set 48479): source/SOURCES.md <https://github.com/textcreationpartnership/A30197>, `source/A30197.tcp.xml` (sha256 `515d095ac942d238…`)
- source: Our corrections to the transcription (CC0): 23 places where the TCP differs from the 1685 page, each read on the page image of the same British Library copy, with its evidence <https://archive.org/details/bim_early-english-books-1641-1700_questions-about-the-natu_bunyan-john_1685>, `source/A30197.supplied.xml` (sha256 `e49ad706b5e193be…`)
- witness: The 1685 printing, EEBO microfilm of the British Library copy (archive.org, 157 page images), read with Kraken and Tesseract and collated with the TCP; every gap filled and every candidate read from it: source/SOURCES.md <https://archive.org/details/bim_early-english-books-1641-1700_questions-about-the-natu_bunyan-john_1685>
- witness: The Works of John Bunyan, ed. George Offor (Glasgow: Blackie, 1853-55), vol. 2, archive.org scan and Project Gutenberg's transcription (#6047); for words lost in the film's gutter and to check misprints and references <https://archive.org/details/worksofjohnbunya02buny>
- files: `the-seventh-day-sabbath-v1-cover-front.png`, `the-seventh-day-sabbath-v1-cover.pdf`, `the-seventh-day-sabbath-v1.epub`, `the-seventh-day-sabbath-v1.pdf`, `the-seventh-day-sabbath-v1-reader.html`, `the-seventh-day-sabbath-v1-compare.html`, `the-seventh-day-sabbath-v1-cover-back.webp`, `the-seventh-day-sabbath-v1-cover-spine.webp`, `the-seventh-day-sabbath-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 24,312 printed words; 90.4% as printed
- changed in form only (spelling, case, punctuation): 2,245 words (9.2%)
- grammar modernized (hath -> has, thou -> you): 1 words (0.0%)
- changed in wording (emendations): 90 words (0.4%); 37 words added, 42 removed
- gaps in the transcription: 20, 20 restored, 0 left open

## Questions about the Nature and Perpetuity of the Seventh-Day Sabbath (Modern English)

Bunyan's Questions about the Nature and Perpetuity of the Seventh-Day Sabbath in the words and italics of the 1685 printing, the only one in his lifetime: the EEBO-TCP transcription checked against the page images, its slips and gaps read from the page, in modern spelling.

- folder: `books/john-bunyan/the-seventh-day-sabbath`
- version v1: tag `john-bunyan/the-seventh-day-sabbath/modern/v1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (john-bunyan/the-seventh-day-sabbath/v1).
- files: `the-seventh-day-sabbath-v1-cover-modern-front.png`, `the-seventh-day-sabbath-v1-cover-modern.pdf`, `the-seventh-day-sabbath-v1-modern.epub`, `the-seventh-day-sabbath-v1-modern.pdf`, `the-seventh-day-sabbath-v1-modern-reader.html`, `the-seventh-day-sabbath-v1-cover-modern-back.webp`, `the-seventh-day-sabbath-v1-cover-modern-spine.webp`, `the-seventh-day-sabbath-v1-cover-modern-front.webp`

## Institutes of the Christian Religion

Calvin's Institutes of the Christian Religion in Henry Beveridge's translation (Calvin Translation Society, Edinburgh, 1845), in six volumes: the CCEL text checked word for word against the 1845 printing and restored to it where CCEL departs.

- folder: `books/john-calvin/institutes-of-the-christian-religion`
- version v2: tag `john-calvin/institutes-of-the-christian-religion/v2`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 2 of this paperback
- source: CCEL ThML: John Calvin, Institutes of the Christian Religion, trans. Henry Beveridge (Edinburgh: Calvin Translation Society, 1845): the text <https://www.ccel.org/ccel/c/calvin/institutes.xml>, `source/institutes.thml.xml` (sha256 `d7995178c1fe1723…`)
- witness: The 1845 printing, vol. 1 (archive.org scan, University of Toronto copy), read with Kraken and Tesseract and collated with the CCEL text: every difference checked on the page image <https://archive.org/details/instituteschrist01calvuoft>
- witness: The 1845 printing, vol. 2 (archive.org scan, University of Toronto copy), collated as vol. 1 <https://archive.org/details/institutesofreli02calvuoft>
- witness: The 1845 printing, vol. 3 (archive.org scan, University of Toronto copy), collated as vol. 1 <https://archive.org/details/institutesofthec03calvuoft>
- files: `institutes-of-the-christian-religion-v2-cover-vol-1-front.png`, `institutes-of-the-christian-religion-v2-cover-vol-1.pdf`, `institutes-of-the-christian-religion-v2-cover-vol-2-front.png`, `institutes-of-the-christian-religion-v2-cover-vol-2.pdf`, `institutes-of-the-christian-religion-v2-cover-vol-3-front.png`, `institutes-of-the-christian-religion-v2-cover-vol-3.pdf`, `institutes-of-the-christian-religion-v2-cover-vol-4-front.png`, `institutes-of-the-christian-religion-v2-cover-vol-4.pdf`, `institutes-of-the-christian-religion-v2-cover-vol-5-front.png`, `institutes-of-the-christian-religion-v2-cover-vol-5.pdf`, `institutes-of-the-christian-religion-v2-cover-vol-6-front.png`, `institutes-of-the-christian-religion-v2-cover-vol-6.pdf`, `institutes-of-the-christian-religion-v2-institutes-vol-1.epub`, `institutes-of-the-christian-religion-v2-institutes-vol-1.pdf`, `institutes-of-the-christian-religion-v2-institutes-vol-2.epub`, `institutes-of-the-christian-religion-v2-institutes-vol-2.pdf`, `institutes-of-the-christian-religion-v2-institutes-vol-3.epub`, `institutes-of-the-christian-religion-v2-institutes-vol-3.pdf`, `institutes-of-the-christian-religion-v2-institutes-vol-4.epub`, `institutes-of-the-christian-religion-v2-institutes-vol-4.pdf`, `institutes-of-the-christian-religion-v2-institutes-vol-5.epub`, `institutes-of-the-christian-religion-v2-institutes-vol-5.pdf`, `institutes-of-the-christian-religion-v2-institutes-vol-6.epub`, `institutes-of-the-christian-religion-v2-institutes-vol-6.pdf`, `institutes-of-the-christian-religion-v2-institutes-vol-1-reader.html`, `institutes-of-the-christian-religion-v2-institutes-vol-1-compare.html`, `institutes-of-the-christian-religion-v2-institutes-vol-1-parallel.html`, `institutes-of-the-christian-religion-v2-institutes-vol-2-reader.html`, `institutes-of-the-christian-religion-v2-institutes-vol-2-compare.html`, `institutes-of-the-christian-religion-v2-institutes-vol-2-parallel.html`, `institutes-of-the-christian-religion-v2-institutes-vol-3-reader.html`, `institutes-of-the-christian-religion-v2-institutes-vol-3-compare.html`, `institutes-of-the-christian-religion-v2-institutes-vol-3-parallel.html`, `institutes-of-the-christian-religion-v2-institutes-vol-4-reader.html`, `institutes-of-the-christian-religion-v2-institutes-vol-4-compare.html`, `institutes-of-the-christian-religion-v2-institutes-vol-4-parallel.html`, `institutes-of-the-christian-religion-v2-institutes-vol-5-reader.html`, `institutes-of-the-christian-religion-v2-institutes-vol-5-compare.html`, `institutes-of-the-christian-religion-v2-institutes-vol-5-parallel.html`, `institutes-of-the-christian-religion-v2-institutes-vol-6-reader.html`, `institutes-of-the-christian-religion-v2-institutes-vol-6-compare.html`, `institutes-of-the-christian-religion-v2-institutes-vol-6-parallel.html`, `institutes-of-the-christian-religion-v2-cover-vol-1-back.webp`, `institutes-of-the-christian-religion-v2-cover-vol-1-spine.webp`, `institutes-of-the-christian-religion-v2-cover-vol-1-front.webp`, `institutes-of-the-christian-religion-v2-cover-vol-2-back.webp`, `institutes-of-the-christian-religion-v2-cover-vol-2-spine.webp`, `institutes-of-the-christian-religion-v2-cover-vol-2-front.webp`, `institutes-of-the-christian-religion-v2-cover-vol-3-back.webp`, `institutes-of-the-christian-religion-v2-cover-vol-3-spine.webp`, `institutes-of-the-christian-religion-v2-cover-vol-3-front.webp`, `institutes-of-the-christian-religion-v2-cover-vol-4-back.webp`, `institutes-of-the-christian-religion-v2-cover-vol-4-spine.webp`, `institutes-of-the-christian-religion-v2-cover-vol-4-front.webp`, `institutes-of-the-christian-religion-v2-cover-vol-5-back.webp`, `institutes-of-the-christian-religion-v2-cover-vol-5-spine.webp`, `institutes-of-the-christian-religion-v2-cover-vol-5-front.webp`, `institutes-of-the-christian-religion-v2-cover-vol-6-back.webp`, `institutes-of-the-christian-religion-v2-cover-vol-6-spine.webp`, `institutes-of-the-christian-religion-v2-cover-vol-6-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 691,660 printed words; 99.4% as printed
- changed in form only (spelling, case, punctuation): 3,548 words (0.5%)
- grammar modernized (hath -> has, thou -> you): 11 words (0.0%)
- changed in wording (emendations): 838 words (0.1%); 158 words added, 191 removed
- gaps in the transcription: none
- notes: 4 added by the editor, 35 printed notes left out

## Institutes of the Christian Religion (Modern English)

Calvin's Institutes of the Christian Religion in Henry Beveridge's translation (Calvin Translation Society, Edinburgh, 1845), in six volumes: the CCEL text checked word for word against the 1845 printing and restored to it where CCEL departs.

- folder: `books/john-calvin/institutes-of-the-christian-religion`
- version v2: tag `john-calvin/institutes-of-the-christian-religion/modern/v2`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 2 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1.2
- sign-off note: Based on: the Classic v1.2 (john-calvin/institutes-of-the-christian-religion/v1.2).
- files: `institutes-of-the-christian-religion-v2-cover-vol-1-modern-front.png`, `institutes-of-the-christian-religion-v2-cover-vol-1-modern.pdf`, `institutes-of-the-christian-religion-v2-cover-vol-2-modern-front.png`, `institutes-of-the-christian-religion-v2-cover-vol-2-modern.pdf`, `institutes-of-the-christian-religion-v2-cover-vol-3-modern-front.png`, `institutes-of-the-christian-religion-v2-cover-vol-3-modern.pdf`, `institutes-of-the-christian-religion-v2-cover-vol-4-modern-front.png`, `institutes-of-the-christian-religion-v2-cover-vol-4-modern.pdf`, `institutes-of-the-christian-religion-v2-cover-vol-5-modern-front.png`, `institutes-of-the-christian-religion-v2-cover-vol-5-modern.pdf`, `institutes-of-the-christian-religion-v2-cover-vol-6-modern-front.png`, `institutes-of-the-christian-religion-v2-cover-vol-6-modern.pdf`, `institutes-of-the-christian-religion-v2-institutes-vol-1-modern.epub`, `institutes-of-the-christian-religion-v2-institutes-vol-1-modern.pdf`, `institutes-of-the-christian-religion-v2-institutes-vol-2-modern.epub`, `institutes-of-the-christian-religion-v2-institutes-vol-2-modern.pdf`, `institutes-of-the-christian-religion-v2-institutes-vol-3-modern.epub`, `institutes-of-the-christian-religion-v2-institutes-vol-3-modern.pdf`, `institutes-of-the-christian-religion-v2-institutes-vol-4-modern.epub`, `institutes-of-the-christian-religion-v2-institutes-vol-4-modern.pdf`, `institutes-of-the-christian-religion-v2-institutes-vol-5-modern.epub`, `institutes-of-the-christian-religion-v2-institutes-vol-5-modern.pdf`, `institutes-of-the-christian-religion-v2-institutes-vol-6-modern.epub`, `institutes-of-the-christian-religion-v2-institutes-vol-6-modern.pdf`, `institutes-of-the-christian-religion-v2-institutes-vol-1-modern-reader.html`, `institutes-of-the-christian-religion-v2-institutes-vol-2-modern-reader.html`, `institutes-of-the-christian-religion-v2-institutes-vol-3-modern-reader.html`, `institutes-of-the-christian-religion-v2-institutes-vol-4-modern-reader.html`, `institutes-of-the-christian-religion-v2-institutes-vol-5-modern-reader.html`, `institutes-of-the-christian-religion-v2-institutes-vol-6-modern-reader.html`, `institutes-of-the-christian-religion-v2-cover-vol-1-modern-back.webp`, `institutes-of-the-christian-religion-v2-cover-vol-1-modern-spine.webp`, `institutes-of-the-christian-religion-v2-cover-vol-1-modern-front.webp`, `institutes-of-the-christian-religion-v2-cover-vol-2-modern-back.webp`, `institutes-of-the-christian-religion-v2-cover-vol-2-modern-spine.webp`, `institutes-of-the-christian-religion-v2-cover-vol-2-modern-front.webp`, `institutes-of-the-christian-religion-v2-cover-vol-3-modern-back.webp`, `institutes-of-the-christian-religion-v2-cover-vol-3-modern-spine.webp`, `institutes-of-the-christian-religion-v2-cover-vol-3-modern-front.webp`, `institutes-of-the-christian-religion-v2-cover-vol-4-modern-back.webp`, `institutes-of-the-christian-religion-v2-cover-vol-4-modern-spine.webp`, `institutes-of-the-christian-religion-v2-cover-vol-4-modern-front.webp`, `institutes-of-the-christian-religion-v2-cover-vol-5-modern-back.webp`, `institutes-of-the-christian-religion-v2-cover-vol-5-modern-spine.webp`, `institutes-of-the-christian-religion-v2-cover-vol-5-modern-front.webp`, `institutes-of-the-christian-religion-v2-cover-vol-6-modern-back.webp`, `institutes-of-the-christian-religion-v2-cover-vol-6-modern-spine.webp`, `institutes-of-the-christian-religion-v2-cover-vol-6-modern-front.webp`

## Exposition of the New Testament

John Gill's Exposition of the New Testament, a comment on every verse, in eight paperback volumes: newly transcribed from the first edition (London, 1746–48), in modern spelling, with his preface and every note.

- folder: `books/john-gill/exposition-of-the-new-testament`
- version v1: tag `john-gill/exposition-of-the-new-testament/v1`, signed off 2026-12-26 by Courtney
- template: -
- print: Lulu revision 1 of this paperback
- changed since this sign-off and not signed off again: this release carries the signed version, built from its tag
- a print set: paperbacks only, no ebook
- source: An Exposition of the Old and New Testaments: the three prefaces; The first editions: New Testament vol. 1 (1746), pp. iii-xviii; Prophets vol. 1 (1757), pp. iii-xiv; Old Testament vol. 1 (1763), pp. iii-viii, transcribed for Freely Given Books, `../exposition/prefaces/source/prefaces.tcp.xml` (sha256 `832a687794e457a9…`)
- source: An Exposition of the New Testament: the Gospel according to St. Matthew; The first edition, 1746-48 (London: Aaron Ward and others), vol. 1, pp. 1-338, transcribed for Freely Given Books, `../exposition/matthew/source/matthew-1746.tcp.xml` (sha256 `758fb205374f4d34…`)
- source: An Exposition of the New Testament: the Gospel according to St. Mark; The first edition, 1746-48 (London: Aaron Ward and others), vol. 1, pp. 339-447, transcribed for Freely Given Books, `../exposition/mark/source/mark-1746.tcp.xml` (sha256 `40ced3e0b50fded9…`)
- source: An Exposition of the New Testament: the Gospel according to St. Luke; The first edition, 1746-48 (London: Aaron Ward and others), vol. 1, pp. 448-666, transcribed for Freely Given Books, `../exposition/luke/source/luke-1746.tcp.xml` (sha256 `b87ec8ec44e363b2…`)
- source: An Exposition of the New Testament: the Gospel according to St. John; The first edition, 1746-48 (London: Aaron Ward and others), vol. 1, pp. 667-776, and vol. 2, pp. 3-126, transcribed for Freely Given Books, `../exposition/john/source/john-1746.tcp.xml` (sha256 `6ee483688b0c3123…`)
- source: An Exposition of the New Testament: the Acts of the Apostles; The first edition, 1746-48 (London: Aaron Ward and others), vol. 2, pp. 127-377, transcribed for Freely Given Books, `../exposition/acts/source/acts-1746.tcp.xml` (sha256 `b53459bf03ce5b6b…`)
- source: An Exposition of the New Testament: the Epistle of Paul the Apostle to the Romans; The first edition, 1746-48 (London: Aaron Ward and others), vol. 2, pp. 378-546, transcribed for Freely Given Books, `../exposition/romans/source/romans-1746.tcp.xml` (sha256 `d0341efc9d1c8dee…`)
- source: An Exposition of the New Testament: the First Epistle of Paul the Apostle to the Corinthians; The first edition, 1746-48 (London: Aaron Ward and others), vol. 2, pp. 547-695, transcribed for Freely Given Books, `../exposition/1corinthians/source/1corinthians-1746.tcp.xml` (sha256 `f591fd86821638fa…`)
- source: An Exposition of the New Testament: the Second Epistle of Paul the Apostle to the Corinthians; The first edition, 1746-48 (London: Aaron Ward and others), vol. 2, pp. 696-785, transcribed for Freely Given Books, `../exposition/2corinthians/source/2corinthians-1746.tcp.xml` (sha256 `ef105d7834790152…`)
- source: An Exposition of the New Testament: the Epistle of Paul the Apostle to the Galatians; The first edition, 1746-48 (London: Aaron Ward and others), vol. 2, pp. 787-799, and vol. 3, pp. 3-56, transcribed for Freely Given Books, `../exposition/galatians/source/galatians-1746.tcp.xml` (sha256 `a023a1ed3a6c568f…`)
- source: An Exposition of the New Testament: the Epistle to the Ephesians; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 57-107, transcribed for Freely Given Books, `../exposition/ephesians/source/ephesians-1746.tcp.xml` (sha256 `beeb408031f003e9…`)
- source: An Exposition of the New Testament: the Epistle of Paul the Apostle to the Philippians; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 108-153, transcribed for Freely Given Books, `../exposition/philippians/source/philippians-1746.tcp.xml` (sha256 `de0c2b712bc6f225…`)
- source: An Exposition of the New Testament: the Epistle of Paul the Apostle to the Colossians; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 154-199, transcribed for Freely Given Books, `../exposition/colossians/source/colossians-1746.tcp.xml` (sha256 `1cc679ec0dbe4c88…`)
- source: An Exposition of the New Testament: the First Epistle of Paul the Apostle to the Thessalonians; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 200-233, transcribed for Freely Given Books, `../exposition/1thessalonians/source/1thessalonians-1746.tcp.xml` (sha256 `5bf3a24586d51e05…`)
- source: An Exposition of the New Testament: the Second Epistle of Paul the Apostle to the Thessalonians; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 234-254, transcribed for Freely Given Books, `../exposition/2thessalonians/source/2thessalonians-1746.tcp.xml` (sha256 `5cb3d5ae02e105aa…`)
- source: An Exposition of the New Testament: the First Epistle to Timothy; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 255-297, transcribed for Freely Given Books, `../exposition/1timothy/source/1timothy-1746.tcp.xml` (sha256 `2176e7b404496b22…`)
- source: An Exposition of the New Testament: the Second Epistle to Timothy; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 298-325, transcribed for Freely Given Books, `../exposition/2timothy/source/2timothy-1746.tcp.xml` (sha256 `c828550f4c35e8db…`)
- source: An Exposition of the New Testament: the Epistle to Titus; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 326-343, transcribed for Freely Given Books, `../exposition/titus/source/titus-1746.tcp.xml` (sha256 `927df2df84abb3ac…`)
- source: An Exposition of the New Testament: the Epistle of Paul the Apostle to Philemon; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 344-350, transcribed for Freely Given Books, `../exposition/philemon/source/philemon-1746.tcp.xml` (sha256 `0c4ecc9cc8abf0a5…`)
- source: An Exposition of the New Testament: the Epistle of Paul the Apostle to the Hebrews; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 351-462, transcribed for Freely Given Books, `../exposition/hebrews/source/hebrews-1746.tcp.xml` (sha256 `15a2eecb5a0d91d8…`)
- source: An Exposition of the New Testament: the General Epistle of James; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 463-493, transcribed for Freely Given Books, `../exposition/james/source/james-1746.tcp.xml` (sha256 `3057ed60cb6bbd49…`)
- source: An Exposition of the New Testament: the First Epistle General of Peter; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 494-547, transcribed for Freely Given Books, `../exposition/1peter/source/1peter-1746.tcp.xml` (sha256 `d536c504da5fe892…`)
- source: An Exposition of the New Testament: the Second Epistle General of Peter; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 548-577, transcribed for Freely Given Books, `../exposition/2peter/source/2peter-1746.tcp.xml` (sha256 `3843b4dcdd5a3983…`)
- source: An Exposition of the New Testament: the First Epistle General of John; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 578-618, transcribed for Freely Given Books, `../exposition/1john/source/1john-1746.tcp.xml` (sha256 `37efe5acfd1bb698…`)
- source: An Exposition of the New Testament: the Second Epistle of John; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 619-622, transcribed for Freely Given Books, `../exposition/2john/source/2john-1746.tcp.xml` (sha256 `43c5f0e21d86d17b…`)
- source: An Exposition of the New Testament: the Third Epistle of John; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 622-626, transcribed for Freely Given Books, `../exposition/3john/source/3john-1746.tcp.xml` (sha256 `4e7aba73f9922e26…`)
- source: An Exposition of the New Testament: the General Epistle of Jude; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 626-638, transcribed for Freely Given Books, `../exposition/jude/source/jude-1748.tcp.xml` (sha256 `9924674c30793328…`)
- source: An Exposition of the New Testament: the Revelation of St. John the Divine; The first edition, 1746-48 (London: Aaron Ward and others), vol. 3, pp. 639-813, transcribed for Freely Given Books, `../exposition/revelation/source/revelation-1746.tcp.xml` (sha256 `dc9385dbfb24262d…`)
- files: `exposition-of-the-new-testament-v1-cover-vol-1-front.png`, `exposition-of-the-new-testament-v1-cover-vol-1.pdf`, `exposition-of-the-new-testament-v1-cover-vol-2-front.png`, `exposition-of-the-new-testament-v1-cover-vol-2.pdf`, `exposition-of-the-new-testament-v1-cover-vol-3-front.png`, `exposition-of-the-new-testament-v1-cover-vol-3.pdf`, `exposition-of-the-new-testament-v1-cover-vol-4-front.png`, `exposition-of-the-new-testament-v1-cover-vol-4.pdf`, `exposition-of-the-new-testament-v1-cover-vol-5-front.png`, `exposition-of-the-new-testament-v1-cover-vol-5.pdf`, `exposition-of-the-new-testament-v1-cover-vol-6-front.png`, `exposition-of-the-new-testament-v1-cover-vol-6.pdf`, `exposition-of-the-new-testament-v1-cover-vol-7-front.png`, `exposition-of-the-new-testament-v1-cover-vol-7.pdf`, `exposition-of-the-new-testament-v1-cover-vol-8-front.png`, `exposition-of-the-new-testament-v1-cover-vol-8.pdf`, `exposition-of-the-new-testament-v1-vol-1.pdf`, `exposition-of-the-new-testament-v1-vol-2.pdf`, `exposition-of-the-new-testament-v1-vol-3.pdf`, `exposition-of-the-new-testament-v1-vol-4.pdf`, `exposition-of-the-new-testament-v1-vol-5.pdf`, `exposition-of-the-new-testament-v1-vol-6.pdf`, `exposition-of-the-new-testament-v1-vol-7.pdf`, `exposition-of-the-new-testament-v1-vol-8.pdf`, `exposition-of-the-new-testament-v1-cover-vol-1-back.webp`, `exposition-of-the-new-testament-v1-cover-vol-1-spine.webp`, `exposition-of-the-new-testament-v1-cover-vol-1-front.webp`, `exposition-of-the-new-testament-v1-cover-vol-2-back.webp`, `exposition-of-the-new-testament-v1-cover-vol-2-spine.webp`, `exposition-of-the-new-testament-v1-cover-vol-2-front.webp`, `exposition-of-the-new-testament-v1-cover-vol-3-back.webp`, `exposition-of-the-new-testament-v1-cover-vol-3-spine.webp`, `exposition-of-the-new-testament-v1-cover-vol-3-front.webp`, `exposition-of-the-new-testament-v1-cover-vol-4-back.webp`, `exposition-of-the-new-testament-v1-cover-vol-4-spine.webp`, `exposition-of-the-new-testament-v1-cover-vol-4-front.webp`, `exposition-of-the-new-testament-v1-cover-vol-5-back.webp`, `exposition-of-the-new-testament-v1-cover-vol-5-spine.webp`, `exposition-of-the-new-testament-v1-cover-vol-5-front.webp`, `exposition-of-the-new-testament-v1-cover-vol-6-back.webp`, `exposition-of-the-new-testament-v1-cover-vol-6-spine.webp`, `exposition-of-the-new-testament-v1-cover-vol-6-front.webp`, `exposition-of-the-new-testament-v1-cover-vol-7-back.webp`, `exposition-of-the-new-testament-v1-cover-vol-7-spine.webp`, `exposition-of-the-new-testament-v1-cover-vol-7-front.webp`, `exposition-of-the-new-testament-v1-cover-vol-8-back.webp`, `exposition-of-the-new-testament-v1-cover-vol-8-spine.webp`, `exposition-of-the-new-testament-v1-cover-vol-8-front.webp`

## Exposition of the Old Testament

John Gill's Exposition of the Old Testament, a comment on every verse, in fourteen paperback volumes: newly transcribed from the first edition (London, the Prophets 1757–58, the rest 1763–66), in modern spelling, with his two prefaces and every note.

- folder: `books/john-gill/exposition-of-the-old-testament`
- version v1: tag `john-gill/exposition-of-the-old-testament/v1`, signed off 2026-12-26 by Courtney
- template: -
- print: Lulu revision 1 of this paperback
- changed since this sign-off and not signed off again: this release carries the signed version, built from its tag
- a print set: paperbacks only, no ebook
- source: An Exposition of the Old and New Testaments: the three prefaces; The first editions: New Testament vol. 1 (1746), pp. iii-xviii; Prophets vol. 1 (1757), pp. iii-xiv; Old Testament vol. 1 (1763), pp. iii-viii, transcribed for Freely Given Books, `../exposition/prefaces/source/prefaces.tcp.xml` (sha256 `832a687794e457a9…`)
- source: An Exposition of the Old Testament: Genesis; The first edition, 1763-66, vol. 1 (the 1763 volume), pp. 1-290, transcribed for Freely Given Books, `../exposition/genesis/source/genesis-1763.tcp.xml` (sha256 `570a734f45bf080b…`)
- source: An Exposition of the Old Testament: Exodus; The first edition, 1763-66, vol. 1 (the 1763 volume), pp. 291-500, transcribed for Freely Given Books, `../exposition/exodus/source/exodus-1763.tcp.xml` (sha256 `3ae9a86e1cd11684…`)
- source: An Exposition of the Old Testament: Leviticus; The first edition, 1763-66, vol. 1 (the 1763 volume), pp. 501-654, transcribed for Freely Given Books, `../exposition/leviticus/source/leviticus-1763.tcp.xml` (sha256 `8037d8329f4138f9…`)
- source: An Exposition of the Old Testament: Numbers; The first edition, 1763-66, vol. 1 (the 1763 volume), pp. 655-809, transcribed for Freely Given Books, `../exposition/numbers/source/numbers-1763.tcp.xml` (sha256 `470abfd3e72c0118…`)
- source: An Exposition of the Old Testament: Deuteronomy; The first edition, 1763-66, vol. 2 (the 1764 volume), pp. 1-163, transcribed for Freely Given Books, `../exposition/deuteronomy/source/deuteronomy-1764.tcp.xml` (sha256 `acbd632b28525596…`)
- source: An Exposition of the Old Testament: Joshua; The first edition, 1763-66, vol. 2 (the 1764 volume), pp. 164-257, transcribed for Freely Given Books, `../exposition/joshua/source/joshua-1764.tcp.xml` (sha256 `427836790663271d…`)
- source: An Exposition of the Old Testament: Judges; The first edition, 1763-66, vol. 2 (the 1764 volume), pp. 258-364, transcribed for Freely Given Books, `../exposition/judges/source/judges-1764.tcp.xml` (sha256 `d6ebf6772f54df27…`)
- source: An Exposition of the Old Testament: the Book of Ruth; The first edition, 1763-66, vol. 2 (the 1765 volume), pp. 365-382, transcribed for Freely Given Books, `../exposition/ruth/source/ruth-1765.tcp.xml` (sha256 `2266aa5dafec70bc…`)
- source: An Exposition of the Old Testament: 1 Samuel; The first edition, 1763-66, vol. 2 (the 1764 volume), pp. 383-527, transcribed for Freely Given Books, `../exposition/1samuel/source/1samuel-1764.tcp.xml` (sha256 `ec377f842c0be38b…`)
- source: An Exposition of the Old Testament: 2 Samuel; The first edition, 1763-66, vol. 2 (the 1764 volume), pp. 528-625, transcribed for Freely Given Books, `../exposition/2samuel/source/2samuel-1764.tcp.xml` (sha256 `ac5adfe0dd5da60e…`)
- source: An Exposition of the Old Testament: 1 Kings; The first edition, 1763-66, vol. 2 (the 1764 volume), pp. 626-720, transcribed for Freely Given Books, `../exposition/1kings/source/1kings-1764.tcp.xml` (sha256 `f04250be24f74eb8…`)
- source: An Exposition of the Old Testament: 2 Kings; The first edition, 1763-66, vol. 2 (the 1764 volume), pp. 721-790, transcribed for Freely Given Books, `../exposition/2kings/source/2kings-1764.tcp.xml` (sha256 `e22b99c47113edef…`)
- source: An Exposition of the Old Testament: 1 Chronicles; The first edition, 1763-66, vol. 3 (the 1765 volume), pp. 1-45, transcribed for Freely Given Books, `../exposition/1chronicles/source/1chronicles-1765.tcp.xml` (sha256 `2798fb560f15682d…`)
- source: An Exposition of the Old Testament: 2 Chronicles; The first edition, 1763-66, vol. 3 (the 1765 volume), pp. 46-96, transcribed for Freely Given Books, `../exposition/2chronicles/source/2chronicles-1765.tcp.xml` (sha256 `1d0480db03cd070e…`)
- source: An Exposition of the Old Testament: Ezra; The first edition, 1763-66, vol. 3 (the 1765 volume), pp. 97-120, transcribed for Freely Given Books, `../exposition/ezra/source/ezra-1765.tcp.xml` (sha256 `453be2d5a79e96f7…`)
- source: An Exposition of the Old Testament: Nehemiah; The first edition, 1763-66, vol. 3 (the 1765 volume), pp. 121-152, transcribed for Freely Given Books, `../exposition/nehemiah/source/nehemiah-1765.tcp.xml` (sha256 `8d76a4e3255ef14f…`)
- source: An Exposition of the Old Testament: Esther; The first edition, 1763-66, vol. 3 (the 1765 volume), pp. 153-177, transcribed for Freely Given Books, `../exposition/esther/source/esther-1765.tcp.xml` (sha256 `20a604afe464a760…`)
- source: An Exposition of the Old Testament: Job; The first edition, 1763-66, vol. 3 (the 1765 volume), pp. 178-490, transcribed for Freely Given Books, `../exposition/job/source/job-1765.tcp.xml` (sha256 `e1497cc6710a1c68…`)
- source: An Exposition of the Old Testament: Psalms; The first edition, 1763-66, vol. 3 (the 1765 volume), pp. 491-773, and vol. 4 (also dated 1765), pp. 3-305, transcribed for Freely Given Books, `../exposition/psalms/source/psalms-1765.tcp.xml` (sha256 `beb76719a492071f…`)
- source: An Exposition of the Old Testament: Proverbs; The first edition, 1763-66, vol. 4 (the 1765 volume), pp. 306-511, transcribed for Freely Given Books, `../exposition/proverbs/source/proverbs-1765.tcp.xml` (sha256 `0dd936c5e093ba37…`)
- source: An Exposition of the Old Testament: Ecclesiastes; The first edition, 1763-66, vol. 4 (the 1765 volume), pp. 512-587, transcribed for Freely Given Books, `../exposition/ecclesiastes/source/ecclesiastes-1765.tcp.xml` (sha256 `ce2614914fb0f034…`)
- source: An Exposition of the Old Testament: The Song of Solomon; The first edition, 1763-66, vol. 4 (the 1765 volume), pp. 588-645, transcribed for Freely Given Books, `../exposition/song-of-solomon/source/song-of-solomon-1765.tcp.xml` (sha256 `ed6e275feeeb1c7a…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Isaiah; The first edition, 1757-58, vol. 1 (the 1757 volume), pp. 1-374, transcribed for Freely Given Books, `../exposition/isaiah/source/isaiah-1757.tcp.xml` (sha256 `96e932f3341c8ef7…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Jeremiah; The first edition, 1757-58, vol. 1 (the 1757 volume), pp. 375-657, transcribed for Freely Given Books, `../exposition/jeremiah/source/jeremiah-1757.tcp.xml` (sha256 `d46a6dac047ba5f6…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Lamentations; The first edition, 1757-58, vol. 1 (the 1757 volume), pp. 658-690, transcribed for Freely Given Books, `../exposition/lamentations/source/lamentations-1757.tcp.xml` (sha256 `cb6418a07709c8e1…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Ezekiel; The first edition, 1757-58, vol. 2 (the 1758 volume), pp. 3-256, transcribed for Freely Given Books, `../exposition/ezekiel/source/ezekiel-1758.tcp.xml` (sha256 `ebad9a67b556ca4c…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Daniel; The first edition, 1757-58, vol. 2 (the 1758 volume), pp. 257-357, transcribed for Freely Given Books, `../exposition/daniel/source/daniel-1758.tcp.xml` (sha256 `76d89e8d76344af0…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Hosea; The first edition, 1757-58, vol. 2 (the 1758 volume), pp. 358-435, transcribed for Freely Given Books, `../exposition/hosea/source/hosea-1758.tcp.xml` (sha256 `f9588972d4ad7122…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Joel; The first edition, 1757-58, vol. 2 (the 1758 volume), pp. 436-455, transcribed for Freely Given Books, `../exposition/joel/source/joel-1758.tcp.xml` (sha256 `0a0d86e1b983074e…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Amos; The first edition, 1757-58, vol. 2 (the 1758 volume), pp. 456-499, transcribed for Freely Given Books, `../exposition/amos/source/amos-1758.tcp.xml` (sha256 `bcc5b5d986d6a6d6…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Obadiah; The first edition, 1757-58, vol. 2 (the 1758 volume), pp. 500-507, transcribed for Freely Given Books, `../exposition/obadiah/source/obadiah-1758.tcp.xml` (sha256 `9d0c4ae7024a57af…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Jonah; The first edition, 1757-58, vol. 2 (the 1758 volume), pp. 508-524, transcribed for Freely Given Books, `../exposition/jonah/source/jonah-1758.tcp.xml` (sha256 `68099893dbb86dd1…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Micah; The first edition, 1757-58, vol. 2 (the 1758 volume), pp. 525-566, transcribed for Freely Given Books, `../exposition/micah/source/micah-1758.tcp.xml` (sha256 `91accb1d2550e586…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Nahum; The first edition, 1757-58, vol. 2 (the 1758 volume), pp. 567-582, transcribed for Freely Given Books, `../exposition/nahum/source/nahum-1758.tcp.xml` (sha256 `f52390bd7183d5ba…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Habakkuk; The first edition, 1757-58, vol. 2 (the 1758 volume), pp. 583-611, transcribed for Freely Given Books, `../exposition/habakkuk/source/habakkuk-1758.tcp.xml` (sha256 `dde82fa1cdf0e362…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Zephaniah; The first edition, 1757-58, vol. 2 (the 1758 volume), pp. 612-633, transcribed for Freely Given Books, `../exposition/zephaniah/source/zephaniah-1758.tcp.xml` (sha256 `92b421615ac319ea…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Haggai; The first edition, 1757-58, vol. 2 (the 1758 volume), pp. 634-645, transcribed for Freely Given Books, `../exposition/haggai/source/haggai-1758.tcp.xml` (sha256 `c2438a836360ae06…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Zechariah; The first edition, 1757-58, vol. 2 (the 1758 volume), pp. 646-717, transcribed for Freely Given Books, `../exposition/zechariah/source/zechariah-1758.tcp.xml` (sha256 `673b51c92e8e404f…`)
- source: An Exposition of the Books of the Prophets of the Old Testament: Malachi; The first edition, 1757-58, vol. 2 (the 1758 volume), pp. 718-741, transcribed for Freely Given Books, `../exposition/malachi/source/malachi-1758.tcp.xml` (sha256 `86e98995cf22da25…`)
- files: `exposition-of-the-old-testament-v1-cover-vol-1-front.png`, `exposition-of-the-old-testament-v1-cover-vol-1.pdf`, `exposition-of-the-old-testament-v1-cover-vol-10-front.png`, `exposition-of-the-old-testament-v1-cover-vol-10.pdf`, `exposition-of-the-old-testament-v1-cover-vol-11-front.png`, `exposition-of-the-old-testament-v1-cover-vol-11.pdf`, `exposition-of-the-old-testament-v1-cover-vol-12-front.png`, `exposition-of-the-old-testament-v1-cover-vol-12.pdf`, `exposition-of-the-old-testament-v1-cover-vol-13-front.png`, `exposition-of-the-old-testament-v1-cover-vol-13.pdf`, `exposition-of-the-old-testament-v1-cover-vol-14-front.png`, `exposition-of-the-old-testament-v1-cover-vol-14.pdf`, `exposition-of-the-old-testament-v1-cover-vol-2-front.png`, `exposition-of-the-old-testament-v1-cover-vol-2.pdf`, `exposition-of-the-old-testament-v1-cover-vol-3-front.png`, `exposition-of-the-old-testament-v1-cover-vol-3.pdf`, `exposition-of-the-old-testament-v1-cover-vol-4-front.png`, `exposition-of-the-old-testament-v1-cover-vol-4.pdf`, `exposition-of-the-old-testament-v1-cover-vol-5-front.png`, `exposition-of-the-old-testament-v1-cover-vol-5.pdf`, `exposition-of-the-old-testament-v1-cover-vol-6-front.png`, `exposition-of-the-old-testament-v1-cover-vol-6.pdf`, `exposition-of-the-old-testament-v1-cover-vol-7-front.png`, `exposition-of-the-old-testament-v1-cover-vol-7.pdf`, `exposition-of-the-old-testament-v1-cover-vol-8-front.png`, `exposition-of-the-old-testament-v1-cover-vol-8.pdf`, `exposition-of-the-old-testament-v1-cover-vol-9-front.png`, `exposition-of-the-old-testament-v1-cover-vol-9.pdf`, `exposition-of-the-old-testament-v1-vol-1.pdf`, `exposition-of-the-old-testament-v1-vol-10.pdf`, `exposition-of-the-old-testament-v1-vol-11.pdf`, `exposition-of-the-old-testament-v1-vol-12.pdf`, `exposition-of-the-old-testament-v1-vol-13.pdf`, `exposition-of-the-old-testament-v1-vol-14.pdf`, `exposition-of-the-old-testament-v1-vol-2.pdf`, `exposition-of-the-old-testament-v1-vol-3.pdf`, `exposition-of-the-old-testament-v1-vol-4.pdf`, `exposition-of-the-old-testament-v1-vol-5.pdf`, `exposition-of-the-old-testament-v1-vol-6.pdf`, `exposition-of-the-old-testament-v1-vol-7.pdf`, `exposition-of-the-old-testament-v1-vol-8.pdf`, `exposition-of-the-old-testament-v1-vol-9.pdf`, `exposition-of-the-old-testament-v1-cover-vol-1-back.webp`, `exposition-of-the-old-testament-v1-cover-vol-1-spine.webp`, `exposition-of-the-old-testament-v1-cover-vol-1-front.webp`, `exposition-of-the-old-testament-v1-cover-vol-10-back.webp`, `exposition-of-the-old-testament-v1-cover-vol-10-spine.webp`, `exposition-of-the-old-testament-v1-cover-vol-10-front.webp`, `exposition-of-the-old-testament-v1-cover-vol-11-back.webp`, `exposition-of-the-old-testament-v1-cover-vol-11-spine.webp`, `exposition-of-the-old-testament-v1-cover-vol-11-front.webp`, `exposition-of-the-old-testament-v1-cover-vol-12-back.webp`, `exposition-of-the-old-testament-v1-cover-vol-12-spine.webp`, `exposition-of-the-old-testament-v1-cover-vol-12-front.webp`, `exposition-of-the-old-testament-v1-cover-vol-13-back.webp`, `exposition-of-the-old-testament-v1-cover-vol-13-spine.webp`, `exposition-of-the-old-testament-v1-cover-vol-13-front.webp`, `exposition-of-the-old-testament-v1-cover-vol-14-back.webp`, `exposition-of-the-old-testament-v1-cover-vol-14-spine.webp`, `exposition-of-the-old-testament-v1-cover-vol-14-front.webp`, `exposition-of-the-old-testament-v1-cover-vol-2-back.webp`, `exposition-of-the-old-testament-v1-cover-vol-2-spine.webp`, `exposition-of-the-old-testament-v1-cover-vol-2-front.webp`, `exposition-of-the-old-testament-v1-cover-vol-3-back.webp`, `exposition-of-the-old-testament-v1-cover-vol-3-spine.webp`, `exposition-of-the-old-testament-v1-cover-vol-3-front.webp`, `exposition-of-the-old-testament-v1-cover-vol-4-back.webp`, `exposition-of-the-old-testament-v1-cover-vol-4-spine.webp`, `exposition-of-the-old-testament-v1-cover-vol-4-front.webp`, `exposition-of-the-old-testament-v1-cover-vol-5-back.webp`, `exposition-of-the-old-testament-v1-cover-vol-5-spine.webp`, `exposition-of-the-old-testament-v1-cover-vol-5-front.webp`, `exposition-of-the-old-testament-v1-cover-vol-6-back.webp`, `exposition-of-the-old-testament-v1-cover-vol-6-spine.webp`, `exposition-of-the-old-testament-v1-cover-vol-6-front.webp`, `exposition-of-the-old-testament-v1-cover-vol-7-back.webp`, `exposition-of-the-old-testament-v1-cover-vol-7-spine.webp`, `exposition-of-the-old-testament-v1-cover-vol-7-front.webp`, `exposition-of-the-old-testament-v1-cover-vol-8-back.webp`, `exposition-of-the-old-testament-v1-cover-vol-8-spine.webp`, `exposition-of-the-old-testament-v1-cover-vol-8-front.webp`, `exposition-of-the-old-testament-v1-cover-vol-9-back.webp`, `exposition-of-the-old-testament-v1-cover-vol-9-spine.webp`, `exposition-of-the-old-testament-v1-cover-vol-9-front.webp`

## A Day of Sacred Rest

John Owen's Exercitations concerning the name, original, nature, use and continuance of a day of sacred rest (1671), six exercitations on the Sabbath from its institution at creation to the Lord's day, written for his commentary on Hebrews; in modern spelling from the EEBO-TCP transcription of the 1671 London first edition, checked against its page images, with every Greek and Hebrew passage the transcription lacked read from the page.

- folder: `books/john-owen/a-day-of-sacred-rest`
- version v1: tag `john-owen/a-day-of-sacred-rest/v1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of this paperback
- source: EEBO-TCP A53694: Exercitations Concerning the Name, Original, Nature, Use, and Continuance of a Day of Sacred Rest (London, R. W. for Nath. Ponder, 1671; Wing O751) <https://github.com/textcreationpartnership/A53694>, `source/A53694.tcp.xml` (sha256 `3821f0769c8a4094…`)
- source: The transcription's keying slips corrected to the 1671 page, each read on the page images (the TCP file untouched) <https://archive.org/details/bim_early-english-books-1641-1700_exercitations-concerning_owen-john_1671_0>, `source/A53694.supplied.xml` (sha256 `e37d1cc1ff2ef4b7…`)
- witness: The 1671 first edition, the Union Theological Seminary copy the TCP was keyed from (EEBO film): local OCR (Kraken and Tesseract) collated with the TCP, every candidate and all 234 gaps (218 of them Greek or Hebrew) read on the page images <https://archive.org/details/bim_early-english-books-1641-1700_exercitations-concerning_owen-john_1671_0>
- witness: The second edition (London, 1671), a page-for-page resetting with no revision found: a check on hard readings and the Greek and Hebrew <https://archive.org/details/bim_early-english-books-1641-1700_exercitations-concerning_owen-john_1671>
- witness: The Works of John Owen, ed. William H. Goold, vol. 19 (Edinburgh, 1854): a cross-check for the Greek and Hebrew and the outline <https://archive.org/details/worksofjohnowend0019owen>
- files: `a-day-of-sacred-rest-v1.epub`, `a-day-of-sacred-rest-v1.pdf`, `a-day-of-sacred-rest-v1-cover-front.png`, `a-day-of-sacred-rest-v1-cover.pdf`, `a-day-of-sacred-rest-v1-reader.html`, `a-day-of-sacred-rest-v1-compare.html`, `a-day-of-sacred-rest-v1-cover-back.webp`, `a-day-of-sacred-rest-v1-cover-spine.webp`, `a-day-of-sacred-rest-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 104,783 printed words; 86.4% as printed
- changed in form only (spelling, case, punctuation): 13,748 words (13.1%)
- grammar modernized (hath -> has, thou -> you): 15 words (0.0%)
- changed in wording (emendations): 450 words (0.4%); 16 words added, 192 removed
- gaps in the transcription: 232, 232 restored, 0 left open

## A Day of Sacred Rest (Modern English)

John Owen's Exercitations concerning the name, original, nature, use and continuance of a day of sacred rest (1671), six exercitations on the Sabbath from its institution at creation to the Lord's day, written for his commentary on Hebrews; in modern spelling from the EEBO-TCP transcription of the 1671 London first edition, checked against its page images, with every Greek and Hebrew passage the transcription lacked read from the page.

- folder: `books/john-owen/a-day-of-sacred-rest`
- version v1: tag `john-owen/a-day-of-sacred-rest/modern/v1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (john-owen/a-day-of-sacred-rest/v1).
- files: `a-day-of-sacred-rest-v1-modern.epub`, `a-day-of-sacred-rest-v1-modern.pdf`, `a-day-of-sacred-rest-v1-cover-modern-front.png`, `a-day-of-sacred-rest-v1-cover-modern.pdf`, `a-day-of-sacred-rest-v1-modern-reader.html`, `a-day-of-sacred-rest-v1-cover-modern-back.webp`, `a-day-of-sacred-rest-v1-cover-modern-spine.webp`, `a-day-of-sacred-rest-v1-cover-modern-front.webp`

## Communion with God

John Owen's Of Communion with God the Father, Son, and Holy Ghost, each person distinctly, in love, grace, and consolation (1657), in modern spelling from the EEBO-TCP transcription of the Oxford first printing, checked against its page images, with every Greek and Hebrew passage the transcription lacked read from the page.

- folder: `books/john-owen/communion-with-god`
- version v1: tag `john-owen/communion-with-god/v1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of this paperback
- source: EEBO-TCP A53713: Of Communion with God the Father, Sonne, and Holy Ghost (Oxford, A. Lichfield for Tho. Robinson, 1657; Wing O778) <https://github.com/textcreationpartnership/A53713>, `source/A53713.tcp.xml` (sha256 `31cd5b1c03644e81…`)
- source: The transcription's misreadings corrected to the 1657 page, and the section numbers of its margin, each read on the page images (the TCP file untouched) <https://archive.org/details/bim_early-english-books-1641-1700_of-communion-with-god_owen-john_1657>, `source/A53713.supplied.xml` (sha256 `eb68b1541bbfcf73…`)
- witness: The 1657 first printing (EEBO film): three local OCR readings of all 324 images (Kraken, PaddleOCR, PaddleOCR-VL) collated with the TCP, every candidate and all 241 gaps (211 of them Greek or Hebrew) read on the page images <https://archive.org/details/bim_early-english-books-1641-1700_of-communion-with-god_owen-john_1657>
- witness: The Works of John Owen, ed. William H. Goold, vol. 2 (Edinburgh, 1851), as the Christian Classics Ethereal Library has it: a cross-check for the Greek and Hebrew, the Scripture references and the outline <https://ccel.org/ccel/owen/communion>
- files: `communion-with-god-v1.epub`, `communion-with-god-v1.pdf`, `communion-with-god-v1-cover-front.png`, `communion-with-god-v1-cover.pdf`, `communion-with-god-v1-reader.html`, `communion-with-god-v1-compare.html`, `communion-with-god-v1-cover-back.webp`, `communion-with-god-v1-cover-spine.webp`, `communion-with-god-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 144,101 printed words; 87.4% as printed
- changed in form only (spelling, case, punctuation): 16,722 words (11.6%)
- grammar modernized (hath -> has, thou -> you): 64 words (0.0%)
- changed in wording (emendations): 1,325 words (0.9%); 231 words added, 618 removed
- gaps in the transcription: 239, 239 restored, 0 left open
- notes: 0 added by the editor, 6 printed notes left out

## Communion with God (Modern English)

Owen's Communion with God in Modern English, the whole book: To the Reader, Part I (communion with the Father, in love), Part II (with the Son, in grace, personal and purchased, with the two digressions on Christ's excellence and on all wisdom laid up in him) and Part III (with the Holy Spirit, in consolation). Scripture from the Berean Standard Bible, kept closer to Owen's own Bible where his argument rests on its wording; his Latin and Greek translated in brackets.

- folder: `books/john-owen/communion-with-god`
- version v1: tag `john-owen/communion-with-god/modern/v1`, signed off 2026-12-29 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (john-owen/communion-with-god/v1).
- files: `communion-with-god-v1-modern.epub`, `communion-with-god-v1-modern.pdf`, `communion-with-god-v1-cover-modern-front.png`, `communion-with-god-v1-cover-modern.pdf`, `communion-with-god-v1-modern-reader.html`, `communion-with-god-v1-cover-modern-back.webp`, `communion-with-god-v1-cover-modern-spine.webp`, `communion-with-god-v1-cover-modern-front.webp`

## Indwelling Sin

Owen's Indwelling Sin from the second edition (London, 1675), EEBO-TCP A53712, its gaps restored from the page and the transcription's slips corrected, with the first edition (1668) and Goold's text (1850-53) as witnesses.

- folder: `books/john-owen/indwelling-sin`
- version v3.1: tag `john-owen/indwelling-sin/v3.1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 3 of this paperback
- a point version: an improved ebook after Lulu revision 3; the print PDFs are that revision's (v3, built from its tag)
- sign-off note: Print: changed since v3 (indwelling-sin.pdf: 1 page(s) differ: 227); not a Lulu revision.
- source: EEBO-TCP A53712: John Owen, The Nature, Power, Deceit, and Prevalency of the Remainders of Indwelling-Sin in Believers (London: printed for Thomas Cockerill, 1675), the second edition, the last in Owen's lifetime: the text <https://github.com/textcreationpartnership/A53712>, `source/A53712.tcp.xml` (sha256 `87a10f8feec4f69d…`)
- source: The transcription's keying slips corrected to the 1675 page, each read on the page image (the TCP file untouched) <https://archive.org/details/bim_early-english-books-1641-1700_the-nature-power-decei_owen-john_1675>, `source/A53712.supplied.xml` (sha256 `2260217c597f9f24…`)
- source: CCEL ThML: John Owen, Indwelling Sin, from The Works of John Owen, ed. William H. Goold, vol. 6 (1850-53): a witness, and the guide to the outline levels <https://www.ccel.org/ccel/o/owen/indwellingsin.xml>, `source/indwellingsin.ccel.witness.xml` (sha256 `d96a21545e33e34e…`)
- witness: The 1675 printing (archive.org scan, EEBO microfilm), read with Kraken and Tesseract and collated with the TCP: the gaps restored (Greek and Hebrew from the page) and the keying slips <https://archive.org/details/bim_early-english-books-1641-1700_the-nature-power-decei_owen-john_1675>
- witness: The first edition (London: Elizabeth Calvert, 1668), read with Kraken and Tesseract: Owen's revisions checked (none of substance) and the 1675 printer's slips settled <https://archive.org/details/bim_early-english-books-1641-1700_the-nature-power-decei_owen-john_1668>
- files: `indwelling-sin-v3-cover-front.png`, `indwelling-sin-v3.1.epub`, `indwelling-sin-v3.pdf`, `indwelling-sin-v3-cover.pdf`, `indwelling-sin-v3.1-reader.html`, `indwelling-sin-v3.1-compare.html`, `indwelling-sin-v3-cover-back.webp`, `indwelling-sin-v3-cover-spine.webp`, `indwelling-sin-v3-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 88,925 printed words; 97.5% as printed
- changed in form only (spelling, case, punctuation): 1,661 words (1.9%)
- grammar modernized (hath -> has, thou -> you): 31 words (0.0%)
- changed in wording (emendations): 507 words (0.6%); 7 words added, 229 removed
- gaps in the transcription: 214, 214 restored, 0 left open

## Indwelling Sin (Modern English)

Owen's Indwelling Sin from the second edition (London, 1675), EEBO-TCP A53712, its gaps restored from the page and the transcription's slips corrected, with the first edition (1668) and Goold's text (1850-53) as witnesses.

- folder: `books/john-owen/indwelling-sin`
- version v1: tag `john-owen/indwelling-sin/modern/v1`, signed off 2026-11-22 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v3
- sign-off note: Based on: the Classic v3 (john-owen/indwelling-sin/v3).
- files: `indwelling-sin-v1-modern.pdf`, `indwelling-sin-v1-cover-modern.pdf`, `indwelling-sin-v1-cover-modern-front.png`, `indwelling-sin-v1-modern.epub`, `indwelling-sin-v1-modern-reader.html`, `indwelling-sin-v1-cover-modern-back.webp`, `indwelling-sin-v1-cover-modern-spine.webp`, `indwelling-sin-v1-cover-modern-front.webp`

## Of Temptation

Owen's Of Temptation from the first edition (Oxford, 1658), EEBO-TCP A90277, its printer's errata and the transcription's slips corrected, with Goold's text (1850-53) as the guide to modern wording.

- folder: `books/john-owen/of-temptation`
- version v3.1: tag `john-owen/of-temptation/v3.1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 3 of this paperback
- a point version: an improved ebook after Lulu revision 3; the print PDFs are that revision's (v3, built from its tag)
- sign-off note: Print: the same as v3, page for page (Lulu revision 3).
- source: EEBO-TCP A90277: John Owen, Of Temptation: the Nature and Power of It (Oxford: Leon. Lichfield for Tho. Robinson, 1658), the first edition: the text <https://github.com/textcreationpartnership/A90277>, `source/A90277.tcp.xml` (sha256 `9270022961e61afb…`)
- source: CCEL ThML: John Owen, Of Temptation, from The Works of John Owen, ed. William H. Goold, vol. 6 (1850-53), a witness and the modernization layer's guide: source/wording-decisions.md <https://www.ccel.org/ccel/o/owen/temptation.xml>, `source/temptation.ccel.witness.xml` (sha256 `6b5231f59965fe7b…`)
- witness: The 1721 printing (archive.org scan, EEBO microfilm), read with Kraken and Tesseract and collated with the TCP (work/of-temptation/collate-3m): the TCP's keying slips, source/errata.md <https://archive.org/details/bim_eighteenth-century_of-temptation-the-natur_owen-john_1721>
- witness: The Works of John Owen, ed. William H. Goold, vol. 6 (Johnstone and Hunter, 1850-53), the printing CCEL follows <https://archive.org/details/worksofjohnowe185006owen>
- files: `of-temptation-v3-cover-front.png`, `of-temptation-v3.1.epub`, `of-temptation-v3.pdf`, `of-temptation-v3-cover.pdf`, `of-temptation-v3.1-reader.html`, `of-temptation-v3.1-compare.html`, `of-temptation-v3-cover-back.webp`, `of-temptation-v3-cover-spine.webp`, `of-temptation-v3-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 33,135 printed words; 72.7% as printed
- changed in form only (spelling, case, punctuation): 7,929 words (23.9%)
- grammar modernized (hath -> has, thou -> you): 71 words (0.2%)
- changed in wording (emendations): 1,044 words (3.2%); 176 words added, 337 removed
- gaps in the transcription: 10, 10 restored, 0 left open
- notes: 0 added by the editor, 5 printed notes left out

## Of Temptation (Modern English)

Owen's Of Temptation from the first edition (Oxford, 1658), EEBO-TCP A90277, its printer's errata and the transcription's slips corrected, with Goold's text (1850-53) as the guide to modern wording.

- folder: `books/john-owen/of-temptation`
- version v1: tag `john-owen/of-temptation/modern/v1`, signed off 2026-11-22 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v3
- sign-off note: Based on: the Classic v3 (john-owen/of-temptation/v3).
- files: `of-temptation-v1-modern.pdf`, `of-temptation-v1-cover-modern.pdf`, `of-temptation-v1-cover-modern-front.png`, `of-temptation-v1-modern.epub`, `of-temptation-v1-modern-reader.html`, `of-temptation-v1-cover-modern-back.webp`, `of-temptation-v1-cover-modern-spine.webp`, `of-temptation-v1-cover-modern-front.webp`

## Owen on Sin

Owen's Of Temptation (1658) and The Mortification of Sin (1656) in one paperback, Of Temptation first: each is the text of its own edition here, unchanged, with its own ebook and record of every change.

- folder: `books/john-owen/owen-on-sin`
- version v2.1: tag `john-owen/owen-on-sin/v2.1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 2 of this paperback
- a point version of a print volume: made from newer sign-offs of its books, its print the same as Lulu revision 2's, page for page (the print PDFs are v2's, built from its tag)
- a print volume, made from: john-owen/of-temptation v3.1 (`john-owen/of-temptation/v3.1`), john-owen/the-mortification-of-sin v4.1 (`john-owen/the-mortification-of-sin/v4.1`)
- sign-off note: Made from: Of Temptation v3.1 (john-owen/of-temptation/v3.1); The Mortification of Sin v4.1 (john-owen/the-mortification-of-sin/v4.1).

Print: the same as v2, page for page (Lulu revision 2).
- files: `owen-on-sin-v2.pdf`, `owen-on-sin-v2-cover.pdf`, `owen-on-sin-v2-cover-front.png`, `owen-on-sin-v2-cover-back.webp`, `owen-on-sin-v2-cover-spine.webp`, `owen-on-sin-v2-cover-front.webp`

## Owen on Sin (Modern English)

Owen's Of Temptation (1658) and The Mortification of Sin (1656) in one paperback in Modern English, Of Temptation first: each is the text of its own Modern English edition, unchanged.

- folder: `books/john-owen/owen-on-sin`
- version v1: tag `john-owen/owen-on-sin/modern/v1`, signed off 2026-11-22 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- a print volume, made from: john-owen/of-temptation v1 (`john-owen/of-temptation/modern/v1`), john-owen/the-mortification-of-sin v1 (`john-owen/the-mortification-of-sin/modern/v1`)
- sign-off note: Made from: Of Temptation (Modern English) v1 (john-owen/of-temptation/modern/v1); The Mortification of Sin (Modern English) v1 (john-owen/the-mortification-of-sin/modern/v1).
- files: `owen-on-sin-v1-modern.pdf`, `owen-on-sin-v1-cover-modern.pdf`, `owen-on-sin-v1-cover-modern-back.webp`, `owen-on-sin-v1-cover-modern-spine.webp`, `owen-on-sin-v1-cover-modern-front.webp`

## The Death of Death in the Death of Christ

Owen's Death of Death in the Death of Christ in William Goold's text, as CCEL gives it, with CCEL's slips corrected against Goold's printing and Owen's own wording, chiefly his quotations of Scripture, restored from the 1648 first edition.

- folder: `books/john-owen/the-death-of-death`
- version v4: tag `john-owen/the-death-of-death/v4`, signed off 2026-12-08 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 4 of this paperback
- source: CCEL ThML: John Owen, The Death of Death in the Death of Christ (Goold's text, The Works of John Owen, vol. 10, 1850-53) <https://www.ccel.org/ccel/o/owen/deathofdeath.xml>, `source/deathofdeath.thml.xml` (sha256 `c76ae424be0caab0…`)
- witness: Salus Electorum, Sanguis Jesu: or, The Death of Death in the Death of Christ (London, 1648), the first edition, archive.org scan, read on the page images and by local OCR: source/collation/*.jsonl <https://archive.org/details/bim_early-english-books-1641-1700_salus-electorum-sanguis_owen-john_1648>
- witness: The Works of John Owen, ed. William H. Goold, vol. 10 (1850), archive.org scan and local OCR, the printing CCEL was keyed from: source/collation/goold-ccel.jsonl <https://archive.org/details/worksofjohnowend0000owen>
- files: `the-death-of-death-v4-cover-front.png`, `the-death-of-death-v4-cover.pdf`, `the-death-of-death-v4.epub`, `the-death-of-death-v4.pdf`, `the-death-of-death-v4-reader.html`, `the-death-of-death-v4-compare.html`, `the-death-of-death-v4-cover-back.webp`, `the-death-of-death-v4-cover-spine.webp`, `the-death-of-death-v4-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 191,818 printed words; 98.6% as printed
- changed in form only (spelling, case, punctuation): 1,887 words (1.0%)
- grammar modernized (hath -> has, thou -> you): 45 words (0.0%)
- changed in wording (emendations): 842 words (0.4%); 156 words added, 363 removed
- gaps in the transcription: none
- notes: 0 added by the editor, 17 printed notes left out

## The Death of Death in the Death of Christ (Modern English)

Owen's Death of Death in Modern English, the whole book: the dedication, the attestations and To the Reader, Books I-IV (the end of the death of Christ and what the Father, Son and Holy Spirit each did, the objections answered; the proper end and effect of that death, impetration and application; then the arguments against universal redemption, from the covenant, the role Christ took on, redemption, reconciliation, satisfaction and merit; then Book IV, the objections answered from Scripture and from reason, the chief arguments for the general ransom taken up one by one), and the two appendices (the testimonies of the ancients and the answer on Mr Sprigge).

- folder: `books/john-owen/the-death-of-death`
- version v2: tag `john-owen/the-death-of-death/modern/v2`, signed off 2026-12-08 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 2 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v4
- sign-off note: Based on: the Classic v4 (john-owen/the-death-of-death/v4).
- files: `the-death-of-death-v2-cover-modern-front.png`, `the-death-of-death-v2-cover-modern.pdf`, `the-death-of-death-v2-modern.epub`, `the-death-of-death-v2-modern.pdf`, `the-death-of-death-v2-modern-reader.html`, `the-death-of-death-v2-cover-modern-back.webp`, `the-death-of-death-v2-cover-modern-spine.webp`, `the-death-of-death-v2-cover-modern-front.webp`

## The Mortification of Sin

Owen's Of the Mortification of Sin in Believers from the second edition (London, 1668), the last in Owen's lifetime, EEBO-TCP A53715, its gaps restored from the page and the transcription's slips corrected, with Goold's text (1850-53) as a witness; and a Modern English edition of it.

- folder: `books/john-owen/the-mortification-of-sin`
- version v4.1: tag `john-owen/the-mortification-of-sin/v4.1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 4 of this paperback
- a point version: an improved ebook after Lulu revision 4; the print PDFs are that revision's (v4, built from its tag)
- sign-off note: Print: the same as v4, page for page (Lulu revision 4).
- source: EEBO-TCP A53715: John Owen, Of the Mortification of Sin in Believers (London: printed for Nathanael Ponder, 1668), the second edition: the text <https://github.com/textcreationpartnership/A53715>, `source/A53715.tcp.xml` (sha256 `4603d4fd73838e69…`)
- source: The transcription's keying slips corrected to the 1668 page, each read on the page image (the TCP file untouched) <https://archive.org/details/bim_early-english-books-1641-1700_of-the-mortification-of-_owen-john-dd_1668>, `source/A53715.supplied.xml` (sha256 `ecee4bd05ea2b304…`)
- source: CCEL ThML: John Owen, Of the Mortification of Sin in Believers, from The Works of John Owen, ed. William H. Goold, vol. 6 (1850-53): a witness, and the guide to the outline levels <https://www.ccel.org/ccel/o/owen/mort.xml>, `source/mort.ccel.witness.xml` (sha256 `e3577b8e81583250…`)
- witness: The 1668 printing (archive.org scan, EEBO microfilm), read with Kraken and Tesseract and collated with the TCP: the gaps restored (Greek from the page) and the keying slips <https://archive.org/details/bim_early-english-books-1641-1700_of-the-mortification-of-_owen-john-dd_1668>
- witness: The Works of John Owen, ed. William H. Goold, vol. 6 (Johnstone and Hunter, 1850-53), the edition's base until 2026-11-14: wording and references compared <https://archive.org/details/worksofjohnowe185006owen>
- files: `the-mortification-of-sin-v4-cover-front.png`, `the-mortification-of-sin-v4.1.epub`, `the-mortification-of-sin-v4.pdf`, `the-mortification-of-sin-v4-cover.pdf`, `the-mortification-of-sin-v4.1-reader.html`, `the-mortification-of-sin-v4.1-compare.html`, `the-mortification-of-sin-v4-cover-back.webp`, `the-mortification-of-sin-v4-cover-spine.webp`, `the-mortification-of-sin-v4-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 43,857 printed words; 96.1% as printed
- changed in form only (spelling, case, punctuation): 1,309 words (3.0%)
- grammar modernized (hath -> has, thou -> you): 36 words (0.1%)
- changed in wording (emendations): 369 words (0.8%); 10 words added, 116 removed
- gaps in the transcription: 163, 163 restored, 0 left open

## The Mortification of Sin (Modern English)

Owen's Of the Mortification of Sin in Believers from the second edition (London, 1668), the last in Owen's lifetime, EEBO-TCP A53715, its gaps restored from the page and the transcription's slips corrected, with Goold's text (1850-53) as a witness; and a Modern English edition of it.

- folder: `books/john-owen/the-mortification-of-sin`
- version v1: tag `john-owen/the-mortification-of-sin/modern/v1`, signed off 2026-11-22 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v4
- sign-off note: Based on: the Classic v4 (john-owen/the-mortification-of-sin/v4).
- files: `the-mortification-of-sin-v1-modern.pdf`, `the-mortification-of-sin-v1-cover-modern.pdf`, `the-mortification-of-sin-v1-cover-modern-front.png`, `the-mortification-of-sin-v1-modern.epub`, `the-mortification-of-sin-v1-modern-reader.html`, `the-mortification-of-sin-v1-cover-modern-back.webp`, `the-mortification-of-sin-v1-cover-modern-spine.webp`, `the-mortification-of-sin-v1-cover-modern-front.webp`

## On Simony

Wyclif's Latin treatise On Simony (c. 1379-80), with our own English translation: the Latin of the Wyclif Society's edition (1898), transcribed and checked word by word against the printed page, and a new translation into modern English with the 1898 editors' side-notes and source notes and our own explanatory notes.

- folder: `books/john-wyclif/wyclif-on-simony`
- version v1: tag `john-wyclif/wyclif-on-simony/v1`, signed off 2026-12-18 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 1 of this paperback
- source: Our transcription of Iohannis Wyclif Tractatus de simonia, ed. Herzberg-Fränkel and Dziewicki (London: Wyclif Society, 1898), pp. 1-113 (CC0): begun from the Simony Reading Room's transcription and corrected word by word against the page images and then read a second time in full (about 1,220 corrections and the print's italics, with two OCR readings of the scan as witnesses), the 1898 English side-notes set as each chapter's headings. Method: source/SOURCES.md <https://archive.org/details/iohanniswycliftr16wycl>, `source/de-simonia-1898.thml.xml` (sha256 `511e8590889cd2c8…`)
- witness: The Simony Reading Room (Conley Owens): a Latin transcription and an English translation of De simonia, both public domain by its author's wish; the transcription was the starting text of ours, the translation a cross-check of ours, chapter by chapter <https://simony.sellingjesus.org/readings>
- witness: The 1898 scan's own OCR (archive.org text layer) and our Tesseract (Latin) reading of the same pages: witnesses in the word-by-word check <https://archive.org/details/iohanniswycliftr16wycl>
- files: `wyclif-on-simony-v1-cover-front.png`, `wyclif-on-simony-v1-cover.pdf`, `wyclif-on-simony-v1-on-simony.epub`, `wyclif-on-simony-v1-on-simony.pdf`, `wyclif-on-simony-v1-on-simony-reader.html`, `wyclif-on-simony-v1-on-simony-compare.html`, `wyclif-on-simony-v1-on-simony-parallel.html`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 30,692 printed words; 99.4% as printed
- changed in form only (spelling, case, punctuation): 185 words (0.6%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## On Simony (Modern English)

Our English translation of Wyclif's On Simony (c. 1379-80) from the Latin of the Wyclif Society's edition (1898), in modern English: Scripture from the Berean Standard Bible, the 1898 editors' side-notes as headings, their identifications of Wyclif's sources and our own explanatory notes in the footnotes, every note checked against a source.

- folder: `books/john-wyclif/wyclif-on-simony`
- version v1: tag `john-wyclif/wyclif-on-simony/modern/v1`, signed off 2026-12-18 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (john-wyclif/wyclif-on-simony/v1).
- files: `wyclif-on-simony-v1-cover-modern-front.png`, `wyclif-on-simony-v1-cover-modern.pdf`, `wyclif-on-simony-v1-on-simony-modern.epub`, `wyclif-on-simony-v1-on-simony-modern.pdf`, `wyclif-on-simony-v1-on-simony-modern-reader.html`, `wyclif-on-simony-v1-cover-modern-back.webp`, `wyclif-on-simony-v1-cover-modern-spine.webp`, `wyclif-on-simony-v1-cover-modern-front.webp`

## A Surprising Work of God

Edwards's three writings on the revival in New England, 1737-1743, in one book and in modern spelling: A Faithful Narrative, from our own transcription of the third edition (Boston, 1738); The Distinguishing Marks, from the Evans-TCP transcription of its 1741 Boston printing; and his 1743 letter to Prince on the revival at Northampton, from our own transcription of its first printing in The Christian History (Boston, 1744).

- folder: `books/jonathan-edwards/a-surprising-work-of-god`
- version v1.1: tag `jonathan-edwards/a-surprising-work-of-god/v1.1`, signed off 2026-12-05 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of this paperback
- a point version: an improved ebook after Lulu revision 1; the print PDFs are that revision's (v1, built from its tag)
- one book made of: A Faithful Narrative of the Surprising Work of God (`books/jonathan-edwards/a-faithful-narrative-of-the-surprising-work-of-god`), The Distinguishing Marks of a Work of the Spirit of God (`books/jonathan-edwards/the-distinguishing-marks-of-a-work-of-the-spirit-of-god`), An Account of the Revival at Northampton, 1740–1742 (`books/jonathan-edwards/an-account-of-the-revival-at-northampton`)
- sign-off note: Made of: A Faithful Narrative of the Surprising Work of God; The Distinguishing Marks of a Work of the Spirit of God; An Account of the Revival at Northampton, 1740–1742.

Print: changed since v1 (a-surprising-work-of-god.pdf: 3 page(s) differ: 5, 113, 213); not a Lulu revision.

Part pages carry each work's descriptive line
- source: Our transcription (CC0) of A Faithful Narrative, the third edition (Boston: S. Kneeland and T. Green, 1738; Evans 4240): each page read from the archive.org scan against Kraken and Tesseract drafts, letters lost at the inner margin supplied from the London edition of 1737 and, in the Boston ministers' preface, from an 1831 reprint: source/transcription/ <https://archive.org/details/bim_eighteenth-century_a-faithful-narrative-of-_edwards-jonathan_1738>, `../a-faithful-narrative-of-the-surprising-work-of-god/source/FN1738.tcp.xml` (sha256 `16444a34ea1a2622…`)
- source: Evans-TCP N03831: The Distinguishing Marks of a Work of the Spirit of God (Boston, S. Kneeland and T. Green, 1741; Evans 4711) <https://github.com/textcreationpartnership/N03831>, `../the-distinguishing-marks-of-a-work-of-the-spirit-of-god/source/N03831.tcp.xml` (sha256 `cf6198d409ca2c28…`)
- source: Corrections to the TCP transcription from the 1741 page images (the archive.org copy and the clearer Yale Beinecke copy): words it misread ("Souls", "not", "sounded", "Hereby", "mutter", "Propitiation" and others) and stops it dropped or changed, and the three errata places the TCP had already corrected restored to the print <https://archive.org/details/bim_eighteenth-century_the-distinguishing-marks_edwards-jonathan_1741>, `../the-distinguishing-marks-of-a-work-of-the-spirit-of-god/source/N03831.supplied.xml` (sha256 `cfb1edc2b1be55dd…`)
- source: Our transcription (CC0) of Edwards's letter as printed in Thomas Prince's The Christian History, Nos. 46-48 (Boston, 14, 21 and 28 January 1744): each page read from the archive.org scan against Kraken and Tesseract drafts: source/transcription/ <https://archive.org/details/sim_christian-history-containing-accounts_1744-01-14_46>, `../an-account-of-the-revival-at-northampton/source/PL1744.tcp.xml` (sha256 `3056dc95f94fde05…`)
- witness: A Faithful Narrative, London: John Oswald, 1737, the first edition (archive.org scan): the witness for every letter the Boston copy lost in the gutter (gutter-fills.tsv) <https://archive.org/details/bim_eighteenth-century_a-faithful-narrative-of-_edwards-jonathan_1737>
- witness: An 1831 reprint of the Boston ministers' preface (archive.org), the only witness for the letters lost there, which London does not print <https://archive.org/details/edwardsonrevival00edwa>
- witness: The 1741 Boston printing, page images: every gap read from it and the TCP collated against it <https://archive.org/details/bim_eighteenth-century_the-distinguishing-marks_edwards-jonathan_1741>
- witness: The 1741 Boston printing, Yale Beinecke copy (Mia6 Ed96 A13), colour page images: the TCP collated against it word for word and stop for stop <https://collections.library.yale.edu/catalog/32195453>
- witness: Monergism's modern text: wording compared <https://monergism.com/thethreshold/sdg/edwards/edwards_distinguishingmarks.html>
- files: `a-surprising-work-of-god-v1-cover-front.png`, `a-surprising-work-of-god-v1.1.epub`, `a-surprising-work-of-god-v1.pdf`, `a-surprising-work-of-god-v1-cover.pdf`, `a-surprising-work-of-god-v1.1-reader.html`, `a-surprising-work-of-god-v1.1-compare.html`, `a-surprising-work-of-god-v1-cover-back.webp`, `a-surprising-work-of-god-v1-cover-spine.webp`, `a-surprising-work-of-god-v1-cover-front.webp`

Fidelity to the source of A Faithful Narrative of the Surprising Work of God (counted from the TEI's record of every decision; ./fgb coverage):

- 34,846 printed words; 84.4% as printed
- changed in form only (spelling, case, punctuation): 5,328 words (15.3%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 96 words (0.3%); 0 words added, 4 removed
- gaps in the transcription: none

Fidelity to the source of The Distinguishing Marks of a Work of the Spirit of God (counted from the TEI's record of every decision; ./fgb coverage):

- 34,170 printed words; 81.4% as printed
- changed in form only (spelling, case, punctuation): 6,338 words (18.5%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 16 words (0.0%); 3 words added, 10 removed
- gaps in the transcription: 25, 25 restored, 0 left open

Fidelity to the source of An Account of the Revival at Northampton, 1740–1742 (counted from the TEI's record of every decision; ./fgb coverage):

- 5,570 printed words; 78.3% as printed
- changed in form only (spelling, case, punctuation): 1,179 words (21.2%)
- grammar modernized (hath -> has, thou -> you): 2 words (0.0%)
- changed in wording (emendations): 27 words (0.5%); 0 words added, 0 removed
- gaps in the transcription: none

## A Surprising Work of God (Modern English)

Edwards's three writings on the revival in New England, 1737-1743, in one book in Modern English: A Faithful Narrative, from the third edition (Boston, 1738); The Distinguishing Marks (Boston, 1741); and his 1743 letter to Prince on the revival at Northampton, from its first printing in The Christian History (Boston, 1744).

- folder: `books/jonathan-edwards/a-surprising-work-of-god`
- version v1: tag `jonathan-edwards/a-surprising-work-of-god/modern/v1`, signed off 2026-12-05 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1.1
- one book made of: A Faithful Narrative of the Surprising Work of God (`books/jonathan-edwards/a-faithful-narrative-of-the-surprising-work-of-god`), The Distinguishing Marks of a Work of the Spirit of God (`books/jonathan-edwards/the-distinguishing-marks-of-a-work-of-the-spirit-of-god`), An Account of the Revival at Northampton, 1740–1742 (`books/jonathan-edwards/an-account-of-the-revival-at-northampton`)
- sign-off note: Made of: A Faithful Narrative of the Surprising Work of God; The Distinguishing Marks of a Work of the Spirit of God; An Account of the Revival at Northampton, 1740–1742.

Based on: the Classic v1.1 (jonathan-edwards/a-surprising-work-of-god/v1.1).
- files: `a-surprising-work-of-god-v1-modern.pdf`, `a-surprising-work-of-god-v1-cover-modern.pdf`, `a-surprising-work-of-god-v1-cover-modern-front.png`, `a-surprising-work-of-god-v1-modern.epub`, `a-surprising-work-of-god-v1-modern-reader.html`, `a-surprising-work-of-god-v1-cover-modern-back.webp`, `a-surprising-work-of-god-v1-cover-modern-spine.webp`, `a-surprising-work-of-god-v1-cover-modern-front.webp`

## Religious Affections

Jonathan Edwards's A Treatise Concerning Religious Affections (Boston, 1746), in modern spelling from the Evans-TCP transcription of the first edition; illegible letters restored and transcription slips corrected from the 1746 page images, with the printed errata applied.

- folder: `books/jonathan-edwards/religious-affections`
- version v1.1: tag `jonathan-edwards/religious-affections/v1.1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of this paperback
- a point version: an improved ebook after Lulu revision 1; the print PDFs are that revision's (v1, built from its tag)
- sign-off note: Print: changed since v1 (religious-affections.pdf: 1 page(s) differ: 177); not a Lulu revision.
- source: Evans-TCP N04635: A Treatise Concerning Religious Affections, in Three Parts (Boston, S. Kneeland and T. Green, 1746; Evans 5767) <https://github.com/textcreationpartnership/N04635>, `source/N04635.tcp.xml` (sha256 `238dbbe338902d11…`)
- source: Corrections to the TCP transcription, read on the 1746 page images (dropped and misread words, f for s, among others) <https://archive.org/details/treatiseconcerni1746edwa>, `source/N04635.supplied.xml` (sha256 `2cfb23614e997a11…`)
- witness: The 1746 printing, Princeton Theological Seminary copy, archive.org scan: local OCR (Kraken and Tesseract) collated with the TCP; gaps, slips and the errata page read on its page images <https://archive.org/details/treatiseconcerni1746edwa>
- witness: The 1768 New York edition (J. Parker for G. Noel, set from 1746), archive.org scan, local OCR collated as a second reading <https://archive.org/details/treatiseconcerni00edwa>
- witness: CCEL's modern-spelling text (the Worcester line), a check on case and spelling only <https://www.ccel.org/ccel/edwards/affections.html>
- files: `religious-affections-v1-cover-front.png`, `religious-affections-v1.1.epub`, `religious-affections-v1.pdf`, `religious-affections-v1-cover.pdf`, `religious-affections-v1.1-reader.html`, `religious-affections-v1.1-compare.html`, `religious-affections-v1-cover-back.webp`, `religious-affections-v1-cover-spine.webp`, `religious-affections-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 181,653 printed words; 79.7% as printed
- changed in form only (spelling, case, punctuation): 36,385 words (20.0%)
- grammar modernized (hath -> has, thou -> you): 4 words (0.0%)
- changed in wording (emendations): 429 words (0.2%); 16 words added, 30 removed
- gaps in the transcription: 1377, 1377 restored, 0 left open

## Religious Affections (Modern English)

Jonathan Edwards's A Treatise Concerning Religious Affections (Boston, 1746), in modern spelling from the Evans-TCP transcription of the first edition; illegible letters restored and transcription slips corrected from the 1746 page images, with the printed errata applied.

- folder: `books/jonathan-edwards/religious-affections`
- version v2.1: tag `jonathan-edwards/religious-affections/modern/v2.1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 2 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- a point version: an improved ebook after Lulu revision 2; the print PDFs are that revision's (v2, built from its tag)
- sign-off note: Based on: the Classic v1 (jonathan-edwards/religious-affections/v1).

Print: changed since v2 (religious-affections-modern.pdf: 1 page(s) differ: 178); not a Lulu revision.
- files: `religious-affections-v2-cover-modern-front.png`, `religious-affections-v2.1-modern.epub`, `religious-affections-v2-modern.pdf`, `religious-affections-v2-cover-modern.pdf`, `religious-affections-v2.1-modern-reader.html`, `religious-affections-v2-cover-modern-back.webp`, `religious-affections-v2-cover-modern-spine.webp`, `religious-affections-v2-cover-modern-front.webp`

## Sinners in the Hands of an Angry God

Edwards's Enfield sermon (1741) from its second edition, in modern spelling, a small hand-out book quoting scripture from the Berean Standard Bible (two KJV quotations kept where Edwards builds on their words).

- folder: `books/jonathan-edwards/sinners-in-the-hands-of-an-angry-god`
- version v10: tag `jonathan-edwards/sinners-in-the-hands-of-an-angry-god/v10`, signed off 2026-11-18 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 10 of this paperback
- source: EEBO-TCP (Evans) N05520: Edwards, True Grace (New York, James Parker, 1753), with the second edition of Sinners in the Hands of an Angry God bound after it (pp. 43-62) <https://github.com/textcreationpartnership/N05520>, `source/N05520.tcp.xml` (sha256 `9600c9fdc53098be…`)
- witness: The Berean Standard Bible, for the scripture quotations: source/proofread-report.md <https://berean.bible/>
- files: `sinners-in-the-hands-of-an-angry-god-v10.pdf`, `sinners-in-the-hands-of-an-angry-god-v10-cover.pdf`, `sinners-in-the-hands-of-an-angry-god-v10-cover-front.png`, `sinners-in-the-hands-of-an-angry-god-v10.epub`, `sinners-in-the-hands-of-an-angry-god-v10-reader.html`, `sinners-in-the-hands-of-an-angry-god-v10-compare.html`, `sinners-in-the-hands-of-an-angry-god-v10-cover-back.webp`, `sinners-in-the-hands-of-an-angry-god-v10-cover-spine.webp`, `sinners-in-the-hands-of-an-angry-god-v10-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 23,249 printed words; 80.0% as printed
- changed in form only (spelling, case, punctuation): 4,075 words (17.5%)
- grammar modernized (hath -> has, thou -> you): 11 words (0.0%)
- changed in wording (emendations): 565 words (2.4%); 166 words added, 236 removed
- gaps in the transcription: 11, 7 restored, 4 left open

## Sinners in the Hands of an Angry God (Modern English)

Edwards's Enfield sermon (1741) from its second edition, in modern spelling, a small hand-out book quoting scripture from the Berean Standard Bible (two KJV quotations kept where Edwards builds on their words).

- folder: `books/jonathan-edwards/sinners-in-the-hands-of-an-angry-god`
- version v2: tag `jonathan-edwards/sinners-in-the-hands-of-an-angry-god/modern/v2`, signed off 2026-11-22 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 2 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v10
- sign-off note: Based on: the Classic v10 (jonathan-edwards/sinners-in-the-hands-of-an-angry-god/v10).
- files: `sinners-in-the-hands-of-an-angry-god-v2-modern.pdf`, `sinners-in-the-hands-of-an-angry-god-v2-cover-modern.pdf`, `sinners-in-the-hands-of-an-angry-god-v2-cover-modern-front.png`, `sinners-in-the-hands-of-an-angry-god-v2-modern.epub`, `sinners-in-the-hands-of-an-angry-god-v2-modern-reader.html`, `sinners-in-the-hands-of-an-angry-god-v2-cover-modern-back.webp`, `sinners-in-the-hands-of-an-angry-god-v2-cover-modern-spine.webp`, `sinners-in-the-hands-of-an-angry-god-v2-cover-modern-front.webp`

## The Bruised Reed and Smoking Flax

Sibbes's The Bruised Reed and Smoking Flax in the words and italics of the 1635 printing, the last of his lifetime and the fullest text, with his enlargements of 1631-35: our own transcription from the page images, made from the EEBO-TCP text of the first edition (1630), in modern spelling.

- folder: `books/richard-sibbes/the-bruised-reed`
- version v2.1: tag `richard-sibbes/the-bruised-reed/v2.1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 2 of this paperback
- a point version: an improved ebook after Lulu revision 2; the print PDFs are that revision's (v2, built from its tag)
- sign-off note: Print: changed since v2 (the-bruised-reed.pdf: 6 page(s) differ: 20, 60, 71, 96, 117, 129); not a Lulu revision.
- source: Our transcription of the 1635 printing (London: M.F. for R. Dawlman, 1635) (CC0): the 1630 TCP text corrected to the 1635 page word by word, with every passage, word and margin note 1635 adds read from the page images; where the 1635 film is unreadable, the 1630 reading is marked as supplied. Method and accuracy: source/transcription-report.md <https://archive.org/details/bim_early-english-books-1475-1640_the-bruised-reed-and-smo_sibbes-richard_1635>, `source/bruised-reed-1635.tcp.xml` (sha256 `e0d5c25935df0bea…`)
- source: EEBO-TCP A12171: The Bruised Reede, and Smoaking Flax (London, 1630; STC 22479), the first edition (CC0), keyed from EEBO image set 2554: the starting text of our transcription, kept untouched as a witness: source/SOURCES.md <https://github.com/textcreationpartnership/A12171>, `source/A12171.witness.xml` (sha256 `89497fe6c95628ba…`)
- witness: The 1630, 1631 (second, enlarged), 1631 (third) and 1632 (fourth) printings, EEBO microfilm on archive.org: where Sibbes's enlargements first appear, and the 1632 title page that stands for the one the 1635 film lacks: source/SOURCES.md <https://archive.org/details/bim_early-english-books-1475-1640_the-bruised-reede-and-s_sibbes-richard_1632>
- witness: The Complete Works of Richard Sibbes, ed. A. B. Grosart, vol. 1 (Edinburgh: Nichol, 1862), archive.org OCR; prints the 1635 text with the earlier readings in notes; places to look only <https://archive.org/details/completeworksofr01sibbuoft>
- files: `the-bruised-reed-v2-cover-front.png`, `the-bruised-reed-v2.1.epub`, `the-bruised-reed-v2.pdf`, `the-bruised-reed-v2-cover.pdf`, `the-bruised-reed-v2.1-reader.html`, `the-bruised-reed-v2.1-compare.html`, `the-bruised-reed-v2-cover-back.webp`, `the-bruised-reed-v2-cover-spine.webp`, `the-bruised-reed-v2-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 41,748 printed words; 87.7% as printed
- changed in form only (spelling, case, punctuation): 4,983 words (11.9%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 154 words (0.4%); 107 words added, 91 removed
- gaps in the transcription: none
- notes: 0 added by the editor, 134 printed notes left out

## The Bruised Reed and Smoking Flax (Modern English)

Sibbes's The Bruised Reed and Smoking Flax in the words and italics of the 1635 printing, the last of his lifetime and the fullest text, with his enlargements of 1631-35: our own transcription from the page images, made from the EEBO-TCP text of the first edition (1630), in modern spelling.

- folder: `books/richard-sibbes/the-bruised-reed`
- version v1: tag `richard-sibbes/the-bruised-reed/modern/v1`, signed off 2026-12-05 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v2
- sign-off note: Based on: the Classic v2 (richard-sibbes/the-bruised-reed/v2).
- files: `the-bruised-reed-v1-modern.pdf`, `the-bruised-reed-v1-cover-modern.pdf`, `the-bruised-reed-v1-cover-modern-front.png`, `the-bruised-reed-v1-modern.epub`, `the-bruised-reed-v1-modern-reader.html`, `the-bruised-reed-v1-cover-modern-back.webp`, `the-bruised-reed-v1-cover-modern-spine.webp`, `the-bruised-reed-v1-cover-modern-front.webp`

## The Glorious Feast of the Gospel

Sibbes's sermons on Isaiah 25:6-9 from the first edition (1650), in modern spelling; an earlier copy's misprints and dropped words corrected against the 1650 text, and its Greek and illegible places restored from the page images.

- folder: `books/richard-sibbes/the-glorious-feast-of-the-gospel`
- version v16.1: tag `richard-sibbes/the-glorious-feast-of-the-gospel/v16.1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 16 of this paperback
- a point version: an improved ebook after Lulu revision 16; the print PDFs are that revision's (v16, built from its tag)
- sign-off note: Print: the same as v16, page for page (Lulu revision 16).
- source: EEBO-TCP A93248: The Glorious Feast of the Gospel (London, John Rothwell, 1650) <https://github.com/textcreationpartnership/A93248>, `source/A93248.tcp.xml` (sha256 `d95173b14fc232a3…`)
- witness: Monergism's modernized text (from the SDG reprint; (c) Monergism Books 2017), a check only: source/witness-report.md <https://www.monergism.com/>
- witness: The earlier Freely Given Books copy (a Grosart-type text, 1862), corrected against 1650
- files: `the-glorious-feast-of-the-gospel-v16-cover-front.png`, `the-glorious-feast-of-the-gospel-v16.1.epub`, `the-glorious-feast-of-the-gospel-v16.pdf`, `the-glorious-feast-of-the-gospel-v16-cover.pdf`, `the-glorious-feast-of-the-gospel-v16.1-reader.html`, `the-glorious-feast-of-the-gospel-v16.1-compare.html`, `the-glorious-feast-of-the-gospel-v16-cover-back.webp`, `the-glorious-feast-of-the-gospel-v16-cover-spine.webp`, `the-glorious-feast-of-the-gospel-v16-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 56,190 printed words; 74.4% as printed
- changed in form only (spelling, case, punctuation): 13,235 words (23.6%)
- grammar modernized (hath -> has, thou -> you): 50 words (0.1%)
- changed in wording (emendations): 1,121 words (2.0%); 822 words added, 356 removed
- gaps in the transcription: 12, 12 restored, 0 left open
- notes: 0 added by the editor, 385 printed notes left out

## The Glorious Feast of the Gospel (Modern English)

Sibbes's sermons on Isaiah 25:6-9 from the first edition (1650), in modern spelling; an earlier copy's misprints and dropped words corrected against the 1650 text, and its Greek and illegible places restored from the page images.

- folder: `books/richard-sibbes/the-glorious-feast-of-the-gospel`
- version v1: tag `richard-sibbes/the-glorious-feast-of-the-gospel/modern/v1`, signed off 2026-11-22 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v16
- sign-off note: Based on: the Classic v16 (richard-sibbes/the-glorious-feast-of-the-gospel/v16).
- files: `the-glorious-feast-of-the-gospel-v1-modern.pdf`, `the-glorious-feast-of-the-gospel-v1-cover-modern.pdf`, `the-glorious-feast-of-the-gospel-v1-cover-modern-front.png`, `the-glorious-feast-of-the-gospel-v1-modern.epub`, `the-glorious-feast-of-the-gospel-v1-modern-reader.html`, `the-glorious-feast-of-the-gospel-v1-cover-modern-back.webp`, `the-glorious-feast-of-the-gospel-v1-cover-modern-spine.webp`, `the-glorious-feast-of-the-gospel-v1-cover-modern-front.webp`

## Letters

Samuel Rutherford's Letters, all 365 in Andrew Bonar's order by date: Parts I and II from the EEBO-TCP transcription of Joshua Redivivus (1664), Part III from our own transcription of the 1675 edition, and the fourteen letters first printed by Bonar from his 1863 edition; in modern spelling.

- folder: `books/samuel-rutherford/letters`
- version v1: tag `samuel-rutherford/letters/v1`, signed off 2026-12-22 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of this paperback
- source: EEBO-TCP A57970: Joshua Redivivus, or Mr Rutherfoord's Letters (Rotterdam?, 1664; Wing R2381), Parts I and II <https://github.com/textcreationpartnership/A57970>, `source/A57970.tcp.xml` (sha256 `e50c2db06405b49b…`)
- source: The supplement: the TCP's keying slips corrected to the 1664 page images, and the two other transcriptions added after the 1664 text (<add src>); the TCP file untouched, its illegible places read in source/gaps.py <https://archive.org/details/bim_early-english-books-1641-1700_joshua-redivivus_rutherford-samuel_1664>, `source/A57970.supplied.xml` (sha256 `983cedeb9d3a4bc9…`)
- source: Our transcription of the Third Part of Mr Rutherfoord's Letters, the third edition (1675), 68 letters: three local OCRs (Kraken, PaddleOCR, PaddleOCR-VL) collated word by word, the disagreements read on the page images (README.md) <https://archive.org/details/bim_early-english-books-1641-1700_rutherfoords-letters-_rutherford-samuel-r_1675>, `source/R1675-part3.xml` (sha256 `ee1f628dc7f4dc18…`)
- source: The fourteen letters first printed after 1675, from Andrew A. Bonar's first edition (Edinburgh, 1863, vol. II): the Project Gutenberg text of his 1891 edition, checked word by word against the 1863 page images' OCR and set to the 1863 readings <https://archive.org/details/letsamuelr02ruth>, `source/B1863-later.xml` (sha256 `53ef0b6e50977fc1…`)
- witness: The 1664 printing, page images: local OCR (Kraken, PaddleOCR, PaddleOCR-VL); every gap of the TCP read on the page <https://archive.org/details/bim_early-english-books-1641-1700_joshua-redivivus_rutherford-samuel_1664>
- witness: Bonar's edition of 1891 (Project Gutenberg 42557): the order and numbers of the letters, and the check of doubtful Part III readings <https://www.gutenberg.org/ebooks/42557>
- witness: Bonar's first edition (Edinburgh, 1863), vol. I <https://archive.org/details/letsamr01ruth>
- files: `letters-v1-cover-front.png`, `letters-v1-cover-vol-1.pdf`, `letters-v1-cover-vol-2.pdf`, `letters-v1-vol-1.pdf`, `letters-v1-vol-2.pdf`, `letters-v1.epub`, `letters-v1-reader.html`, `letters-v1-compare.html`, `letters-v1-cover-vol-1-back.webp`, `letters-v1-cover-vol-1-spine.webp`, `letters-v1-cover-vol-1-front.webp`, `letters-v1-cover-vol-2-back.webp`, `letters-v1-cover-vol-2-spine.webp`, `letters-v1-cover-vol-2-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 285,690 printed words; 94.9% as printed
- changed in form only (spelling, case, punctuation): 12,238 words (4.3%)
- grammar modernized (hath -> has, thou -> you): 84 words (0.0%)
- changed in wording (emendations): 2,284 words (0.8%); 495 words added, 804 removed
- gaps in the transcription: 1076, 1076 restored, 0 left open
- notes: 366 added by the editor, 0 printed notes left out

## Letters

Samuel Rutherford's Letters, all 365 in Andrew Bonar's order by date: Parts I and II from the EEBO-TCP transcription of Joshua Redivivus (1664), Part III from our own transcription of the 1675 edition, and the fourteen letters first printed by Bonar from his 1863 edition; in modern spelling.

- folder: `books/samuel-rutherford/letters`
- version v1: tag `samuel-rutherford/letters/modern/v1`, signed off 2026-12-22 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (samuel-rutherford/letters/v1).
- files: `letters-v1-cover-modern-front.png`, `letters-v1-cover-vol-1-modern.pdf`, `letters-v1-cover-vol-2-modern.pdf`, `letters-v1-modern.epub`, `letters-v1-vol-1-modern.pdf`, `letters-v1-vol-2-modern.pdf`, `letters-v1-modern-reader.html`, `letters-v1-cover-vol-1-modern-back.webp`, `letters-v1-cover-vol-1-modern-spine.webp`, `letters-v1-cover-vol-1-modern-front.webp`, `letters-v1-cover-vol-2-modern-back.webp`, `letters-v1-cover-vol-2-modern-spine.webp`, `letters-v1-cover-vol-2-modern-front.webp`

## Lex, Rex

Samuel Rutherford's Lex, Rex (London, 1644), forty-four Questions on the power of kings and the rights of the people; in modern spelling from the EEBO-TCP transcription of the 1644 printing (Thomason copy), checked against page images of the Oxford copy and the 1843 Edinburgh reprint, with the Oxford copy's fuller errata list applied.

- folder: `books/samuel-rutherford/lex-rex`
- version v2: tag `samuel-rutherford/lex-rex/v2`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 2 of this paperback
- source: EEBO-TCP A57975: Lex, Rex (London, John Field, 7 October 1644; Wing R2386; Thomason copy) <https://github.com/textcreationpartnership/A57975>, `source/A57975.tcp.xml` (sha256 `9958a32bcd6f0628…`)
- source: The transcription's keying slips corrected to the 1644 page (135 places), each read on the page images (the TCP file untouched; the illegible places are read in source/gaps.py) <https://archive.org/details/lexrexlawandpri00maxwgoog>, `source/A57975.supplied.xml` (sha256 `a245f80a1488f9ba…`)
- witness: The 1644 printing, the Oxford copy (Google scan, archive.org): local OCR (Kraken and Tesseract) collated with the TCP; it lacks about 26 pages, which the Bodleian copy below supplies <https://archive.org/details/lexrexlawandpri00maxwgoog>
- witness: The 1644 printing, the same Oxford copy in the Bodleian's complete scan (the second issue, with the 18-line errata): the missing pages and the gaps on them read here; its leaf pp. 154-155 and 376-377 is missing in every scan found, so those pages rest on the TCP and the 1843 reprint <https://purl.ox.ac.uk/uuid/1b7f8381616947fd937cb918792e19d0>
- witness: Lex, Rex, or The Law and the Prince (Edinburgh, 1843 reprint): a third witness for the collation, the gaps and the two missing leaves <https://archive.org/details/lexrexorlawprinc00ruth>
- files: `lex-rex-v2-cover-front.png`, `lex-rex-v2-cover.pdf`, `lex-rex-v2.epub`, `lex-rex-v2.pdf`, `lex-rex-v2-reader.html`, `lex-rex-v2-compare.html`, `lex-rex-v2-cover-back.webp`, `lex-rex-v2-cover-spine.webp`, `lex-rex-v2-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 218,416 printed words; 86.9% as printed
- changed in form only (spelling, case, punctuation): 27,641 words (12.7%)
- grammar modernized (hath -> has, thou -> you): 59 words (0.0%)
- changed in wording (emendations): 816 words (0.4%); 148 words added, 402 removed
- gaps in the transcription: 1156, 1156 restored, 0 left open
- notes: 0 added by the editor, 2 printed notes left out

## Lex, Rex (Modern English)

Samuel Rutherford's Lex, Rex (London, 1644), forty-four Questions on the power of kings and the rights of the people; in modern spelling from the EEBO-TCP transcription of the 1644 printing (Thomason copy), checked against page images of the Oxford copy and the 1843 Edinburgh reprint, with the Oxford copy's fuller errata list applied.

- folder: `books/samuel-rutherford/lex-rex`
- version v2: tag `samuel-rutherford/lex-rex/modern/v2`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 2 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v2
- sign-off note: Based on: the Classic v2 (samuel-rutherford/lex-rex/v2).
- files: `lex-rex-v2-cover-modern-front.png`, `lex-rex-v2-cover-modern.pdf`, `lex-rex-v2-modern.epub`, `lex-rex-v2-modern.pdf`, `lex-rex-v2-modern-reader.html`, `lex-rex-v2-cover-modern-back.webp`, `lex-rex-v2-cover-modern-spine.webp`, `lex-rex-v2-cover-modern-front.webp`

## The Apology and Other Writings

Tertullian's Apology, his defense of the Christians before the governors of the Roman empire (197), with The Testimony of the Soul and To Scapula, and our own English translation: the Latin of the critical editions (1919, 1890, 1853), typed from the printed page, and a new translation into modern English checked against it, with notes.

- folder: `books/tertullian/the-apology`
- version v1: tag `tertullian/the-apology/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of the Apologeticum, ed. J.-P. Waltzing (1919), De testimonio animae, ed. A. Reifferscheid and G. Wissowa (CSEL 20, 1890), and Ad Scapulam, ed. F. Oehler (1853). Method and list: source/SOURCES.md <https://archive.org/details/waltzingtertullienapologe>, `source/apologeticum-1919.thml.xml` (sha256 `ec27d4499ba6901b…`)
- witness: Rauschen, Florilegium patristicum 6 (Bonn, 1912), and other machine readings of the same print, compared word by word
- files: `the-apology-v1-cover-front.png`, `the-apology-v1-cover.pdf`, `the-apology-v1.epub`, `the-apology-v1.pdf`, `the-apology-v1-reader.html`, `the-apology-v1-compare.html`, `the-apology-v1-parallel.html`, `the-apology-v1-cover-back.webp`, `the-apology-v1-cover-spine.webp`, `the-apology-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 24,042 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## The Apology and Other Writings (Modern English)

Our English translation of Tertullian's Apology, The Testimony of the Soul and To Scapula, made from the Latin of the critical editions (1919, 1890, 1853) and checked against it paragraph by paragraph, with notes.

- folder: `books/tertullian/the-apology`
- version v1: tag `tertullian/the-apology/modern/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (tertullian/the-apology/v1).
- files: `the-apology-v1-cover-modern-front.png`, `the-apology-v1-cover-modern.pdf`, `the-apology-v1-modern.epub`, `the-apology-v1-modern.pdf`, `the-apology-v1-modern-reader.html`, `the-apology-v1-cover-modern-back.webp`, `the-apology-v1-cover-modern-spine.webp`, `the-apology-v1-cover-modern-front.webp`

## The Crook in the Lot

Boston's The Crook in the Lot in full, from Samuel M'Millan's edition of his Whole Works (1848), transcribed for this edition from two scans and checked against the page images; M'Millan's few misprints corrected, the 1811 printing agreeing.

- folder: `books/thomas-boston/the-crook-in-the-lot`
- version v3: tag `thomas-boston/the-crook-in-the-lot/v3`, signed off 2026-11-27 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 3 of this paperback
- source: Our transcription of The Whole Works of Thomas Boston, ed. Samuel M'Millan, vol. 3 (Aberdeen, 1848), pp. 495-590, as ThML: how it was made in source/SOURCES.md <https://archive.org/details/wholeworksoflate03bost>, `source/crook.thml.xml` (sha256 `570af79869826424…`)
- source: CCEL ThML: Thomas Boston, The Crook in the Lot, a modernized revision (Institute of Practical Bible Education etext, 2000), untouched; a witness only, used as a hint in the OCR correction <https://www.ccel.org/ccel/b/boston/crook.xml>, `source/crook.ccel.witness.xml` (sha256 `64cc81b01e511b78…`)
- witness: M'Millan's 1848 volume, the University of Michigan scan: its OCR the second reading in the transcription (source/SOURCES.md) <https://archive.org/details/wholeworkslater06bostgoog>
- witness: The Crook in the Lot, Philadelphia 1811, archive.org scan: M'Millan's misprints corrected where it agrees (source/proofread-report.md) <https://archive.org/details/crookinlotorsove01bost>
- witness: The Crook in the Lot, 1782 and London 1791 printings, archive.org scans, consulted in the transcription; no scan of the 1737 first edition was found <https://archive.org/details/bim_eighteenth-century_crook-in-the-lot-or-the_boston-thomas_1782>
- files: `the-crook-in-the-lot-v3.pdf`, `the-crook-in-the-lot-v3-cover.pdf`, `the-crook-in-the-lot-v3-cover-front.png`, `the-crook-in-the-lot-v3.epub`, `the-crook-in-the-lot-v3-reader.html`, `the-crook-in-the-lot-v3-compare.html`, `the-crook-in-the-lot-v3-cover-back.webp`, `the-crook-in-the-lot-v3-cover-spine.webp`, `the-crook-in-the-lot-v3-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 47,445 printed words; 97.4% as printed
- changed in form only (spelling, case, punctuation): 1,181 words (2.5%)
- grammar modernized (hath -> has, thou -> you): 1 words (0.0%)
- changed in wording (emendations): 65 words (0.1%); 11 words added, 11 removed
- gaps in the transcription: none

## The Crook in the Lot (Modern English)

Boston's The Crook in the Lot in full, from Samuel M'Millan's edition of his Whole Works (1848), transcribed for this edition from two scans and checked against the page images; M'Millan's few misprints corrected, the 1811 printing agreeing.

- folder: `books/thomas-boston/the-crook-in-the-lot`
- version v2: tag `thomas-boston/the-crook-in-the-lot/modern/v2`, signed off 2026-11-27 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 2 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v2
- sign-off note: Based on: the Classic v2 (thomas-boston/the-crook-in-the-lot/v2).
- files: `the-crook-in-the-lot-v2-modern.pdf`, `the-crook-in-the-lot-v2-cover-modern.pdf`, `the-crook-in-the-lot-v2-cover-modern-front.png`, `the-crook-in-the-lot-v2-modern.epub`, `the-crook-in-the-lot-v2-modern-reader.html`, `the-crook-in-the-lot-v2-cover-modern-back.webp`, `the-crook-in-the-lot-v2-cover-modern-spine.webp`, `the-crook-in-the-lot-v2-cover-modern-front.webp`

## Precious Remedies Against Satan’s Devices

Brooks's Precious Remedies Against Satan's Devices from the second edition (1653, corrected and enlarged), lightly modernized, its lost Greek and Hebrew restored from the 1652 and 1658 printings and the text proofread twice against Grosart's edition (1866).

- folder: `books/thomas-brooks/precious-remedies-against-satans-devices`
- version v3.1: tag `thomas-brooks/precious-remedies-against-satans-devices/v3.1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 3 of this paperback
- a point version: an improved ebook after Lulu revision 3; the print PDFs are that revision's (v3, built from its tag)
- sign-off note: Print: the same as v3, page for page (Lulu revision 3).
- source: EEBO-TCP A77614: Precious Remedies against Satans Devices (London, M. Simmons for John Hancock, 1653), the second edition <https://github.com/textcreationpartnership/A77614>, `source/A77614.tcp.xml` (sha256 `0d7babe825595733…`)
- witness: The Complete Works of Thomas Brooks, ed. A. B. Grosart (1866), vol. 1, archive.org scan and OCR: source/proofread-report.md <https://archive.org/details/completeworksoft01broouoft>
- witness: Precious Remedies (1652), the first edition, archive.org scan of the EEBO microfilm: the Greek and Hebrew the TCP left out, source/gap_fixes.py <https://archive.org/details/bim_early-english-books-1641-1700_precious-remedies_brookes-thomas_1652>
- witness: Precious Remedies (1658), archive.org scan of the EEBO microfilm: gaps, source/gap_fixes.py <https://archive.org/details/bim_early-english-books-1641-1700_precious-remedies-_brookes-thomas_1658>
- witness: Monergism's keyed text of Grosart's edition, compared only
- files: `precious-remedies-against-satans-devices-v3-cover-front.png`, `precious-remedies-against-satans-devices-v3.1.epub`, `precious-remedies-against-satans-devices-v3.pdf`, `precious-remedies-against-satans-devices-v3-cover.pdf`, `precious-remedies-against-satans-devices-v3.1-reader.html`, `precious-remedies-against-satans-devices-v3.1-compare.html`, `precious-remedies-against-satans-devices-v3-cover-back.webp`, `precious-remedies-against-satans-devices-v3-cover-spine.webp`, `precious-remedies-against-satans-devices-v3-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 102,836 printed words; 76.5% as printed
- changed in form only (spelling, case, punctuation): 23,459 words (22.8%)
- grammar modernized (hath -> has, thou -> you): 23 words (0.0%)
- changed in wording (emendations): 693 words (0.7%); 336 words added, 456 removed
- gaps in the transcription: 438, 438 restored, 0 left open
- notes: 0 added by the editor, 222 printed notes left out

## Precious Remedies Against Satan’s Devices (Modern English)

Brooks's Precious Remedies Against Satan's Devices from the second edition (1653, corrected and enlarged), lightly modernized, its lost Greek and Hebrew restored from the 1652 and 1658 printings and the text proofread twice against Grosart's edition (1866).

- folder: `books/thomas-brooks/precious-remedies-against-satans-devices`
- version v2: tag `thomas-brooks/precious-remedies-against-satans-devices/modern/v2`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 2 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v3
- sign-off note: Based on: the Classic v3 (thomas-brooks/precious-remedies-against-satans-devices/v3).
- files: `precious-remedies-against-satans-devices-v2-cover-modern-front.png`, `precious-remedies-against-satans-devices-v2-cover-modern.pdf`, `precious-remedies-against-satans-devices-v2-modern.epub`, `precious-remedies-against-satans-devices-v2-modern.pdf`, `precious-remedies-against-satans-devices-v2-modern-reader.html`, `precious-remedies-against-satans-devices-v2-cover-modern-back.webp`, `precious-remedies-against-satans-devices-v2-cover-modern-spine.webp`, `precious-remedies-against-satans-devices-v2-cover-modern-front.webp`

## The Secret Key of Heaven

Brooks's The Privie Key of Heaven (1665) in modern spelling, from an earlier copy corrected against the 1665 printing; its dropped clauses, Latin, Greek and Hebrew restored from the page images.

- folder: `books/thomas-brooks/the-secret-key-of-heaven`
- version v9.1: tag `thomas-brooks/the-secret-key-of-heaven/v9.1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 9 of this paperback
- a point version: an improved ebook after Lulu revision 9; the print PDFs are that revision's (v9, built from its tag)
- sign-off note: Print: the same as v9, page for page (Lulu revision 9).
- source: EEBO-TCP A29703: The Privie Key of Heaven (London, John Hancock, 1665) <https://github.com/textcreationpartnership/A29703>, `source/A29703.tcp.xml` (sha256 `b6742bf2f0d59f51…`)
- witness: Chapel Library's edition (Private Key to Heaven, EPUB, text in the public domain), which the earlier copy followed: source/proofread-report.md <https://www.chapellibrary.org/>
- witness: The 1665 printing's page images (archive.org), for the Greek, Hebrew and illegible places <https://archive.org/details/bim_early-english-books-1641-1700_the-privie-key-of-heaven_brookes-thomas_1665>
- witness: The earlier Freely Given Books copy (lightly modernized), folded in as the review
- files: `the-secret-key-of-heaven-v9-cover-front.png`, `the-secret-key-of-heaven-v9.1.epub`, `the-secret-key-of-heaven-v9.pdf`, `the-secret-key-of-heaven-v9-cover.pdf`, `the-secret-key-of-heaven-v9.1-reader.html`, `the-secret-key-of-heaven-v9.1-compare.html`, `the-secret-key-of-heaven-v9-cover-back.webp`, `the-secret-key-of-heaven-v9-cover-spine.webp`, `the-secret-key-of-heaven-v9-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 102,975 printed words; 75.2% as printed
- changed in form only (spelling, case, punctuation): 20,933 words (20.3%)
- grammar modernized (hath -> has, thou -> you): 74 words (0.1%)
- changed in wording (emendations): 4,569 words (4.4%); 2,521 words added, 2,027 removed
- gaps in the transcription: 72, 66 restored, 6 left open
- notes: 0 added by the editor, 403 printed notes left out

## The Secret Key of Heaven (Modern English)

Brooks's The Privie Key of Heaven (1665) in modern spelling, from an earlier copy corrected against the 1665 printing; its dropped clauses, Latin, Greek and Hebrew restored from the page images.

- folder: `books/thomas-brooks/the-secret-key-of-heaven`
- version v1: tag `thomas-brooks/the-secret-key-of-heaven/modern/v1`, signed off 2026-11-22 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v9
- sign-off note: Based on: the Classic v9 (thomas-brooks/the-secret-key-of-heaven/v9).
- files: `the-secret-key-of-heaven-v1-modern.pdf`, `the-secret-key-of-heaven-v1-cover-modern.pdf`, `the-secret-key-of-heaven-v1-cover-modern-front.png`, `the-secret-key-of-heaven-v1-modern.epub`, `the-secret-key-of-heaven-v1-modern-reader.html`, `the-secret-key-of-heaven-v1-cover-modern-back.webp`, `the-secret-key-of-heaven-v1-cover-modern-spine.webp`, `the-secret-key-of-heaven-v1-cover-modern-front.webp`

## The Surest and Safest Way of Thriving

Thomas Gouge's The Surest and Safest Way of Thriving (1673), on giving to the poor and to ministers, in modern spelling from the EEBO-TCP transcription of the first edition; its Greek restored from the 1676 printing.

- folder: `books/thomas-gouge/the-surest-way-of-thriving`
- version v2.1: tag `thomas-gouge/the-surest-way-of-thriving/v2.1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 2 of this paperback
- a point version: an improved ebook after Lulu revision 2; the print PDFs are that revision's (v2, built from its tag)
- sign-off note: Print: changed since v2 (the-surest-way-of-thriving.pdf: 1 page(s) differ: 70); not a Lulu revision.
- source: EEBO-TCP A41657: The Surest & Safest Way of Thriving, or, A Conviction of That Grand Mistake in Many, That What Is Given to the Poor Is a Loss to Their Estate (London, for William Rawlins, 1673) <https://github.com/textcreationpartnership/A41657>, `source/A41657.tcp.xml` (sha256 `8e82bc0f604502a0…`)
- witness: The 1676 printing (London, Nevil Simmons), archive.org scan: the Greek the TCP left out, the stops it could not read, and the print's numbering, read on its page images; local OCR collated with the TCP <https://archive.org/details/bim_early-english-books-1641-1700_the-surest-safest-way-_gouge-thomas_1676>
- files: `the-surest-way-of-thriving-v2-cover-front.png`, `the-surest-way-of-thriving-v2.1.epub`, `the-surest-way-of-thriving-v2.pdf`, `the-surest-way-of-thriving-v2-cover.pdf`, `the-surest-way-of-thriving-v2.1-reader.html`, `the-surest-way-of-thriving-v2.1-compare.html`, `the-surest-way-of-thriving-v2-cover-back.webp`, `the-surest-way-of-thriving-v2-cover-spine.webp`, `the-surest-way-of-thriving-v2-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 30,283 printed words; 93.1% as printed
- changed in form only (spelling, case, punctuation): 1,888 words (6.2%)
- grammar modernized (hath -> has, thou -> you): 9 words (0.0%)
- changed in wording (emendations): 180 words (0.6%); 20 words added, 81 removed
- gaps in the transcription: 23, 23 restored, 0 left open
- notes: 1 added by the editor, 0 printed notes left out

## The Surest and Safest Way of Thriving (Modern English)

Thomas Gouge's The Surest and Safest Way of Thriving (1673), on giving to the poor and to ministers, in modern spelling from the EEBO-TCP transcription of the first edition; its Greek restored from the 1676 printing.

- folder: `books/thomas-gouge/the-surest-way-of-thriving`
- version v2: tag `thomas-gouge/the-surest-way-of-thriving/modern/v2`, signed off 2026-11-22 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 2 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v2
- sign-off note: Based on: the Classic v2 (thomas-gouge/the-surest-way-of-thriving/v2).
- files: `the-surest-way-of-thriving-v2-modern.pdf`, `the-surest-way-of-thriving-v2-cover-modern.pdf`, `the-surest-way-of-thriving-v2-cover-modern-front.png`, `the-surest-way-of-thriving-v2-modern.epub`, `the-surest-way-of-thriving-v2-modern-reader.html`, `the-surest-way-of-thriving-v2-cover-modern-back.webp`, `the-surest-way-of-thriving-v2-cover-modern-spine.webp`, `the-surest-way-of-thriving-v2-cover-modern-front.webp`

## The Young Man's Guide

Thomas Gouge's The Young Man's Guide (1676), counsel to young men on Ecclesiastes 12:1, in modern spelling from the EEBO-TCP transcription of the 1676 printing; its gaps and Greek read from that printing's page images.

- folder: `books/thomas-gouge/the-young-mans-guide`
- version v1: tag `thomas-gouge/the-young-mans-guide/v1`, signed off 2026-12-12 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of this paperback
- source: EEBO-TCP A41668: The Young Man's Guide through the Wilderness of This World to the Heavenly Canaan (London: by S. and B. G. for Nevil Simmons, 1676) <https://github.com/textcreationpartnership/A41668>, `source/A41668.tcp.xml` (sha256 `a5dac550643f6c90…`)
- source: Supplement: words the TCP misread, corrected to the 1676 print as read on its page images, `source/A41668.supplied.xml` (sha256 `d52ba16d8320711e…`)
- witness: The 1676 printing, archive.org scan: the gaps and the Greek the TCP left out, read on its page images <https://archive.org/details/bim_early-english-books-1641-1700_the-young-mans-guide-th_gouge-thomas_1676>
- witness: The 1680 printing (London: for Edward Thomas and others), the last in Gouge's lifetime, archive.org scan: the 1676 text unrevised; a page-image witness <https://archive.org/details/bim_early-english-books-1641-1700_the-young-mans-guide-th_gouge-thomas_1680>
- witness: The 1670 and 1672 printings (London: for P. Parker; for Robert Boulter), archive.org scans: the text before Gouge enlarged chapters 2 and 5 (and a short six-part form) <https://archive.org/details/bim_early-english-books-1641-1700_the-young-mans-guide-_gouge-thomas_1670>
- files: `the-young-mans-guide-v1-cover-front.png`, `the-young-mans-guide-v1-cover.pdf`, `the-young-mans-guide-v1.epub`, `the-young-mans-guide-v1.pdf`, `the-young-mans-guide-v1-reader.html`, `the-young-mans-guide-v1-compare.html`, `the-young-mans-guide-v1-cover-back.webp`, `the-young-mans-guide-v1-cover-spine.webp`, `the-young-mans-guide-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 61,952 printed words; 94.8% as printed
- changed in form only (spelling, case, punctuation): 2,948 words (4.8%)
- grammar modernized (hath -> has, thou -> you): 16 words (0.0%)
- changed in wording (emendations): 251 words (0.4%); 17 words added, 136 removed
- gaps in the transcription: 94, 94 restored, 0 left open

## The Young Man's Guide (Modern English)

Thomas Gouge's The Young Man's Guide (1676), counsel to young men on Ecclesiastes 12:1, in modern spelling from the EEBO-TCP transcription of the 1676 printing; its gaps and Greek read from that printing's page images.

- folder: `books/thomas-gouge/the-young-mans-guide`
- version v1: tag `thomas-gouge/the-young-mans-guide/modern/v1`, signed off 2026-12-12 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (thomas-gouge/the-young-mans-guide/v1).
- files: `the-young-mans-guide-v1-cover-modern-front.png`, `the-young-mans-guide-v1-cover-modern.pdf`, `the-young-mans-guide-v1-modern.epub`, `the-young-mans-guide-v1-modern.pdf`, `the-young-mans-guide-v1-modern-reader.html`, `the-young-mans-guide-v1-cover-modern-back.webp`, `the-young-mans-guide-v1-cover-modern-spine.webp`, `the-young-mans-guide-v1-cover-modern-front.webp`

## Theses Sabbaticae

Thomas Shepard's Theses Sabbaticae (1649), the doctrine of the Sabbath in four parts (its morality, its change to the Lord's day, its beginning at evening, and its sanctification), first preached as sermons at Cambridge in New England; in modern spelling from the EEBO-TCP transcription of the 1650 London printing, checked against its page images, with the 1649 first printing deciding the 1650's misprints.

- folder: `books/thomas-shepard/theses-sabbaticae`
- version v1: tag `thomas-shepard/theses-sabbaticae/v1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of this paperback
- source: EEBO-TCP A59693: Theses Sabbaticae. Or, The Doctrine of the Sabbath (London, T. R. and E. M. for John Rothwell, 1650; Wing S3145) <https://github.com/textcreationpartnership/A59693>, `source/A59693.tcp.xml` (sha256 `d045adf7e10ec811…`)
- source: The transcription's keying slips corrected to the 1650 page, each read on the page images (the TCP file untouched) <https://archive.org/details/bim_early-english-books-1641-1700_theses-sabbatic-or-th_shepard-thomas_1650>, `source/A59693.supplied.xml` (sha256 `583ce27039f7afbe…`)
- witness: The 1650 printing, the Union Theological Seminary copy the TCP was keyed from (EEBO film): local OCR (Kraken and Tesseract) collated with the TCP, every candidate and all 497 gaps (43 of them Greek or Hebrew) read on the page images <https://archive.org/details/bim_early-english-books-1641-1700_theses-sabbatic-or-th_shepard-thomas_1650>
- witness: The 1649 first printing (London, quarto; Princeton copy, which lacks Part IV pp. 39-42), a separate setting: the Greek and Hebrew read on its clean pages, and the reading where the 1650 slips (meet, seventh, that, sanctifying, put it, Gnereb, the Hebrew word for Sabbath) <https://archive.org/details/thesessabbaticae00shep>
- witness: The Works of Thomas Shepard, vol. 3 (Boston, 1853): a cross-check for the Greek and Hebrew <https://archive.org/details/worksofthomasshe03shep>
- files: `theses-sabbaticae-v1-cover-front.png`, `theses-sabbaticae-v1-cover.pdf`, `theses-sabbaticae-v1.epub`, `theses-sabbaticae-v1.pdf`, `theses-sabbaticae-v1-reader.html`, `theses-sabbaticae-v1-compare.html`, `theses-sabbaticae-v1-cover-back.webp`, `theses-sabbaticae-v1-cover-spine.webp`, `theses-sabbaticae-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 132,290 printed words; 88.7% as printed
- changed in form only (spelling, case, punctuation): 14,064 words (10.6%)
- grammar modernized (hath -> has, thou -> you): 7 words (0.0%)
- changed in wording (emendations): 814 words (0.6%); 96 words added, 376 removed
- gaps in the transcription: 489, 489 restored, 0 left open

## Theses Sabbaticae (Modern English)

Thomas Shepard's Theses Sabbaticae (1649), the doctrine of the Sabbath in four parts (its morality, its change to the Lord's day, its beginning at evening, and its sanctification), first preached as sermons at Cambridge in New England; in modern spelling from the EEBO-TCP transcription of the 1650 London printing, checked against its page images, with the 1649 first printing deciding the 1650's misprints.

- folder: `books/thomas-shepard/theses-sabbaticae`
- version v1: tag `thomas-shepard/theses-sabbaticae/modern/v1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (thomas-shepard/theses-sabbaticae/v1).
- files: `theses-sabbaticae-v1-cover-modern-front.png`, `theses-sabbaticae-v1-cover-modern.pdf`, `theses-sabbaticae-v1-modern.epub`, `theses-sabbaticae-v1-modern.pdf`, `theses-sabbaticae-v1-modern-reader.html`, `theses-sabbaticae-v1-cover-modern-back.webp`, `theses-sabbaticae-v1-cover-modern-spine.webp`, `theses-sabbaticae-v1-cover-modern-front.webp`

## A Divine Cordial

Thomas Watson's A Divine Cordial (1663), in modern spelling from the EEBO-TCP transcription of the first edition; Greek, Hebrew and illegible letters restored, and transcription slips corrected, from the 1663 page images, with the 1678 edition where the 1663 film is lost.

- folder: `books/thomas-watson/a-divine-cordial`
- version v3: tag `thomas-watson/a-divine-cordial/v3`, signed off 2026-11-18 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 3 of this paperback
- source: EEBO-TCP A65292: A Divine Cordial, or, The Transcendent Priviledge of Those That Love God and Are Savingly Called (London, for Thomas Parkhurst, 1663) <https://github.com/textcreationpartnership/A65292>, `source/A65292.tcp.xml` (sha256 `b696a71fc48ffedf…`)
- source: Corrections to the TCP transcription from the 1663 page images ("out" for "our", "dejected", Latin misprints in the TCP, among others) <https://archive.org/details/bim_early-english-books-1641-1700_a-divine-cordial-_watson-thomas_1663>, `source/A65292.supplied.xml` (sha256 `1a83a00f4688d4a9…`)
- source: CCEL's text of A Divine Cordial, a reworded later modernization, kept as a check only <https://www.ccel.org/ccel/w/watson/cordial.xml>, `source/cordial.ccel.witness.xml` (sha256 `7b27f46b7deee948…`)
- witness: The 1663 printing, archive.org scan (the copy TCP was keyed from), local OCR (Kraken and Tesseract) collated with the TCP; gaps, Greek and Hebrew, and the proofread's questions read on its page images <https://archive.org/details/bim_early-english-books-1641-1700_a-divine-cordial-_watson-thomas_1663>
- witness: The 1678 edition, archive.org scan: letters and Greek the 1663 film lost (the Chrysostom note on p. 161) <https://archive.org/details/bim_early-english-books-1641-1700_a-divine-cordial-_watson-thomas-d-1689_1678>
- files: `a-divine-cordial-v3.pdf`, `a-divine-cordial-v3-cover.pdf`, `a-divine-cordial-v3-cover-front.png`, `a-divine-cordial-v3.epub`, `a-divine-cordial-v3-reader.html`, `a-divine-cordial-v3-compare.html`, `a-divine-cordial-v3-cover-back.webp`, `a-divine-cordial-v3-cover-spine.webp`, `a-divine-cordial-v3-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 44,881 printed words; 96.0% as printed
- changed in form only (spelling, case, punctuation): 1,538 words (3.4%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 249 words (0.6%); 14 words added, 170 removed
- gaps in the transcription: 561, 561 restored, 0 left open
- notes: 0 added by the editor, 20 printed notes left out

## A Divine Cordial (Modern English)

Thomas Watson's A Divine Cordial (1663), in modern spelling from the EEBO-TCP transcription of the first edition; Greek, Hebrew and illegible letters restored, and transcription slips corrected, from the 1663 page images, with the 1678 edition where the 1663 film is lost.

- folder: `books/thomas-watson/a-divine-cordial`
- version v2: tag `thomas-watson/a-divine-cordial/modern/v2`, signed off 2026-11-22 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 2 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v3
- sign-off note: Based on: the Classic v3 (thomas-watson/a-divine-cordial/v3).
- files: `a-divine-cordial-v2-modern.pdf`, `a-divine-cordial-v2-cover-modern.pdf`, `a-divine-cordial-v2-cover-modern-front.png`, `a-divine-cordial-v2-modern.epub`, `a-divine-cordial-v2-modern-reader.html`, `a-divine-cordial-v2-cover-modern-back.webp`, `a-divine-cordial-v2-cover-modern-spine.webp`, `a-divine-cordial-v2-cover-modern-front.webp`

## The Commonitory, with Phoebadius and Leporius

Vincent of Lérins's Commonitory, on how to tell the catholic faith from heresy, with Phoebadius of Agen's Against the Arians, the Recantation of Leporius and the African bishops' letter about him, and our own English translation: the Latin of the editions of 1915, 1845, 1846 and 1911, typed from the printed page, and a new translation into modern English checked against it, with notes.

- folder: `books/vincent-of-lerins/the-commonitory`
- version v1: tag `vincent-of-lerins/the-commonitory/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of this paperback
- source: Our transcription (CC0) of the Commonitorium, ed. R. S. Moxon (1915), Phoebadius, Contra Arianos (Migne, 1845, corrected from Durengues, 1927), Leporius, Libellus emendationis (Migne, 1846), and Augustine, Letter 219 (CSEL 57, 1911). Method and list: source/SOURCES.md <https://archive.org/details/commonitoriumofv00vinc>, `source/commonitorium-1915.thml.xml` (sha256 `d69ab86e815cff9c…`)
- witness: Other machine readings of the same print, compared word by word
- witness: Le livre de saint Phebade contre les Ariens, ed. J. Durengues (Agen, 1927), which prints the Leiden manuscript exactly <https://gallica.bnf.fr/ark:/12148/bpt6k755031>
- files: `the-commonitory-v1-cover-front.png`, `the-commonitory-v1-cover.pdf`, `the-commonitory-v1.epub`, `the-commonitory-v1.pdf`, `the-commonitory-v1-reader.html`, `the-commonitory-v1-compare.html`, `the-commonitory-v1-parallel.html`, `the-commonitory-v1-cover-back.webp`, `the-commonitory-v1-cover-spine.webp`, `the-commonitory-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 22,575 printed words; 100.0% as printed
- changed in form only (spelling, case, punctuation): 0 words (0.0%)
- grammar modernized (hath -> has, thou -> you): 0 words (0.0%)
- changed in wording (emendations): 0 words (0.0%); 0 words added, 0 removed
- gaps in the transcription: none

## The Commonitory, with Phoebadius and Leporius (Modern English)

Our English translation of Vincent of Lérins's Commonitory, Phoebadius of Agen's Against the Arians, the Recantation of Leporius and the African bishops' letter about him, made from the Latin and checked against it paragraph by paragraph, with notes.

- folder: `books/vincent-of-lerins/the-commonitory`
- version v1: tag `vincent-of-lerins/the-commonitory/modern/v1`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.16.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (vincent-of-lerins/the-commonitory/v1).
- files: `the-commonitory-v1-cover-modern-front.png`, `the-commonitory-v1-cover-modern.pdf`, `the-commonitory-v1-modern.epub`, `the-commonitory-v1-modern.pdf`, `the-commonitory-v1-modern-reader.html`, `the-commonitory-v1-cover-modern-back.webp`, `the-commonitory-v1-cover-modern-spine.webp`, `the-commonitory-v1-cover-modern-front.webp`

## Of Domestical Duties

Gouge's Of Domesticall Duties (1622), all eight treatises in four volumes, in modern spelling with his wording kept; the transcription corrected against the 1622 page images, its Greek and Hebrew restored, six missing pages supplied from a second 1622 copy, and the printer's errata applied.

- folder: `books/william-gouge/domestical-duties`
- version v4.1: tag `william-gouge/domestical-duties/v4.1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 4 of this paperback
- a point version: an improved ebook after Lulu revision 4; the print PDFs are that revision's (v4, built from its tag)
- sign-off note: Print: the same as v4, page for page (Lulu revision 4).
- source: EEBO-TCP A68107: Of Domesticall Duties, Eight Treatises (London, John Haviland for William Bladen, 1622) <https://github.com/textcreationpartnership/A68107>, `source/A68107.tcp.xml` (sha256 `d7404af2ca63812e…`)
- source: Pages 191-196 of the 1622 edition, missing from the copy the TCP transcribed, transcribed from a second 1622 copy (archive.org, n220-n225); and the places where the TCP misreads the print, corrected from the page images <https://archive.org/details/bim_early-english-books-1475-1640_of-domesticall-duties_gouge-william_1622>, `source/A68107.supplied.xml` (sha256 `e7541ceaa9342c27…`)
- witness: The 1622 page images of the copy the TCP was made from (archive.org), for the Greek and Hebrew, illegible letters and the proofread: source/proofread-report.md <https://archive.org/details/bim_early-english-books-1475-1640_of-domesticall-duties-ei_gouge-william_1622>
- witness: The second edition (1626, in The Workes of William Gouge), consulted for single readings <https://archive.org/details/bim_early-english-books-1475-1640_of-domesticall-duties-_gouge-william_1626>
- witness: The third edition (1634), consulted for single readings and the errata <https://archive.org/details/bim_early-english-books-1475-1640_of-domesticall-duties-_gouge-william_1634>
- witness: The earlier Freely Given Books edition (made with the converter before the TEI): source/migration-differences.md
- files: `domestical-duties-v4-cover-vol-1-front.png`, `domestical-duties-v4-cover-vol-2-front.png`, `domestical-duties-v4-cover-vol-3-front.png`, `domestical-duties-v4-cover-vol-4-front.png`, `domestical-duties-v4.1-vol-1.epub`, `domestical-duties-v4.1-vol-2.epub`, `domestical-duties-v4.1-vol-3.epub`, `domestical-duties-v4.1-vol-4.epub`, `domestical-duties-v4-vol-1.pdf`, `domestical-duties-v4-vol-2.pdf`, `domestical-duties-v4-vol-3.pdf`, `domestical-duties-v4-vol-4.pdf`, `domestical-duties-v4-cover-vol-1.pdf`, `domestical-duties-v4-cover-vol-2.pdf`, `domestical-duties-v4-cover-vol-3.pdf`, `domestical-duties-v4-cover-vol-4.pdf`, `domestical-duties-v4.1-vol-1-reader.html`, `domestical-duties-v4.1-vol-1-compare.html`, `domestical-duties-v4.1-vol-2-reader.html`, `domestical-duties-v4.1-vol-2-compare.html`, `domestical-duties-v4.1-vol-3-reader.html`, `domestical-duties-v4.1-vol-3-compare.html`, `domestical-duties-v4.1-vol-4-reader.html`, `domestical-duties-v4.1-vol-4-compare.html`, `domestical-duties-v4-cover-vol-1-back.webp`, `domestical-duties-v4-cover-vol-1-spine.webp`, `domestical-duties-v4-cover-vol-1-front.webp`, `domestical-duties-v4-cover-vol-2-back.webp`, `domestical-duties-v4-cover-vol-2-spine.webp`, `domestical-duties-v4-cover-vol-2-front.webp`, `domestical-duties-v4-cover-vol-3-back.webp`, `domestical-duties-v4-cover-vol-3-spine.webp`, `domestical-duties-v4-cover-vol-3-front.webp`, `domestical-duties-v4-cover-vol-4-back.webp`, `domestical-duties-v4-cover-vol-4-spine.webp`, `domestical-duties-v4-cover-vol-4-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 290,438 printed words; 74.2% as printed
- changed in form only (spelling, case, punctuation): 73,654 words (25.4%)
- grammar modernized (hath -> has, thou -> you): 155 words (0.1%)
- changed in wording (emendations): 1,256 words (0.4%); 476 words added, 884 removed
- gaps in the transcription: 717, 717 restored, 0 left open
- notes: 8 added by the editor, 6 printed notes left out

## Of Domestical Duties (Modern English)

Gouge's Of Domesticall Duties (1622), all eight treatises in four volumes, in modern spelling with his wording kept; the transcription corrected against the 1622 page images, its Greek and Hebrew restored, six missing pages supplied from a second 1622 copy, and the printer's errata applied.

- folder: `books/william-gouge/domestical-duties`
- version v1: tag `william-gouge/domestical-duties/modern/v1`, signed off 2026-11-22 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v4
- sign-off note: Based on: the Classic v4 (william-gouge/domestical-duties/v4).
- files: `domestical-duties-v1-vol-1-modern.pdf`, `domestical-duties-v1-vol-2-modern.pdf`, `domestical-duties-v1-vol-3-modern.pdf`, `domestical-duties-v1-vol-4-modern.pdf`, `domestical-duties-v1-cover-vol-1-modern.pdf`, `domestical-duties-v1-cover-vol-2-modern.pdf`, `domestical-duties-v1-cover-vol-3-modern.pdf`, `domestical-duties-v1-cover-vol-4-modern.pdf`, `domestical-duties-v1-cover-vol-1-modern-front.png`, `domestical-duties-v1-vol-1-modern.epub`, `domestical-duties-v1-cover-vol-2-modern-front.png`, `domestical-duties-v1-vol-2-modern.epub`, `domestical-duties-v1-cover-vol-3-modern-front.png`, `domestical-duties-v1-vol-3-modern.epub`, `domestical-duties-v1-cover-vol-4-modern-front.png`, `domestical-duties-v1-vol-4-modern.epub`, `domestical-duties-v1-vol-1-modern-reader.html`, `domestical-duties-v1-vol-2-modern-reader.html`, `domestical-duties-v1-vol-3-modern-reader.html`, `domestical-duties-v1-vol-4-modern-reader.html`, `domestical-duties-v1-cover-vol-1-modern-back.webp`, `domestical-duties-v1-cover-vol-1-modern-spine.webp`, `domestical-duties-v1-cover-vol-1-modern-front.webp`, `domestical-duties-v1-cover-vol-2-modern-back.webp`, `domestical-duties-v1-cover-vol-2-modern-spine.webp`, `domestical-duties-v1-cover-vol-2-modern-front.webp`, `domestical-duties-v1-cover-vol-3-modern-back.webp`, `domestical-duties-v1-cover-vol-3-modern-spine.webp`, `domestical-duties-v1-cover-vol-3-modern-front.webp`, `domestical-duties-v1-cover-vol-4-modern-back.webp`, `domestical-duties-v1-cover-vol-4-modern-spine.webp`, `domestical-duties-v1-cover-vol-4-modern-front.webp`

## The Sabbath’s Sanctification

William Gouge's The Sabbath's Sanctification (1641), a catechism of 83 questions on the morality of the Sabbath, the duties of the Lord's day, its proofs, the aberrations about it and the motives to keep it, in modern spelling from the EEBO-TCP transcription of the 1641 printing, checked against its page images.

- folder: `books/william-gouge/the-sabbaths-sanctification`
- version v1: tag `william-gouge/the-sabbaths-sanctification/v1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of this paperback
- source: EEBO-TCP A41671: The Sabbaths Sanctification (London, G. M. for Joshua Kirton and Thomas Warren, 1641; Wing G1395) <https://github.com/textcreationpartnership/A41671>, `source/A41671.tcp.xml` (sha256 `63c43917ef1847f3…`)
- source: The transcription's keying slips corrected to the 1641 page, each read on the page images (the TCP file untouched) <https://archive.org/details/bim_early-english-books-1641-1700_the-sabbaths-sanctificat_gouge-william_1641>, `source/A41671.supplied.xml` (sha256 `bc319b7c5513db2f…`)
- witness: The 1641 printing, the Union Theological Seminary copy the TCP was keyed from, on archive.org filmed twice: local OCR (Kraken and Tesseract) of both filmings collated with the TCP, and the numbering, gaps and doubtful words read on the page images <https://archive.org/details/bim_early-english-books-1641-1700_the-sabbaths-sanctificat_gouge-william_1641>
- files: `the-sabbaths-sanctification-v1-cover-front.png`, `the-sabbaths-sanctification-v1-cover.pdf`, `the-sabbaths-sanctification-v1.epub`, `the-sabbaths-sanctification-v1.pdf`, `the-sabbaths-sanctification-v1-reader.html`, `the-sabbaths-sanctification-v1-compare.html`, `the-sabbaths-sanctification-v1-cover-back.webp`, `the-sabbaths-sanctification-v1-cover-spine.webp`, `the-sabbaths-sanctification-v1-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 12,797 printed words; 77.4% as printed
- changed in form only (spelling, case, punctuation): 2,776 words (21.7%)
- grammar modernized (hath -> has, thou -> you): 1 words (0.0%)
- changed in wording (emendations): 121 words (0.9%); 10 words added, 51 removed
- gaps in the transcription: 1, 1 restored, 0 left open

## The Sabbath’s Sanctification (Modern English)

William Gouge's The Sabbath's Sanctification (1641), a catechism of 83 questions on the morality of the Sabbath, the duties of the Lord's day, its proofs, the aberrations about it and the motives to keep it, in modern spelling from the EEBO-TCP transcription of the 1641 printing, checked against its page images.

- folder: `books/william-gouge/the-sabbaths-sanctification`
- version v1: tag `william-gouge/the-sabbaths-sanctification/modern/v1`, signed off 2026-12-11 by Courtney
- template: fgbooks 0.15.0
- print: Lulu revision 1 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v1
- sign-off note: Based on: the Classic v1 (william-gouge/the-sabbaths-sanctification/v1).
- files: `the-sabbaths-sanctification-v1-cover-modern-front.png`, `the-sabbaths-sanctification-v1-cover-modern.pdf`, `the-sabbaths-sanctification-v1-modern.epub`, `the-sabbaths-sanctification-v1-modern.pdf`, `the-sabbaths-sanctification-v1-modern-reader.html`, `the-sabbaths-sanctification-v1-cover-modern-back.webp`, `the-sabbaths-sanctification-v1-cover-modern-spine.webp`, `the-sabbaths-sanctification-v1-cover-modern-front.webp`

## Christian Economy

Perkins's Christian Oeconomie (1609), translated from the Latin by Thomas Pickering, in modern spelling from the EEBO-TCP transcription; footnotes kept in the original spelling; readings corrected and words the transcription left out restored from the 1609 page images.

- folder: `books/william-perkins/christian-economy`
- version v5: tag `william-perkins/christian-economy/v5`, signed off 2026-11-22 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 5 of this paperback
- source: EEBO-TCP A09377: Christian Oeconomie, or, A Short Survey of the Right Manner of Erecting and Ordering a Family (London, Felix Kyngston for Edmund Weaver, 1609), translated by Thomas Pickering <https://github.com/textcreationpartnership/A09377>, `source/A09377.tcp.xml` (sha256 `83d0f693c303aed4…`)
- source: Corrections to the TCP transcription from the 1609 page images: "Lombard," and "though" restored where it left them out; "or", "continencie", "his", "then", "the" and "bought" where it misread them <https://archive.org/details/bim_early-english-books-1475-1640_christian-oeconomie-or-_perkins-william_1609_0>, `source/A09377.supplied.xml` (sha256 `a43617693cab8cfe…`)
- witness: The 1609 printing, archive.org scan (the copy TCP was keyed from), local OCR (GLM-OCR and Tesseract) in source/ocr/: two readings corrected ("his wife", "he forbiddeth"); the page images also settled the proofread's questions (source/proofread-report.md) <https://archive.org/details/bim_early-english-books-1475-1640_christian-oeconomie-or-_perkins-william_1609_0>
- files: `christian-economy-v5.pdf`, `christian-economy-v5-cover.pdf`, `christian-economy-v5-cover-front.png`, `christian-economy-v5.epub`, `christian-economy-v5-reader.html`, `christian-economy-v5-compare.html`, `christian-economy-v5-cover-back.webp`, `christian-economy-v5-cover-spine.webp`, `christian-economy-v5-cover-front.webp`

Fidelity to the source (counted from the TEI's record of every decision; ./fgb coverage):

- 35,568 printed words; 82.9% as printed
- changed in form only (spelling, case, punctuation): 5,951 words (16.7%)
- grammar modernized (hath -> has, thou -> you): 10 words (0.0%)
- changed in wording (emendations): 113 words (0.3%); 49 words added, 48 removed
- gaps in the transcription: 39, 39 restored, 0 left open
- notes: 0 added by the editor, 1 printed notes left out

## Christian Economy (Modern English)

Perkins's Christian Oeconomie (1609), translated from the Latin by Thomas Pickering, in modern spelling from the EEBO-TCP transcription; footnotes kept in the original spelling; readings corrected and words the transcription left out restored from the 1609 page images.

- folder: `books/william-perkins/christian-economy`
- version v2: tag `william-perkins/christian-economy/modern/v2`, signed off 2026-12-31 by Courtney
- template: fgbooks 0.14.0
- print: Lulu revision 2 of the Modern English paperback, a Lulu book of its own
- its text follows the Classic v5
- sign-off note: Based on: the Classic v5 (william-perkins/christian-economy/v5).
- files: `christian-economy-v2-modern.epub`, `christian-economy-v2-modern.pdf`, `christian-economy-v2-cover-modern-front.png`, `christian-economy-v2-cover-modern.pdf`, `christian-economy-v2-modern-reader.html`, `christian-economy-v2-cover-modern-back.webp`, `christian-economy-v2-cover-modern-spine.webp`, `christian-economy-v2-cover-modern-front.webp`
