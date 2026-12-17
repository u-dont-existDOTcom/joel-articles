"""Fixes from the word-for-sense read of 2026-12-17 (checks/sense-20261217/, recall 6 of 6) in model-written text.
Slips in his own words go to him on a card instead. Each changed paragraph is checked alone (batch h114).

  python3 sense_fixes_20261217.py           apply
  python3 sense_fixes_20261217.py --texts   print the check texts
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from integrate_astra_20261216 import html_copy  # noqa: E402
from astra_review_20261216 import curly  # noqa: E402

A = os.path.join(HERE, "..")
FIXES = [  # (block, finding, old, new)
    ("B002", "[1]", "Hearthwork is the heart and center of that approach.", "Hearthwork is the heart and center of that effort."),
    ("B013", "[13]", "and the first one don\u2019t even need a partner.", "and the first two don\u2019t even need a partner."),
    ("B013", "[13]", "and the first one doesn\u2019t even need a partner.", "and the first two don\u2019t even need a partner."),
    ("B017b", "[20]", "That\u2019s what I mean by *borrowed adulthood*.", "That\u2019s what I call *borrowed adulthood*."),
    ("B017b", "[20]", "The [pairs manual](https://innerself.love/blog/hearthwork-peer-counseling-pairs-manual/) has enough to get started.",
     "My [pairs manual](https://innerself.love/blog/hearthwork-peer-counseling-pairs-manual/) has enough to get you started."),
    ("B044", "[52]", "The next week you meet again with the same people,", "The next week you meet again with the same person,"),
    ("B065", "[72]", "In Africa and other traditional cultures,", "In Africa and other places with traditional cultures,"),
    ("B074", "[81]", "is very obviously foreign to you,", "turns out to be foreign to you,"),
    ("B086", "[95]", "So keep looking into how it happened.", "So keep looking into how they came to hurt you."),
    ("B091", "[100]", "or admirable friendship, for something close to \u201cthe whole of the holy life.\u201d",
     "or admirable friendship, for \u201cthe whole of the holy life.\u201d"),
    ("B125", "[138]", "- *The *[*longer manual for groups*](https://innerself.love/blog/hearthwork-peer-counseling-manual-for-groups/)*.*",
     "- *The* [*longer manual for groups*](https://innerself.love/blog/hearthwork-peer-counseling-manual-for-groups/)."),
    ("B126", "[138]", "- *The*[* shorter manual for pairs without a group.*](https://innerself.love/blog/hearthwork-peer-counseling-pairs-manual/)*<br>*",
     "- *The* [*shorter manual for pairs without a group*](https://innerself.love/blog/hearthwork-peer-counseling-pairs-manual/)."),
    ("B127", "[139]", "change things around<br>to suit your own situation.", "change things around to suit your own situation."),
]
CHECKS = [("B002", ["B002"]), ("B011-B013", ["B011", "B013"]), ("B017b", ["B017b"]), ("B044", ["B044"]), ("B065", ["B065"]),
          ("B068", ["B068"]), ("B074", ["B074"]), ("B085-B086", ["B085", "B086"]), ("B090-B091", ["B090", "B091"])]


# GPT 6.3 Astra's B017 (checks/sense-20261217/astra-B017.md; asked 04:24, back 04:29 UTC), Human High 124 alone:
# https://www.pangram.com/history/61a6b61f-9f2b-48ca-9a97-ae6056b2dfff (its text matches this block's).
B017 = open(os.path.join(A, "checks", "sense-20261217", "astra-B017.md"), encoding="utf-8").read().split("\n", 1)[1].strip()


def apply(md):
    m = re.search(r"(<!-- B017 -->\n)(.*?)(?=\n<!-- B)", md, re.S)
    body = m.group(2)
    md = md[:m.start(2)] + B017 + ("\n" if body.endswith("\n") else "") + md[m.end(2):]
    for b, f, old, new in FIXES:
        if new in md or old not in md and b == "B013":
            continue
        assert md.count(old) == 1, (b, old[:60])
        md = md.replace(old, new)
    m = re.search(r"(<!-- B068 -->\n)(.*?)(?=\n<!-- B)", md, re.S)  # the Codex lane's straight quotes, made curly
    md = md[:m.start(2)] + curly(m.group(2)) + md[m.end(2):]
    return md


def main():
    f = os.path.join(A, "HUMANIZED-SO-FAR.md")
    md = apply(open(f, encoding="utf-8").read())
    if "--texts" in sys.argv:
        for k, bs in CHECKS:
            parts = [re.search(r"<!-- %s -->\n(.*?)(?=\n<!-- B|\Z)" % b, md, re.S).group(1).replace("\n---", "").strip() for b in bs]
            print(json.dumps([k, "\n\n".join(parts)], ensure_ascii=False))
        return
    open(f, "w", encoding="utf-8").write(md)
    open(os.path.join(A, "HUMANIZED-SO-FAR.html"), "w", encoding="utf-8").write(html_copy(md, "Hearthwork, working text 2026-12-17"))
    print("ok")


if __name__ == "__main__":
    main()
