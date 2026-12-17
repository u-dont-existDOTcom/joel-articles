"""His B069 (2026-12-17 04:04 UTC, Human High 65 alone: https://www.pangram.com/history/f78a1274-7350-4100-ab85-1133c1352ed8).
His words: "GPT was right to change H. to her but that exposed the redundancy that made the whole thing medium".
The italics on "love is the actual remedy" stay from the article (his check's text is plain).

  python3 his_b069_20261217.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from integrate_astra_20261216 import html_copy  # noqa: E402

A = os.path.join(HERE, "..")
FIXES = [
    ("because then it\u2019s hostility against hostility, and the fight just feeds itself.",
     "because hostility feeds on the hostility that tries to vanquish it."),
    ("over several hours I slowly helped H. get there.", "over several hours I slowly helped her get there."),
]


def main():
    f = os.path.join(A, "HUMANIZED-SO-FAR.md")
    md = open(f, encoding="utf-8").read()
    for old, new in FIXES:
        if new in md:
            continue
        assert md.count(old) == 1, old
        md = md.replace(old, new)
    open(f, "w", encoding="utf-8").write(md)
    open(os.path.join(A, "HUMANIZED-SO-FAR.html"), "w", encoding="utf-8").write(html_copy(md, "Hearthwork, working text 2026-12-17"))
    print("ok")


if __name__ == "__main__":
    main()
