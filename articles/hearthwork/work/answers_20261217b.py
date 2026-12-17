"""His answers to marking page 12 (review/ANSWERS-20261217-0522.json): all seven slips approved, each fix as tested alone
(h115, h116; checks/sense-20261217/HIS-SLIPS.json, with B058's tested fix taking out "also").

  python3 answers_20261217b.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from integrate_astra_20261216 import html_copy  # noqa: E402

A = os.path.join(HERE, "..")
S = json.load(open(os.path.join(A, "checks", "sense-20261217", "HIS-SLIPS.json"), encoding="utf-8"))["fixes"]
S["B058"] = [["Those cultures also lacked the knowledge", "Those cultures lacked the knowledge"]]
ANS = json.load(open(os.path.join(A, "review", "ANSWERS-20261217-0522.json"), encoding="utf-8"))
assert all(i["status"] == "approved" for i in ANS["items"])


def main():
    f = os.path.join(A, "HUMANIZED-SO-FAR.md")
    md = open(f, encoding="utf-8").read()
    for b, fx in S.items():
        for old, new in fx:
            if new in md:
                continue
            assert md.count(old) == 1, (b, old)
            md = md.replace(old, new)
    open(f, "w", encoding="utf-8").write(md)
    open(os.path.join(A, "HUMANIZED-SO-FAR.html"), "w", encoding="utf-8").write(html_copy(md, "Hearthwork, working text 2026-12-17"))
    print("ok", sum(len(v) for v in S.values()), "changes")


if __name__ == "__main__":
    main()
