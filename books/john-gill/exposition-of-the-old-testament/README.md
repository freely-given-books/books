# Gill's Exposition of the Old Testament: the print set

14 paperbacks, 6×9, two columns, print only; one release unit (`volume.toml`), signed off together.
The text is the reading text of the masters in `../exposition/<book>/`, the same as on the
commentary site.

- `exposition-of-the-old-testament-vol-N.typ`: the volumes, **generated, never edited by hand**: a fix goes
  into the master, then the volumes are set again.
- `gill-print.typ`: the design of the page. The same file as in the other Testament's folder.
- `cover-vol-N.typ`, `wrap.typ`, `art/`: the covers (soft brown; the 1748 portrait, cropped and toned).

How the volumes are made (the scripts are in the press's work folder, `work/gill/`): the commentary
site's exporter turns the masters into its data (`scripts/export_gill.py`), and `print-nt/volume.mjs`
sets that data as `vol-ot-N.typ`. It settles the places where an introduction in one column runs into the
comment in two. `print-nt/run-all.sh` then checks every letter and note of the text against the PDFs.

`./fgb build exposition-of-the-old-testament` makes the PDFs and covers from this folder alone.
