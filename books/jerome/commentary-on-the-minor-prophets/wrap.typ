// The wraps of the set: olive, a step lighter from volume to volume; Jerome writing, from Dürer's woodcut
// "Saint Jerome in His Study" (1511; Rijksmuseum, public domain), only cropped and toned (cover A, 2026-12-28).
#import "../../../scripts/set_cover.typ": *
#import "@local/fgbooks:0.14.0": press-seal
#let ink = rgb("#FBF3E2")
#let gold = rgb("#E6CF9C")
#let r = ("#33362A", "#3F4335", "#4B4F40").map(rgb)
#let VOLS = (
  ([Hosea \ to Micah], [Hosea to Micah], "I", [Hosea, Joel, Amos, Obadiah, Jonah, and Micah],
    [In explaining any of the prophets we need the Holy Spirit to come to us, so that they may be opened by the revelation of the one at whose prompting they were written.], [Jerome, Prologue to Hosea]),
  ([Nahum \ to Malachi], [Nahum to Malachi], "II", [Nahum, Habakkuk, Zephaniah, Haggai, Zechariah, and Malachi],
    [The Lord God is my strength. For I will have no other power but in Christ, and all the righteous deeds of the Law I will count as rubbish.], [Jerome on Habakkuk 3:18–19]),
)
#let wrap(vn) = {
  let (big, plain, num, books, words, where) = VOLS.at(vn - 1)
  let (a, b) = (r.at(vn - 1), r.at(vn))
  set-cover(
    trim-width: 6in, trim-height: 9in,
    ground: gradient.linear(a, b, angle: 20deg, space: oklab),
    seal: press-seal,
    front: {
      set align(center)
      set par(spacing: 0pt, leading: 0.42em, justify: false)
      place(center + top, dy: 0.75in, box(width: 5.1in, {
        text(font: DISPLAY, weight: "bold", size: 36pt, tracking: 0.02em, fill: ink)[COMMENTARY]
        v(0.17in)
        text(font: DISPLAY, size: 14.5pt, tracking: 0.17em, fill: ink)[ON THE MINOR PROPHETS]
        v(0.3in); diamond-rule(gold)
      }))
      place(center + top, dy: 2.45in, box(width: 1.85in, height: 1.85in, radius: 50%, clip: true, stroke: 1.6pt + gold, image("art/face.png", width: 100%, height: 100%)))
      place(center + top, dy: 4.5in, box(width: 5.2in, height: 1.5in, align(center + horizon, { set par(leading: 0.34em); text(size: 38pt, style: "italic", fill: ink, big) })))
      place(center + top, dy: 6.12in, caps([Volume #num], 12pt, gold))
      place(center + top, dy: 6.7in, caps([Jerome], 20pt, ink))
    },
    title: [Commentary on the Minor Prophets],
    spine-title: plain,
    author: [Jerome], spine-author: [Jerome], volume-number: num, spine-fit: 0.5in,
    ink: ink, accent: gold, label: gold, paper: color.mix((a, 70%), (black, 30%)),
    back-lead: [Jerome’s comments on #books, in a new English translation from the Latin.],
    epigraph: words, epigraph-source: where,
  )
}
