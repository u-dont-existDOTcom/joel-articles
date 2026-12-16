"""Fixes from the contradictions check of 2026-12-16 in the part before B070, each Human High alone (h109, h110).
B088 and B095 are in work/astra_review_20261216.py. Run after integrate_astra_20261216.py; it rebuilds the HTML copy.

  python3 contradiction_fixes_20261216.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from integrate_astra_20261216 import html_copy  # noqa: E402

A = os.path.join(HERE, "..")
FIXES = [
    ("B019", "So reparenting is in all three of these.", "So reparenting runs through all of this.",
     "item 9: 'all three of these' named friends, therapy and Hearthwork, not the three steps; Human High 83 (h109)"),
    ("B019", "if you can afford it and only need it an hour a week, inside", "if you can afford it, inside",
     "item 14: it faulted therapy for the hour a week a Hearthwork pair also keeps; Human High 83 (h109)"),
    ("B053", "for a whole session without", "for your whole turn without",
     "item 4: a whole session leaves the peer no turn; Human High 63 (h110)"),
    ("B053", "And if you want to reparent your little one,", "And to reparent your little one,",
     "item 16: B023 says discharge without reparenting repeats the wound; Human High 63 (h110)"),
    ("B054", "since most traditional communities never had it.", "since traditional communities never had it.",
     "item 20: B058 says reparenting was only worked out in the twentieth century; Human High 52 (h109)"),
]


def main():
    f = os.path.join(A, "HUMANIZED-SO-FAR.md")
    md = open(f, encoding="utf-8").read()
    for b, old, new, why in FIXES:
        if new in md:
            continue
        assert md.count(old) == 1, (b, old)
        md = md.replace(old, new)
    open(f, "w", encoding="utf-8").write(md)
    open(os.path.join(A, "HUMANIZED-SO-FAR.html"), "w", encoding="utf-8").write(
        html_copy(md, "Hearthwork, working text 2026-12-16"))
    print("ok")


if __name__ == "__main__":
    main()
