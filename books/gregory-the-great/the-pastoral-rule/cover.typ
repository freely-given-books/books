#import "../../../scripts/fathers_cover.typ": fathers-cover
#import "@local/fgbooks:0.15.0": press-seal

// The church fathers' cover (scripts/fathers_cover.typ; the band is green, the later Latin fathers). The
// picture is the editor's choice (chat, 2026-12-28): David plays the harp before Saul, Caspar Luyken's etching
// of 1712, Rijksmuseum RP-P-OB-45.855, CC0 (source/SOURCES.md, Cover); Gregory tells it in Part Three,
// chapter 2, and likens hearers to a harp's strings in its prologue. art/fade.py takes it without its border,
// in one ink, and fades it into the paper on every side (art/plate.png, 600 ppi).
//
// This file is the Classic's (ebook and PDF; it has no paperback); cover-modern.typ is the paperback's.
#let cover(label: [James Barmby’s Translation], epigraph: [
    For what are the intent minds of hearers but, so to speak, a kind of tight tensions of strings in a harp,
    which the skillful player, that he may produce a tune not at variance with itself, strikes variously?
  ], epigraph-source: [Part III, Prologue]) = fathers-cover(
  group: "latin",
  by: [Gregory the Great],
  title: ([The Pastoral], [Rule]),
  label: label,
  plate: read("art/plate.png", encoding: none),
  plate-height: 4.3025in,
  spine-author: [Gregory],
  pages: 230,
  seal: press-seal,
  press-name: (front: image("art/press-name-front.svg", height: 4.225pt),
    back: image("art/press-name-back.svg", height: 4.55pt)),
  epigraph: epigraph, epigraph-source: text(size: 9pt, epigraph-source),
)
#cover()
