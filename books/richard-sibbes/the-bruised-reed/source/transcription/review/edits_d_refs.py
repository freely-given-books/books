# References whose numbers do not give the verse quoted (EDITION-RULES 3: set to the verse the
# text quotes), each checked against its quotation.
EDITS = [
    ("#footnote[Isay 53.]", "#footnote[Isa 53.]"),                # refstyle does not know "Isay"
    ("#footnote[Gen. 3. 43.]", "#footnote[Gen 3:13.]"),           # "The serpent hath deceived me"
    ("#footnote[2 Thes. 2. 20.]", "#footnote[2 Thess 2:10.]"),     # received not the love of the truth
    ("#footnote[Exod. 24. 19.]", "#footnote[Exod 23:19.]"),        # nor seethe the kid in its mother's milk
    ("#footnote[Phil. 14.]", "#footnote[Phil 4:4.]"),           # rejoice in the Lord again
    ("#footnote[Isa 55:1. 1 John 3:13 John 16:9.", "#footnote[Isa 55:1. 1 John 3:23. John 16:9."),  # his commandment, that we believe
]
