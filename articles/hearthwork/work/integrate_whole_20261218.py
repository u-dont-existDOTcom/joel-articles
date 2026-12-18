"""Put Astra's whole-article fixes (2026-12-18 00:04 UTC) into the working text, with Claude's B006 reader fix.

Each changed block's before and after go to checks/whole-20261217/CHANGES.md, so every change can be seen and put back.

  python3 integrate_whole_20261218.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "..")
sys.path.insert(0, HERE)
from integrate_astra_20261216 import html_copy  # noqa: E402

REPLY = os.path.join(A, "checks", "whole-20261217", "astra", "astra-reply-20261218-0004.md")
B006_OLD = "So what’s the harm if I need to talk?"
B006_NEW = "So what’s the harm if I’m the one who needs to talk?"   # hw-B006-w2, Human High 126 alone, High 318 in B004 to B006
LINKS = {
    "B004": "https://www.pangram.com/history/c237af5c-dcdb-4f9a-a8bb-e201b20d317b",
    "B005": "https://www.pangram.com/history/2adcb745-afbc-41d5-938b-3ec7e31fccd9",
    "B006": "https://www.pangram.com/history/58db4a8c-a392-4f14-9c66-1ed549d20552",
    "B031": "https://www.pangram.com/history/ba7d80b9-3c31-47fc-a646-b062e66a4ecc",
    "B032": "https://www.pangram.com/history/96c52dba-c440-4233-9d4f-d056b35c8617",
    "B033b": "https://www.pangram.com/history/ac4c65c5-9d82-4b36-86a6-c5b0f8d1f7b1",
    "B035": "https://www.pangram.com/history/f557425a-31a7-423f-a57a-ef3626e391fe",
    "B036": "https://www.pangram.com/history/40227642-b7db-4b58-942f-a391ba35c54d",
    "B038": "https://www.pangram.com/history/c6a63a11-55ab-488a-8d79-41e6f8699d29",
    "B040": "https://www.pangram.com/history/cbcb9bf1-8cdf-45a4-8d59-624414a17e56",
    "B061": "https://www.pangram.com/history/8363d956-7572-4492-831b-5520135edd05",
    "B062": "https://www.pangram.com/history/8838cbed-a02b-4f7e-9009-d44eb52c920a",
}


def main():
    reply = open(REPLY, encoding="utf-8").read()
    new = {m.group(1): m.group(2) for m in re.finditer(r"```markdown\n<!-- (B\d{3}[a-z]?) -->\n(.*?)\n```", reply, re.S)}
    assert B006_OLD in new["B006"]
    new["B006"] = new["B006"].replace(B006_OLD, B006_NEW)
    f = os.path.join(A, "HUMANIZED-SO-FAR.md")
    md = open(f, encoding="utf-8").read()
    if B006_NEW in md:
        print("already in")
        return
    rows = ["# Whole-article fixes, 2026-12-18 (Astra, with Claude's B006 reader fix)", "",
            "Each block as it was and as it is now, with the check of the new block alone. Astra's section checks of the new "
            "blocks in context: B004 to B006 (with the B006 fix, https://www.pangram.com/history/36ac74de-bc4d-4519-948e-1f329afb6d76), "
            "B030 to B035 (https://www.pangram.com/history/8457c246-d1b7-4702-90bb-90b7cc69281c), B035 to B041 "
            "(https://www.pangram.com/history/8f5b1ddf-46f8-4b0e-8bf5-062ad10b9094), B060 to B062 "
            "(https://www.pangram.com/history/037d2252-a2e4-4520-9c5b-9acd1702188f), each Human High in one window.", ""]
    for bid, text in new.items():
        pat = re.compile(r"(<!-- %s -->\n)(.*?)(\n\n|\n*$)" % re.escape(bid), re.S)
        m = pat.search(md)
        assert m, bid
        old = m.group(2)
        md = md[:m.start(2)] + text + md[m.end(2):]
        rows += ["## " + bid, "", "Before:", "", "> " + old.lstrip("> "), "", "After (Human High alone, %s):" % LINKS[bid], "",
                 "> " + text.lstrip("> "), ""]
    open(f, "w", encoding="utf-8").write(md)
    open(os.path.join(A, "HUMANIZED-SO-FAR.html"), "w", encoding="utf-8").write(html_copy(md, "Hearthwork, working text 2026-12-18"))
    open(os.path.join(A, "checks", "whole-20261217", "CHANGES.md"), "w", encoding="utf-8").write("\n".join(rows))
    print(len(new), "blocks in;", len(md.split()), "words")


if __name__ == "__main__":
    main()
