"""Put Astra's fixes of the three Medium sentences (2026-12-18 01:43 UTC) into the working text.

Each block's before and after are added to checks/whole-20261217/CHANGES.md.

  python3 integrate_whole_20261218b.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "..")
sys.path.insert(0, HERE)
from integrate_astra_20261216 import html_copy  # noqa: E402

REPLY = os.path.join(A, "checks", "whole-20261217", "astra", "astra-reply-20261218-0143.md")
LINKS = {"B024": ("https://www.pangram.com/history/99b431ae-d1de-4cd1-a420-71e1a2ca3e6e", "https://www.pangram.com/history/db4ab0e0-e606-4741-82e0-b3e0b9dcd99f", "B023b to B024c"),
         "B053": ("https://www.pangram.com/history/64eb1f55-c808-418d-81e0-2d880df6397a", "https://www.pangram.com/history/eec87dce-4f48-491a-b9b5-6d3c3e6ad833", "B052 to B054")}


def main():
    reply = open(REPLY, encoding="utf-8").read()
    new = {m.group(1): m.group(2) for m in re.finditer(r"```markdown\n<!-- (B\d{3}[a-z]?) -->\n(.*?)\n```", reply, re.S)}
    f = os.path.join(A, "HUMANIZED-SO-FAR.md")
    md = open(f, encoding="utf-8").read()
    if new["B024"] in md:
        print("already in")
        return
    rows = ["", "# The three Medium sentences, 2026-12-18 (Astra)", ""]
    for bid, text in new.items():
        m = re.compile(r"(<!-- %s -->\n)(.*?)(\n\n|\n*$)" % re.escape(bid), re.S).search(md)
        old = m.group(2)
        md = md[:m.start(2)] + text + md[m.end(2):]
        alone, sec, name = LINKS[bid]
        rows += ["## " + bid, "", "Before:", "", "> " + old, "",
                 "After (Human High alone, %s; in %s, %s):" % (alone, name, sec), "", "> " + text, ""]
    open(f, "w", encoding="utf-8").write(md)
    open(os.path.join(A, "HUMANIZED-SO-FAR.html"), "w", encoding="utf-8").write(html_copy(md, "Hearthwork, working text 2026-12-18"))
    c = os.path.join(A, "checks", "whole-20261217", "CHANGES.md")
    open(c, "a", encoding="utf-8").write("\n".join(rows))
    print(len(new), "blocks in;", len(md.split()), "words")


if __name__ == "__main__":
    main()
