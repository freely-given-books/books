// The wraps of the set, one colour stepping from volume to volume; the 1748 portrait (Highmore) only cropped and toned.
#import "../../../scripts/set_cover.typ": *
#import "@local/fgbooks:0.14.0": press-seal
#let ink = rgb("#FBF3E2")
#let gold = rgb("#F2D592")
#let r = ("#2B2622", "#332D28", "#3B342E", "#433B35", "#4B433C", "#534A42", "#5B5149").map(rgb)
#let VOLS = (
  ([Genesis], [Genesis], "I", 464),
  ([Exodus \ & Leviticus], [Exodus and Leviticus], "II", 564),
  ([Numbers & \ Deuteronomy], [Numbers and Deuteronomy], "III", 496),
  ([Joshua, Judges, \ & Ruth], [Joshua, Judges, and Ruth], "IV", 344),
  ([1 & 2 Samuel], [1 and 2 Samuel], "V", 381),
  ([1 Kings \ to Esther], [1 Kings to Esther], "VI", 535),
  ([Job], [Job], "VII", 478),
  ([Psalms \ 1–72], [Psalms 1–72], "VIII", 432),
  ([Psalms \ 73–150], [Psalms 73–150], "IX", 457),
  ([Proverbs to the \ Song of Solomon], [Proverbs to the Song of Solomon], "X", 521),
  ([Isaiah], [Isaiah], "XI", 593),
  ([Jeremiah & \ Lamentations], [Jeremiah and Lamentations], "XII", 485),
  ([Ezekiel \ & Daniel], [Ezekiel and Daniel], "XIII", 543),
  ([Hosea \ to Malachi], [Hosea to Malachi], "XIV", 584),
)
#let wrap(vn) = {
  let (big, plain, num, pp) = VOLS.at(vn - 1)
  let ramp = gradient.linear(..r)
  let a = ramp.sample((vn - 1) / 14 * 100%)
  let b = ramp.sample(vn / 14 * 100%)
  set-cover(
    trim-width: 6in, trim-height: 9in, pages: pp,
    ground: gradient.linear(a, b, angle: 20deg, space: oklab),
    seal: press-seal,
    front: {
      set align(center)
      set par(spacing: 0pt, leading: 0.42em, justify: false)
      let faced = true
      place(center + top, dy: if faced { 0.75in } else { 1.0in }, box(width: 5.1in, {
        text(font: DISPLAY, size: 13pt, tracking: 0.28em, fill: ink)[AN]
        v(0.12in)
        text(font: DISPLAY, weight: "bold", size: 41pt, tracking: 0.02em, fill: ink)[EXPOSITION]
        v(0.15in)
        text(font: DISPLAY, size: 15pt, tracking: 0.2em, fill: ink)[OF THE OLD TESTAMENT]
        v(0.3in); diamond-rule(gold)
      }))
      if faced {
        place(center + top, dy: 2.65in, box(width: 1.6in, height: 1.6in, radius: 50%, clip: true, stroke: 1.6pt + gold, image("art/face-" + str(vn) + ".png", width: 100%, height: 100%)))
      }
      place(center + top, dy: if faced { 4.4in } else { 3.35in }, box(width: 5.2in, height: if faced { 1.6in } else { 2.4in }, align(center + horizon, {
        set par(leading: 0.34em)
        text(size: if vn in (3, 4, 10, 12) { if faced { 32pt } else { 37pt } } else { if faced { 38pt } else { 50pt } }, style: "italic", fill: ink, big)
      })))
      place(center + top, dy: if faced { 6.0in } else { 5.55in }, { caps([Volume #num], 12pt, gold) })
      place(center + top, dy: 6.65in, { caps([John Gill], 18pt, ink) })
    },
    title: [Exposition of the Old Testament],
    spine-title: plain,
    author: [John Gill], spine-author: [Gill], volume-number: num, spine-fit: 0.5in,
    ink: ink, accent: gold, label: gold, paper: color.mix((a, 70%), (black, 30%)),
    back-lead: [John Gill's comments on every verse of #plain, from the first edition of 1757–66.],
  )
}
