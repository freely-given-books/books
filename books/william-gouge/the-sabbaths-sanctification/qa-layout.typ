// The Sabbath's Sanctification is a catechism: 83 numbered questions, each with its answer and
// Gouge's exposition. The editor's layout (2026-12-09, option B of work/sabbaths-sanctification/
// qa/): the question a small heading, its number bold in a column of its own and the question
// bold, ragged right, space above; the answer indented under it (a long one runs on full width); the numbered heads under an answer ("2. By the
// people") in a column under the answer, each "N." (1641 prints some with a stop, some without);
// the exposition full width. Layout only: the text is chapters/typ's as the TEI gives it, so print
// and ebook keep the same words. Both print files import it: #show: qa-layout
#let H = 1.7em
// an answer or head shorter than this (characters: two or three lines) hangs in its column
#let short = 160
// the room a question needs at a page's foot: two lines of question, the answer, one more
#let room = 4 * 1.56em
// a paragraph's text, enough to tell its kind
#let plain-text(c) = if c.func() == h { " " } else if c.has("text") { c.text } else if c.has("children") {
  c.children.map(plain-text).join(default: "")
} else if c.has("body") { plain-text(c.body) } else if c.has("child") { plain-text(c.child) } else if c.func() == [ ].func() { " " } else { "" }
// a paragraph's leading number split off: (number, rest), or none. The number comes as one text
// ("2", "2.") or two ("2", ".")
#let split-num(body) = {
  if not body.has("children") { return none }
  let ch = body.children
  let i = 0
  let num = ""
  while i < ch.len() and ch.at(i).has("text") and (num + ch.at(i).text).match(regex("^\d+\.?$")) != none {
    num += ch.at(i).text
    i += 1
  }
  if num == "" { return none }
  let rest = ch.slice(i)
  if rest.len() > 0 and rest.at(0) == [ ] { rest = rest.slice(1) }
  (num.trim("."), rest.join())
}
#let qa-layout(doc) = {
  show par: it => {
    if it.has("label") and it.label == <qa> { return it }
    let t = plain-text(it.body)
    let num = split-num(it.body)
    if t.match(regex("^\d+ ?Q\.")) != none and num != none {
      // the question: a small heading, never split over a page, and only begun where there is
      // room for it, its answer and a line or two after (an empty unbreakable block of that height
      // goes first: when it does not fit it moves to the next page and the question with it)
      let (n, rest) = num
      show emph: set text(style: "normal")
      block(breakable: false, height: room, above: 1.4em, below: 0pt)
      v(-room)
      block(sticky: true, breakable: false, above: 0pt, below: 0.78em, width: 100%,
        [#par(first-line-indent: 0pt, hanging-indent: H, justify: false)[#box(width: H)[#strong[#n]]#text(weight: "semibold")[#rest]]<qa>])
    } else if t.starts-with("A.") {
      // a short answer hangs in the column under the question; a long one (an answer that runs
      // on into Gouge's exposition, as in Part 1) starts there and runs on full width
      // the answer, under the question
      block(above: 0.78em, below: 0.78em,
        [#par(first-line-indent: 0pt, hanging-indent: if t.len() < short { H } else { 0pt })[#h(H)#it.body]<qa>])
    } else if t.match(regex("^\d+\.? ")) != none and num != none {
      // a numbered head under an answer: short ones in a column, long ones (Part 1's grounds) run
      // on full width after the number
      let (n, rest) = num
      block(above: 0.78em, below: 0.78em,
        [#par(first-line-indent: 0pt, hanging-indent: if t.len() < short { H + 1.2em } else { 0pt })[#h(H)#box(width: 1.2em)[#n.]#rest]<qa>])
    } else { it }
  }
  doc
}
