# The TCP's 44 gaps in The End for Which God Created the World (N07809, gaps 0-43; 44 on are in True
# Virtue, not this edition), each read 2027-01-01 on the 1765 page image (Princeton Theological
# Seminary copy, archive.org twodissertations00edwa). (letters, certainty, evidence, resp).
_P = {12: 24, 16: 28, 20: 32, 33: 45, 34: 46, 42: 54, 43: 55, 60: 70, 62: 72, 67: 77, 68: 78, 70: 80, 76: 86,
      78: 88, 80: 90, 81: 91, 82: 92, 83: 93, 85: 95, 86: 96, 87: 97, 88: 98, 89: 99, 93: 103, 95: 105, 98: 108,
      104: 114, 106: 116, 110: 120}
_READ = [
    (12, "ſ", "in so vast"), (16, "as", "so much as to countervail"), (16, "T", "That this universality"),
    (20, "“", "exercise: “The end of wisdom"), (20, "G. Tennent,", "(says Mr. G. Tennent, in his Sermon"),
    (20, "at", "in his Sermon at the opening"), (20, "it", "if it had nothing (p. 21, the note continued)"),
    (20, "r", "to design or direct (p. 21, the note continued)"), (33, "fr", "in and from himself"),
    (34, "e", "does not argue"), (42, "ſ", "must be so likewise"), (43, "e", "too much selfishness"),
    (43, "s", "regard to was the happiness"), (60, "as", "as a man that seeks an ornament"), (62, "ſ", "Let your light so shine"),
    (62, "ation", "his conversation aright"), (62, "ing", "Concerning which last place"), (67, "ire", "aims and desires"),
    (68, "ſ", "ultimately sought"), (70, "r", "God's glory, or the praise of his glory"), (76, "this", "parts of this wonderful work"),
    (76, "work, ", "this wonderful work, adds"), (76, "a", "adds"), (78, "f", "obedience to the faith"), (78, "f", "hast not fainted"),
    (80, "5", "Isai. 45. 3"), (81, "th", "which he hath afore prepared"), (82, "2", "Psal. 22. 21, 22"), (83, "cleave", "caused to cleave unto me"),
    (85, "t", "cut thee not off"), (86, "f", "cause my fury to rest"), (86, "f", "often spoken of as exercising"), (87, "t", "to a person, to whose interest"),
    (88, "thing", "The same thing may be argued (the t not inked)"), (89, "ow", "all power given him"), (93, "o", "The noun Cobhèdh"), (95, "f", "found light"),
    (95, "ſt", "Esth. 5. 11"), (98, "F", "For he received"), (98, "7.", "Act. 7. 55"), (104, "f", "refrain for thee"), (106, "ſ", "is said to dwell"),
    (106, "t", "most aptly signifies the thing (the last line of the page)"), (110, "i", "Mic. 7. 8, 9"),
]
GAP_FIXES = {i: (t, "high", f"1765 p. {p} (Princeton copy, image {_P[p]}): '{e}'", "#editor") for i, (p, t, e) in enumerate(_READ)}
assert len(GAP_FIXES) == 44
