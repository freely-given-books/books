# Sources: Sermons to Ministers (Edwards, 1743-1750)

| Role | Source | File |
| --- | --- | --- |
| **Base text, sermon 1** | Evans-TCP N04195: *The great Concern of a Watchman for Souls* (Boston: Green, Bushell, and Allen, for N. Procter, 1743; Evans 5172), ordination of Jonathan Judd, with the Charge given by Mr. Hopkins of Springfield printed after it. CC0. | `N04195.xml` (untouched) |
| **Base text, sermon 2** | Evans-TCP N04354: *The true Excellency of a Minister of the Gospel* (Boston: Rogers and Fowle, for W. McAlpine, 1744; Evans 5385). CC0. | `N04354.xml` (untouched) |
| **Base text, sermon 3** | Evans-TCP N04634: *The Church's Marriage to her Sons, and to her God* (Boston: S. Kneeland and T. Green, 1746; Evans 5766). CC0. | `N04634.xml` (untouched) |
| **Base text, sermon 4** | Evans-TCP N05154: *Christ the great Example of Gospel Ministers* (Boston: T. Fleet, 1750; Evans 6492). CC0. | `N05154.tcp.xml` (untouched) |
| Assembly | Joins the other three to N05154 (colophon's `<add src>`); no text of its own. | `N05154.supplied.xml` |
| Scan of the 1750 printing (sermon 4) | archive.org `bim_early-english-books-1641-1700_edwards-jonathan_1750`, 29 pages, the TCP's own printing. Its gaps were read on these images, the whole collated with two OCR readings. | work folder, `scan-1750-christ-example/` |
| Later printing, sermon 1 | *Works*, ed. Dwight, vol. 7 (New York, 1830), archive.org `worksofpresidents07edwa`. Without the Charge. | work folder, `scan-1830-dwight/` |
| Later printing, sermons 2-4 | *Works*, vol. 8 (Worcester, 1809), archive.org `worksofpresident08edwa`. | work folder, `scan-1809-worcester/` |
| Later printing, sermon 3 | *Works*, vol. 8 (Leeds, 1806-11), archive.org `worksofpresident81edwa`. | work folder, `scan-1806-leeds/` |

The work folder is `/data/fgbooks/work/ministers-sermons/`.

**No free scan of the 1743, 1744 or 1746 first printings was found** (archive.org searched; HathiTrust and
Google Books did not answer). Their illegible places (148) are filled from the later printings, or, in the Charge,
which neither later printing has, from the verse quoted or the sense; every filling is in `GAP_FIXES` in
`editorial.py` with its evidence and certainty. One reading of the Charge is not settled and stands in
[brackets]: "[Withdraw yourself] from every brother". Evident slips in these three sermons could not be
checked against the page either: whether the printer's or the transcriber's, they are corrected in the reading
text and kept in the as-printed layer (listed in `proofread-report.md`).
