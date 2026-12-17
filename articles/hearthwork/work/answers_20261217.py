"""His answers to marking page 11 (review/ANSWERS-20261217-0328.json, 2026-12-17 03:28 UTC) into the working text.

  python3 answers_20261217.py          apply (after the checks in batch h111 read Human High alone)
  python3 answers_20261217.py --texts  print the changed paragraphs for the checks

Headings H01-H16: all approved. Questions: C04 yes; C09 "all three are referring to the 1 2 3 list above obviously";
C15 yes; C16 discharge without reparenting isn't necessarily the wound repeating, but can be, and reparenting can happen
without the name ("ok i just need to cry about this and then i'll feel better" vs "i will cry forever, it's hopeless");
C17 "yes completely but in doses the body can take"; C18 "take out"; C20 "not that i'm aware of as an actual therapy,
although maybe that was sort of implicit in different rituals"; C23 "i don't see the conflict"; C28 "who gave you the
parenting-script you have now?".
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from integrate_astra_20261216 import html_copy  # noqa: E402

A = os.path.join(HERE, "..")
ANS = json.load(open(os.path.join(A, "review", "ANSWERS-20261217-0328.json"), encoding="utf-8"))
HEADINGS = [(i["before"], i["my_version"]) for i in ANS["items"] if i["type"] == "heading" and i["status"] == "approved"]

B023_OLD = ("RC never really explained what discharge is *for*, either. In RC, crying, trembling and laughing are the main way "
            "people heal. I\u2019ve come to believe they only heal when there\u2019s reparenting too, someone being the grown-up for "
            "the little one who\u2019s crying, because *discharge without reparenting is the original wound repeating itself.*")
B023_NEW = ("RC never really explained *how* discharge heals, either. In RC, crying, trembling and laughing are the main way "
            "people heal.\n\n<!-- B023b -->\nI\u2019ve come to believe discharge heals when someone\u2019s being the grown-up for the "
            "little one who\u2019s crying, even when nobody calls it reparenting. If you cry thinking \u201cI just need to get this "
            "out and then I\u2019ll feel better,\u201d you\u2019re already doing some of it. If you cry thinking \u201cit\u2019s hopeless, "
            "I\u2019ll cry forever,\u201d the crying can make things worse, and *discharge without reparenting can be the original "
            "wound repeating itself.*")
FIXES = [
    ("B019", "C09", "So reparenting runs through all of this.", "So reparenting is in all three steps."),
    ("B023", "C15, C16", B023_OLD, B023_NEW, "RC never really explained *how* discharge heals"),
    # C17 waits for Astra: with "in doses their body can take" added, his T8 read AI (h111, hw-B024c-j1).
    # ("B024c", "C17", "let them feel their feelings completely, without", "let them feel their feelings completely, in doses their body can take, without"),

    ("B045", "C18", "Buddhist sanghas talk over their practice together, and back in nineteenth-century England, working-class "
                    "\u201cfriendly societies\u201d provided mutual aid to members, before insurance companies took over.",
     "Buddhist sanghas talk over their practice together."),
    ("B054", "C20", "since traditional communities never had it.",
     "since as far as I know no traditional community had it as an actual therapy, though it may have been implicit in some of their rituals."),
    ("B088", "C28", "who taught you how to parent?", "who gave you the parenting script you have now?"),
    # GPT 6.3 Astra's B023b and B024c (checks/answers-20261217/astra-B024c-B023b.md), curly, each Human High alone (h112).
    ("B023b", "C16", B023_NEW.split("<!-- B023b -->\n")[1],
     "If I\u2019m sitting there crying and thinking, \u201cOK, I just need to cry about this and then I\u2019ll feel better,\u201d I may "
     "already be doing a perfectly good job of reparenting my little one without ever calling it that. Thinking \u201cI\u2019ll cry "
     "forever, it\u2019s hopeless\u201d can make the crying worse, and *discharge without reparenting can be the original wound "
     "repeating itself.*"),
    ("B024c", "C17", "and then help them come back. When you build",
     "and then help them come back. And if the child\u2019s body can only take it in little doses, that\u2019s how you do it. When you build"),
]


def apply(md):
    for old, new in HEADINGS:
        for lvl in ("# ", "## "):
            line = "\n" + lvl + old + "\n"
            if line in md:
                md = md.replace(line, "\n" + lvl + new + "\n")
                break
        else:
            assert ("# " + new + "\n") in md, old
    for b, c, old, new, *done in FIXES:
        if new in md or (done and done[0] in md):
            continue
        assert md.count(old) == 1, (b, old[:60])
        md = md.replace(old, new)
    return md


def main():
    f = os.path.join(A, "HUMANIZED-SO-FAR.md")
    md = apply(open(f, encoding="utf-8").read())
    if "--texts" in sys.argv:
        import re
        for b in ("B019", "B023", "B023b", "B024c", "B045", "B054", "B088"):
            m = re.search(r"<!-- %s -->\n(.*?)(?=\n<!-- B|\Z)" % b, md, re.S)
            print(json.dumps([b, m.group(1).strip()], ensure_ascii=False))
        return
    open(f, "w", encoding="utf-8").write(md)
    open(os.path.join(A, "HUMANIZED-SO-FAR.html"), "w", encoding="utf-8").write(
        html_copy(md, "Hearthwork, working text 2026-12-17"))
    print("ok", len(HEADINGS), "headings,", len(FIXES), "paragraph changes")


if __name__ == "__main__":
    main()
