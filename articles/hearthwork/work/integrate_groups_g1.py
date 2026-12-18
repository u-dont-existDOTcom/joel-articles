"""Build manuals/GROUPS-HUMANIZED.md: the July group manual with batch G1 (lines 117-356) replaced by Astra's G1
(manuals/astra/Hearthwork-G1.md, sha 30151ce4...) and Claude's two reader fixes, each checked alone and in its
section (checks/m1: G056 High 92, S07 High 440, G097 High 106, S13 High 518)."""
import hashlib, re, os
D = os.path.join(os.path.dirname(__file__), "..", "manuals")
orig = open(os.path.join(D, "GROUPS-ORIGINAL-20260722.md"), encoding="utf-8").read().split("\n")
g1 = open(os.path.join(D, "astra", "Hearthwork-G1.md"), encoding="utf-8").read()
assert hashlib.sha256(g1.encode()).hexdigest().startswith("30151ce4"), "G1 changed"
assert orig[116] == "# Hearthwork for Groups and Communities" and orig[355] == "---" and orig[357].startswith("## Part 1")
FIX = [("Where it doesn’t, somebody insisting on dividing you up that way can be pretty obnoxious.",
        "Where it doesn’t, being divided up that way can feel pretty forced."),
       ("Even [a shoulder rub from your partner](https://www.psychologie.uni-freiburg.de/abteilungen/psychobio/team/publikationen/Ditzen-PNEC-07.pdf) can help with the way your body regulates stress through the HPA axis, which is what gets you producing cortisol.",
        "Even [a shoulder rub from their partners](https://www.psychologie.uni-freiburg.de/abteilungen/psychobio/team/publikationen/Ditzen-PNEC-07.pdf) helped the women in another study with the way their bodies regulated stress through the HPA axis, which is what gets you producing cortisol.")]
for a, b in FIX:
    assert g1.count(a) == 1, a[:40]
    g1 = g1.replace(a, b)
out = "\n".join(orig[:116]) + "\n" + g1.rstrip("\n") + "\n" + "\n".join(orig[356:])
open(os.path.join(D, "GROUPS-HUMANIZED.md"), "w", encoding="utf-8").write(out)
print(hashlib.sha256(out.encode()).hexdigest(), len(out.split()))
