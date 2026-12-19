"""Build manuals/GROUPS-BEFORE-RESTORE.md (until 2026-12-19 this wrote GROUPS-HUMANIZED.md; that file is now the
finished candidate, see checks/restore/CHAIN.md): the July group manual with each finished batch in place of its lines, as GPT 6.3
Astra humanized it, plus my reader fixes, each checked alone and in its section in Pangram.
  G1 (lines 117-356): astra/Hearthwork-G1.md, sha 30151ce4...; fixes checked in checks/m1 (G056, G097) and checks/m2 (G045)
  G2 (lines 358-660): astra/Hearthwork-G2.md, sha 416cb3ee...; fix checked in checks/m2 (G130)
  G3 (lines 661-940): astra/Hearthwork-G3.md, sha 92d58e55...; fixes checked in checks/m3 (G231, G233 r2, G279, G303)
  G4 (lines 941-1202): astra/Hearthwork-G4.md, sha 0dd2c98e...; fix checked in checks/m4 (G402 r2)
  G5 (lines 1203-1540): astra/Hearthwork-G5.md, sha f9f57834...; fix checked in checks/m5 (G483)
  G6 (lines 1541-2125, to the end): astra/Hearthwork-G6.md, sha bc77ec80...; no fixes yet. Ten lists and templates
     still read below Human High (G540, G586, G608, G611, G613, G618, G624, G641, G647, G651): Pangram's web credits
     ran out (checks-g6/VERIFIED.md)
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
g3 = fix(load("Hearthwork-G3.md", "92d58e55"), [
    ("You could tell a baby how well they were doing till you were blue in the face and they’d still need to be picked up.",
     "You could tell a baby how well they were doing all day long and they’d still need to be picked up."),
    ("Remember the locator from Session 5? If you’re still stuck after you’ve figured out who’s doing the talking, try asking *“How old does this part feel?”* It might surprise you to find out you’re about seven when you fall apart over money and only three when you go silent in a fight. Maybe the one who’s been keeping everybody in the room comfortable is twelve. I doubt you’d do any of your three jobs as a parent quite the same way with all three of them.",
     "If you’re still stuck after you’ve used the locator from Session 5 to figure out who’s doing the talking, try asking *“How old does this part feel?”* It might surprise you to find out you’re about seven when you fall apart over money, only three when you go silent in a fight and twelve when you’re keeping everybody in the room comfortable. I doubt you’d nurture, protect or guide the seven-year-old, the three-year-old and the twelve-year-old in you quite the same way."),
    ("What they did was wrong and they still have to answer for it, legally too.",
     "What they did was wrong and they still have to answer for it, in court if it comes to that."),
    ("Thank the person and close. If you’d like to offer an affirmation at the end, tell them what you noticed and keep your recommendations to yourself.",
     "Then the committee thanks you and closes. As a committee member, if you’d like to offer an affirmation at the end, tell them what you noticed and keep your recommendations to yourself.")])
g4 = fix(load("Hearthwork-G4.md", "0dd2c98e"), [
    ("I can’t give a shared AI your part of the session and even with my own I leave out",
     "I can’t give an AI anybody else’s part of the session and even with my own I leave out")])
g5 = fix(load("Hearthwork-G5.md", "f9f57834"), [
    ("In [Forum](https://www.tamera.org/forum/) the people in the circle leave you all that room in the middle for a reason. When it’s your turn as *protagonist*, the facilitator may notice",
     "In [Forum](https://www.tamera.org/forum/) everybody sits around an open space and when it’s your turn as *protagonist* you go out into the middle. The facilitator may notice")])
g6 = fix(load("Hearthwork-G6.md", "bc77ec80"), [])
assert orig[116] == "# Hearthwork for Groups and Communities" and orig[355] == "---"
assert orig[357].startswith("## Part 1") and orig[660].startswith("### Session 6") and orig[940].startswith("### Session 9")
assert orig[1202].startswith("### Working with Difficult Patterns") and orig[1540].startswith("## Part 5")
out = "\n".join(orig[:116]) + "\n" + g1 + "\n\n" + g2 + "\n\n" + g3 + "\n\n" + g4 + "\n\n" + g5 + "\n\n" + g6 + "\n"
open(os.path.join(D, "GROUPS-BEFORE-RESTORE.md"), "w", encoding="utf-8").write(out)
print(hashlib.sha256(out.encode()).hexdigest(), len(out.split()))
