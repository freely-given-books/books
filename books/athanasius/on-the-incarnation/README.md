# Against the Heathen and On the Incarnation

Athanasius's two early books, in one volume: against idols and the worship of created things, and on why the Word of
God became man. Robertson puts them about 318.

A book of the church fathers has three texts (EDITION-RULES.md section 8, D-129):

| Text | Where | Published as |
| --- | --- | --- |
| Greek | not yet here (`source/SOURCES.md`) | |
| Archibald Robertson's English, 1892 (the Classic) | `source/robertson-1892.thml.xml` → `chapters/typ` | site, ebook, PDF; not printed |
| our modern English (the Modern), from Robertson, corrected from the Greek | `chapters/modern` | paperback, ebook, site |

| Path | What it is |
| --- | --- |
| `source/editorial.py` | settings; one file per work and introduction |
| `source/introductions_to_modern.py` | copies Robertson's two introductions, which both editions carry, to `chapters/modern`, without their tables of contents |
| `source/SOURCES.md` | the prints used and how each text was made and checked |
| `style.typ` | contents with the chapters, running heads, where each note falls |

No introduction of our own (the editor, 2026-12-27). The repository is the source since 2026-12-28; the drafts are
in `work/church-fathers/athanasius/`.
