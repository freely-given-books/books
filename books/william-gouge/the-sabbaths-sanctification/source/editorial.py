# Editorial settings for William Gouge ("W. G."), The Sabbaths Sanctification (London: G. M. for
# Joshua Kirton and Thomas Warren, 1641; Wing G1395). Read by build_tei.py, tei_extract.py,
# tcp_structure.py and ./fgb.
#
# The 1641 printing is the base. EEBO-TCP A41671 (A41671.tcp.xml, untouched) is our transcription
# of it; where it and the page images differ, the page is followed (A41671.supplied.xml,
# <corrections>). Page images: archive.org bim_early-english-books-1641-1700_the-sabbaths-
# sanctificat_gouge-william_1641 (and its _0 refilming of the same Union Theological Seminary
# copy), one printed page per image (work/sabbaths-sanctification/scan-1641).
#
# The print is a catechism of 85 numbered questions in five parts (the title page lists them:
# grounds of the morality of the Sabbath, directions, proofs that the Lord's day is the
# Christian's Sabbath, aberrations, motives). The TCP keys it as one division with no heads for
# the parts; only "Hitherto of Directions. Aberrations follow." marks a turn. Stage 1 sets it as
# one file after To the Reader; the cut into parts is stage 2's.

import layout

T = "{http://www.tei-c.org/ns/1.0}"

QUOTE_BLOCK = True
SMALLCAPS = "smallcaps"
DROP_CAP_CASE = True
ITALIC_SENTENCE_QUIRK = False
EXPAND_ETC = True
TYPST_ENUM = None

# The title page is the print's, not the edition's (EDITION-RULES 6).
SKIP_DIVISIONS = {"title_page"}

# Illegible print, read on the page images (work/sabbaths-sanctification/scan-1641).
GAP_FIXES = {
    0: ("h", "high",
        "p. 27 (sig. E2r), last line: \"What is this, but to suppose that\" / \"men may be wiser "
        "then God\"; \"that\" read whole on both filmings of the UTS copy (scan-1641, image 31 of "
        "each)", "#editor"),
}


def _duplicates(root):
    """Pages 36-41 the TCP's microfilm photographed twice (images 25-27); the TCP marks the
    second copy as six gaps inside the paragraph that runs from p. 41 to p. 42. Nothing is
    missing: p. 41 ends "(provided" and p. 42 opens "that superstition", as on the UTS copy."""
    return root.findall(f".//{T}body//{T}gap[@reason='duplicate']")


def SKIP_BLOCKS(root):
    return _duplicates(root)


def LAYOUT(root):
    """To the Reader, then the catechism whole."""
    divs = layout.top_divs(root)
    reader = next(d for d in divs if d.get("type") == "to_the_reader")
    text = next(d for d in divs if d.get("type") == "text")
    return [
        {"file": "to-the-reader.typ", "title": "To the Reader", "parts": layout.sections(reader)},
        {"file": "the-sabbaths-sanctification.typ", "title": "The Sabbath’s Sanctification",
         "parts": layout.sections(text)},
    ]
