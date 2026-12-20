// The press's name (or --input words=...) for the cover as vector outlines (Typst's SVG export draws each glyph as a
// path): Lulu's checker flags text under its minimum size, a drawing it does not.
// From the books root: typst compile --root / --input colour=#RRGGBB --input size=6.5 --input tracking=0.3 press-name.typ OUT.svg
#let c = rgb(sys.inputs.at("colour", default: "#000000"))
#set page(width: auto, height: auto, margin: 0pt, fill: none)
#text(font: "EB Garamond", size: float(sys.inputs.at("size", default: "6.5")) * 1pt,
  tracking: float(sys.inputs.at("tracking", default: "0.3")) * 1em, fill: c, top-edge: "cap-height", bottom-edge: "baseline", upper(sys.inputs.at("words", default: "Common Weal Press")))
