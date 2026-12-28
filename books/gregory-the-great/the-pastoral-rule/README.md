# The Pastoral Rule

Gregory the Great's book on the care of souls, written about 591: who should come to the office of a pastor, how he
should live, how he should teach and admonish people of every kind, and how he should keep humble.

A book of the church fathers has three texts (EDITION-RULES.md section 8, D-129):

| Text | Where | Published as |
| --- | --- | --- |
| Latin | not yet here (`source/SOURCES.md`) | |
| James Barmby's English, 1895 (the Classic) | `source/barmby-1895.thml.xml` → `chapters/typ` | site, ebook, PDF; not printed |
| our modern English (the Modern), from Barmby, corrected from the Latin | `chapters/modern` | paperback, ebook, site |

| Path | What it is |
| --- | --- |
| `source/editorial.py` | settings; one file per Part |
| `source/preface_to_modern.py` | copies Barmby's preface, which both editions carry, to `chapters/modern` |
| `source/SOURCES.md` | the prints used and how each text was made and checked |
| `style.typ` | contents with the chapters, running heads, where each note falls |

No introduction of our own (the editor, 2026-12-27). The repository is the source since 2026-12-27; the drafts are
in `work/church-fathers/gregory-pastoral/`.
