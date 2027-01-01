# The Apostolic Fathers

The earliest Christian writings after the New Testament, in one volume: 1 and 2 Clement, the seven letters of
Ignatius, Polycarp to the Philippians, the Martyrdom of Polycarp, the Didache, Barnabas and To Diognetus (order
of Lightfoot, 1891). Without the Shepherd of Hermas, the fragments of Papias and the Reliques of the Elders.

A book of the church fathers has three texts (EDITION-RULES.md section 8, D-129):

| Text | Where | Published as |
| --- | --- | --- |
| Greek (Latin where Polycarp's Greek is lost), Bihlmeyer 1924 | `source/greek/*.md` | not yet shown: the site's page has two columns |
| Lightfoot's English, 1891 (the Classic) | `source/lightfoot-1891.thml.xml` → `chapters/typ` | site, ebook, PDF; not printed |
| our new translation (the Modern) | `chapters/modern` | paperback, ebook, site |

| Path | What it is |
| --- | --- |
| `source/editorial.py` | settings; which introductions are given without their sections on the manuscripts |
| `source/intros_to_modern.py` | copies Lightfoot's introductions, which both editions carry, to `chapters/modern` |
| `source/SOURCES.md` | the prints used and how each text was made and checked |
| `style.typ` | running heads (writing / chapters), section numbers, where each note falls |

No introductions of our own (the editor, 2026-12-27): Lightfoot's, under his name. The chapter headings and the
notes marked ‡ are ours. The repository is the source since 2026-12-27; the drafts are in `work/church-fathers/`.
