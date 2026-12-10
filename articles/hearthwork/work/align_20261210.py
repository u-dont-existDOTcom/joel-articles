"""Bring Hearthwork in line with the live Inner Child guide (read 2026-12-10, edited 2026-12-04).

Each change: (id, block, old, new, why). Every old string must occur exactly once in its block.
Writes ALIGNED.md from original.md, and ALIGNMENT-CHANGES.json with each change's before/after.
Moves: the peer paragraph (B098) goes after B094, next to the three jobs it borrows from.

usage: python3 -I align_20261210.py ORIGINAL.md ALIGNED.md CHANGES.json
"""
import json
import re
import sys

PAIRS = "https://innerself.love/blog/hearthwork-peer-counseling-pairs-manual/"
GROUPS = "https://innerself.love/blog/hearthwork-peer-counseling-manual-for-groups/"
SOMATIC = "http://somatic.u-dont-exist.com/"

CHANGES = [
    ("A01", "B015",
     "By itself, though, it usually lacks the deliberate repetition and handback that turn borrowed care into adult capacity.",
     "By itself, though, it usually lacks the deliberate repetition, and the handing back of each borrowed piece, that turn borrowed care into adult capacity.",
     "'handback' was used before the article says what it is; said in words here, named later (B090)."),
    ("A02", "B017",
     "Reparenting needs deliberate practice: bilateral journaling, the baby-self practice, somatic work, written vows to the inner child, and self-compassion performed as an actual internal action rather than a pleasant concept.",
     f"Reparenting needs deliberate practice, like journaling with each hand (your other, clumsier hand writes for your little one, and your usual hand answers as the grown-up), looking gently at childhood photos, a simple vow to your little one, and the body work in my [Somatic Therapies guide]({SOMATIC}). Self-compassion has to be something you actually do inside, rather than a pleasant concept.",
     "The guide's names for these practices (Journal With Each Hand, Childhood Photos Gently, Make a Simple Vow); the somatic guide mentioned where the article speaks of the body (Joel, 2026-11-24: the somatic guide should be mentioned in Hearthwork)."),
    ("A03", "B017",
     "I call the bridge *borrowed adulthood*: receive care, observe it, participate, initiate, and gradually internalize it.",
     "I call the bridge *borrowed adulthood*: somebody does one part of the adult role with you or for you at first, while you feel what that’s like and watch how they do it. Then you try one small piece yourself while they still help with the rest, and over time more and more of it is yours.",
     "The guide's account of borrowed adulthood (Five Stages; Borrowed Adulthood) in place of the five-verb list."),
    ("A04", "B017",
     "The pairs manual gives enough to begin.",
     f"The [pairs manual]({PAIRS}) gives enough to begin.",
     "First mention of the pairs manual, which the article hadn't linked or introduced yet."),
    ("A05", "B020",
     "The manuals are at [hearthwork.u-dont-exist.com](https://hearthwork.u-dont-exist.com/).",
     f"The manuals are free, one [for pairs]({PAIRS}) and one [for groups]({GROUPS}).",
     "hearthwork.u-dont-exist.com redirects to this post itself (checked 2026-12-10), so the link never reached the manuals."),
    ("A06", "B023",
     "somatic awareness and the body’s window of tolerance,",
     "somatic awareness and the body’s window of tolerance (how much feeling it can take in at once while you stay present),",
     "Term explained where it is first used."),
    ("A07", "B046",
     "use Gendlin Focusing for the preverbal felt sense,",
     "use Eugene Gendlin’s Focusing, which listens to the vague felt sense in the body, for what hasn’t found words yet,",
     "Term explained where it is first used."),
    ("A08", "B058",
     "along with titration and felt-sense work.",
     "along with titration (taking a hard feeling in small doses, so it doesn’t flood you) and felt-sense work.",
     "Term explained where it is first used."),
    ("A09", "B083",
     "Healing eventually requires forgiveness of the people who hurt the inner child and forgiveness of oneself. Anger held indefinitely keeps the wound active and begins organizing the person around it. Forced forgiveness creates spiritual bypassing.",
     "Healing eventually needs forgiveness, of the people who hurt your little one and of yourself, but it can’t be put on a schedule. Forced forgiveness gets you spiritual bypassing, an enlightened-looking act with the wound gone underground, and you don’t have to forgive first to get safe, set boundaries, or hold someone accountable. Resentment held indefinitely, though, keeps the wound active and your little one organized around it.",
     "The guide's Forgiving, Not Forgetting: no schedule, and safety and boundaries don't wait on forgiveness."),
    ("A10", "B084",
     "Legal and relational consequences remain.",
     "Legal and relational consequences remain. Keeping away from them for good can be right too, and you can still forgive them from over there.",
     "The guide's line on forgiving from a distance (Forgiving, Not Forgetting)."),
    ("A11", "B085",
     "Name what you did and its impact.",
     "Own what you did (only what was really yours) and its impact.",
     "The guide's Forgiving Yourself: own only what was really yours."),
    ("A12", "B089",
     "Pair practice and community therefore belong inside the inner pl/ork rather than sitting on top as optional extras.",
     "Pair practice and community therefore belong inside the pl/ork itself (play + work, which is what I call the deeper inner child therapy) rather than sitting on top as optional extras.",
     "pl/ork was used without being introduced; 'inner pl/ork' read like a slip. The guide: 'I call the deeper therapy pl/ork', 'pl/ork (play + work)'."),
    ("A13", "B090",
     "This is where borrowed adulthood belongs. The person receives a narrow adult function, observes it, participates in it, initiates part of it, and gradually internalizes it.",
     "This is where borrowed adulthood belongs, one capacity at a time.",
     "The steps are now said once, in B017; the guide's 'Borrow one capacity at a time' (One Skill at a Time)."),
    ("A14", "B092",
     "—helped me sharpen another point. The inner adult has three roles.",
     "—is the one who pointed out the inner adult’s third job, which I’d left out of my first version. The inner adult has three jobs.",
     "The guide: 'I left it out of the first version of this framework until my friend Key pointed it out as crucial'; 'she added The Guide to make the 3 parental modes'; 'the three grown-up jobs'."),
    ("A15", "B092",
     "The **Guru/Leader** gives direction and connects the child with nature and universe rather than making family, religion, a group, or one relationship the only source of belonging.",
     "The **Guide** chooses what your little one learns and gets to experience, and holds standards the way a good parent would. It also points beyond itself, toward somewhere you belong without giving up being yourself, like nature or existence itself, so family, religion, a group, or one relationship isn’t the only place you belong.",
     "The guide's name and job for the third adult (The Inner Guide; You Belong Everywhere)."),
    ("A16", "B092",
     "Without the Guru/Leader, reparenting can become permissive.",
     "Without the Guide, reparenting can become permissive.",
     "The guide's name."),
    ("A17", "B095",
     "can be protective parts standing between the person and pain they consider dangerous. They belong inside the pl/ork.",
     "can be guards, parts of you trying to protect you from pain they consider dangerous. They belong inside the pl/ork too.",
     "The guide's name for protective parts (guards)."),
    ("A18", "B095",
     "Start with whoever showed up: notice the guard, ask what it fears would happen if it stepped back, and wait.",
     "Start with whoever showed up: ask it what it’s trying to stop, or what it wants, and tell it something like, “I see you. I’m not going to force my way past you. What can we work on together?” Then wait.",
     "The guide's Start With What Shows Up."),
    ("A19", "B096",
     "One protective voice deserves its own name: the *inherited parent*—the internalized caregiver voice formed from how the child was treated. I use *Inner Adult* for the Nurturer, Protector, and Guru you deliberately build, so the distinction matters.",
     "Another voice that may answer first deserves its own name: *the parent you inherited*, the script for treating yourself that you learned from how people treated you growing up. I keep *Inner Adult* for the Nurturer, Protector, and Guide you deliberately build, so the two don’t get mixed up.",
     "The guide's name (The Parent You Inherited) and its third job; the guide keeps this voice apart from the guards, which the old 'One protective voice' merged."),
    ("A20", "B097",
     "The inherited parent can compare",
     "The parent you inherited can compare",
     "The guide's name."),
    ("A21", "B097",
     "No wonder the child doesn’t immediately trust",
     "No wonder your little one doesn’t immediately trust",
     "The guide's warm name for the inner child (Joel's rule: warm names)."),
    ("A22", "B098",
     "The three roles translate outward too. A good peer can lend Nurturer through presence and warmth and Protector through confidentiality, time boundaries, and respect for “no.” The peer does not supply the client’s Guide or decide what the experience means. A carefully timed question can help the client’s own Guide become audible without interpretation, advice, or authority over the answer. Then the roles switch.",
     "The three jobs can be borrowed from a peer, too. When you take turns listening with a good peer, on an equal footing, their warmth and the way they hold space for you are ideal for borrowing the Nurturer role and what that feels like. The Protector role can also be borrowed from the way they keep what you say private, and the way you both stop when the turn’s time is up.\n\nBut they don’t act as your Guide, or decide what your experience means. Maybe they’re thinking, “Oh, I know what this is about,” or “Here’s what you should do.” It’s hard sometimes, but they agree to keep that to themselves during the session. Instead of telling you what to do, they might ask the right question at the right moment so you can hear your own Guide. There’s also no pressure to answer. Then you trade places, and it’s your turn to keep “Here’s what you should do” to yourself.",
     "His own humanized wording from the guide's Hearthwork: Take Turns (read Human in t122), carried whole; first sentence adapted to follow the three jobs. Moved after B094."),
    ("A23", "B101",
     "They become belonging bargains when failing in the arena feels like losing the self.",
     "They become a bargain for your worth when failing in that arena feels like losing yourself.",
     "The guide keeps the worth bargain (human doer) apart from belonging bargains (Belonging Bargains)."),
    ("A24", "B102",
     "The adult’s job is to protect the beginner from the inherited parent’s instant verdict: “We are finding out whether we enjoy this, not proving our worth.”",
     "The first time you’re awkward at it, the parent you inherited may deliver its instant verdict (clumsy, not really the type), and the adult’s job is to stick up for the beginner: “It’s okay if we’re bad at this, nobody’s on trial. We’re just seeing if we like it.”",
     "The guide's Let the Child Be Bad at It, with its line carried."),
    ("A25", "B103",
     "protective parts, the inherited parent,",
     "guards (protective parts), the parent you inherited,",
     "The guide's names."),
    ("A26", "B103",
     "bilateral journaling,",
     "journaling with each hand,",
     "The guide's name."),
    ("A27", "B115",
     "The manuals at [hearthwork.u-dont-exist.com](https://hearthwork.u-dont-exist.com/) discuss this more fully.",
     f"The [pairs]({PAIRS}) and [groups]({GROUPS}) manuals discuss this more fully.",
     "The old link pointed back at this post (see A05)."),
]


def main(src, dst, rec):
    md = open(src, encoding="utf-8").read()
    parts = re.split(r"(?=<!-- B\d{3} -->)", md)
    blocks = {}
    for i, p in enumerate(parts):
        m = re.match(r"<!-- (B\d{3}) -->", p)
        if m:
            blocks[m.group(1)] = i
    done, bad = [], []
    for cid, bid, old, new, why in CHANGES:
        i = blocks[bid]
        n = parts[i].count(old)
        if n != 1:
            bad.append(f"{cid} {bid}: found {n} times")
            continue
        parts[i] = parts[i].replace(old, new)
        done.append({"id": cid, "block": bid, "before": old, "after": new, "why": why})
    if bad:
        print("\n".join(bad))
        sys.exit(1)
    # Move B098 (now two paragraphs) after B094.
    p98 = parts.pop(blocks["B098"])
    j = [k for k, p in enumerate(parts) if p.startswith("<!-- B094 -->")][0]
    parts.insert(j + 1, p98)
    out = "".join(parts)
    # The new second paragraph of B098 gets its own id.
    out = out.replace("the turn’s time is up.\n\nBut they don’t act", "the turn’s time is up.\n\n<!-- B098b -->\nBut they don’t act")
    open(dst, "w", encoding="utf-8").write(out)
    json.dump({"source": src, "moves": [{"block": "B098", "after": "B094", "why": "next to the three jobs it borrows from"}], "changes": done},
              open(rec, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(done)} changes, 1 move -> {dst}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
