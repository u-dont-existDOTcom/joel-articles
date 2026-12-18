"""Build manuals/GROUPS-HUMANIZED.md: the July group manual with each finished batch in place of its lines, as GPT 6.3
Astra humanized it, plus my reader fixes, each checked alone and in its section in Pangram.
  G1 (lines 117-356): astra/Hearthwork-G1.md, sha 30151ce4...; fixes checked in checks/m1 (G056, G097) and checks/m2 (G045)
  G2 (lines 358-660): astra/Hearthwork-G2.md, sha 416cb3ee...; fix checked in checks/m2 (G130)
Run from anywhere."""
import hashlib, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "manuals")
orig = open(os.path.join(D, "GROUPS-ORIGINAL-20260722.md"), encoding="utf-8").read().split("\n")
def load(name, sha):
    t = open(os.path.join(D, "astra", name), encoding="utf-8").read()
    assert hashlib.sha256(t.encode()).hexdigest().startswith(sha), name + " changed"
    return t
def fix(t, pairs):
    for a, b in pairs:
        assert t.count(a) == 1, a[:50]
        t = t.replace(a, b)
    return t.rstrip("\n")
g1 = fix(load("Hearthwork-G1.md", "30151ce4"), [
    ("Where it doesn’t, somebody insisting on dividing you up that way can be pretty obnoxious.",
     "Where it doesn’t, being divided up that way can feel pretty forced."),
    ("Even [a shoulder rub from your partner](https://www.psychologie.uni-freiburg.de/abteilungen/psychobio/team/publikationen/Ditzen-PNEC-07.pdf) can help with the way your body regulates stress through the HPA axis, which is what gets you producing cortisol.",
     "Even [a shoulder rub from their partners](https://www.psychologie.uni-freiburg.de/abteilungen/psychobio/team/publikationen/Ditzen-PNEC-07.pdf) helped the women in another study with the way their bodies regulated stress through the HPA axis, which is what gets you producing cortisol."),
    ("There’s also the knack of asking where in your body you feel something (the locator question),",
     "There’s also the knack of asking whether your partner’s speaking as the child, as the adult or as something in between (the locator question),")])
g2 = fix(load("Hearthwork-G2.md", "416cb3ee"), [
    ("**In Tier 4 we look into outside help together.** Somebody’s actively considering suicide",
     "**In Tier 4 we look into outside help together.** That’s for when somebody’s actively considering suicide")])
assert orig[116] == "# Hearthwork for Groups and Communities" and orig[355] == "---"
assert orig[357].startswith("## Part 1") and orig[660].startswith("### Session 6")
out = "\n".join(orig[:116]) + "\n" + g1 + "\n\n" + g2 + "\n\n" + "\n".join(orig[660:])
open(os.path.join(D, "GROUPS-HUMANIZED.md"), "w", encoding="utf-8").write(out)
print(hashlib.sha256(out.encode()).hexdigest(), len(out.split()))
