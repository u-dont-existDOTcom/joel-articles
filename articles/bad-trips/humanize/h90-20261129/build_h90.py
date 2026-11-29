"""build_h90.py - turn 84 (2026-11-29, his message of 15:18 UTC: "continue humanizing"), from the guide's blocks at the
turn's start (commit 5c6e3aea). Fixed first so it reads right, then checked (his way: Pangram only once it reads right):
- B224, the bridge from the rescue remedies to Tripsitting Yourself or Others: "those tools" named (the remedies above);
  the list of what's left opened up (fear or grief, an old memory, a sudden certainty about something huge); "somebody"
  said both ways, since the next part is Tripsitting Yourself or Others (way 35). Three tries, none of them the h43 two.
- the Grounding Menu: the "one or two" line with its reason (way 13); the order's point said (meaning last, the room as in
  The First Five Minutes, linked); hands placed as in his Alone at 3 a.m. line ("just under your chest"); Buteyko in plain
  words; the breath-hold warning says why it's there and what to stop for (ways 1, 4, 13); Human says what to do and links
  Get One Human Anchor (way 15); Time says why to remember and what to do with a big decision (ways 13, 21).
  His own lines stay: love becoming practical, the arrows, the lime peel line, Systema, the whisper.
- B312's walking line: "in a safe environment" goes (his rule on "safe": the next line already says where outside is fine).
"""
import json, pathlib, re, subprocess
HERE = pathlib.Path(__file__).resolve().parent
ART = HERE.parents[1]
BL = json.loads(subprocess.run(['git', 'show', '5c6e3aea:articles/bad-trips/GUIDE-SO-FAR-blocks.json'], cwd=ART,
                               capture_output=True, text=True, check=True).stdout)
B = {x['id']: x['md'] for x in BL}
IDS = [x['id'] for x in BL]

B224 = {
 'v1': "Once the body is out of danger and the remedies above have done what they can, what's left is usually in the mind: "
       "fear or grief, an old memory coming back, or a sudden certainty about something huge. You can sit with that yourself, "
       "or have someone sit with you, and the next part is about how to do either.",
 'v2': "Even after the body is out of danger and the remedies above have done what they can, the mind may still be full of "
       "whatever the trip opened up, like fear or grief, old memories, or a sudden certainty about something huge. Then you "
       "need someone to sit with you through it, or to know how to sit with yourself.",
 'v3': "Once the body is stable and the remedies above have done what they can, the fear, grief, memories, certainty or "
       "whatever else the trip opened up still need somebody to sit with them, and that somebody can be you.",
}

NEW = {
 'B295': "Grounding is love becoming practical. Pick one or two things from this menu, for yourself or for the person you're "
         "with, since trying to do all of them would only add to the overwhelm.",
 'B252': "A useful order is **room → body → human → time → meaning**, so sort out the room first, as in "
         "[The First Five Minutes](#§the-first-five-minutes), and leave what it all means for last. Most people want to start "
         "with the meaning, since the experience feels so cosmic, but it's easier to make sense of once the body has calmed "
         "down and some time has passed.",
 'B298': "- Put one hand on your heart and the other on your solar plexus, just under your chest.",
 'B302': "- Exhale longer than you inhale for ten breaths.\n"
         "- Or try Buteyko reduced breathing: breathe softly and slowly through the nose, taking in a little less air than you "
         "want, until you feel a slight hunger for air.\n"
         + B['B302'].split('\n')[2] + "\n"
         "- If a breathing method has you hold your breath, don't push the holds while you're tripping or panicking. And stop "
         "if the fear gets worse, if you get dizzy or have chest pain, or if anything else worries you medically.\n"
         + B['B302'].split('\n')[4],
 'B308': "- When you want to talk it through, look for someone calm (more on that in "
         "[Get One Human Anchor](#§get-one-human-anchor) below). Talking it over with the most reactive person in your life can "
         "make it worse.",
 'B310': "- Remember that these states usually rise, peak, and then change, so what you're feeling now probably won't stay the "
         "same for long.\n"
         "- Write down any big decision you feel you have to make, and leave it for tomorrow.",
}
NEW['B312'] = B['B312'].replace('- Walk slowly with a clear-headed person in a safe environment.', '- Walk slowly with a clear-headed person.')
assert NEW['B312'] != B['B312']
assert B['B302'].split('\n')[2].startswith('- Systema') and B['B302'].split('\n')[4].startswith('- Whisper')


def page(ids, fix=None):
    fix = dict(B, **(fix or {}))
    out = []
    for i in ids:
        if fix[i].startswith('!['):
            continue
        t = re.sub(r'^- ', '', fix[i], flags=re.M)
        out.append(t.lstrip('# ').strip() if t.startswith('#') else t)
    return '\n\n'.join(out)


GM = IDS[IDS.index('B294'):IDS.index('B312') + 1]
TESTS = {'b224-v1': B224['v1'], 'b224-v2': B224['v2'], 'b224-v3': B224['v3'],
         'sec-ground-asis': page(GM), 'sec-ground-fix': page(GM, NEW),
         'p-ground-intro-asis': page(['B295', 'B252']), 'p-ground-intro-fix': page(['B295', 'B252'], NEW),
         'st-ground-breath-fix': page(GM[GM.index('B297'):GM.index('B302') + 1], NEW),
         'p-ground-move-fix': page(['B311', 'B312'], NEW),
         'st-ground-human-time-fix': page(GM[GM.index('B307'):GM.index('B310') + 1], NEW)}

# h90b, after h90a (RESULTS-h90a.json): the breath stretch and the walking line read High; the opening, Human and Time
# read AI. Ways 3 and 6 on the opening (the most-people-but line, reasons that sound wise), 19 and 11 on Time, a generic
# consequence on Human; way 29 on the whisper, which sat after the hold warning, away from the breath items.
OPEN_WORDS = ("Grounding is love becoming practical. You don't have to try everything on this menu, one or two things is plenty.",
              "Go in this order if you can: the room first (see [The First Five Minutes](#§the-first-five-minutes)), then the "
              "body, then a calm person, then time, and the meaning last. People usually want to figure out what it all means "
              "right away, since it feels so cosmic, but that can wait till you've slept.")
OPEN_ARROWS = (OPEN_WORDS[0], "A useful order is **room → body → human → time → meaning**. People usually want to figure out what "
               "it all means right away, since it feels so cosmic, but that can wait till you've slept.")
_br = NEW['B302'].split('\n')
NEW2 = dict(NEW)
NEW2['B302'] = '\n'.join([_br[0], _br[1], _br[2], _br[4], _br[3]])
NEW2['B304'] = B['B304'].replace('- Use familiar music when possible.', '- Use music the person already knows and likes, if you can.')
NEW2['B308'] = ("- If you want to talk it through, find someone calm (see [Get One Human Anchor](#§get-one-human-anchor) below), "
                "since the most reactive person in your life can get you even more worked up.")
NEW2['B310'] = ("- Remember it won't feel like this forever: these states usually rise, peak and then change.\n"
                "- If you feel you have to make a big decision, write it down and leave it for tomorrow.")
assert NEW2['B304'] != B['B304'] and _br[4].startswith('- Whisper') and _br[3].startswith('- If a breathing')
W = dict(NEW2, B295=OPEN_WORDS[0], B252=OPEN_WORDS[1])
A = dict(NEW2, B295=OPEN_ARROWS[0], B252=OPEN_ARROWS[1])
TESTS2 = {'p-ground-intro-fix2': page(['B295', 'B252'], W), 'p-ground-intro-arrows': page(['B295', 'B252'], A),
          'st-ground-breath-fix2': page(GM[GM.index('B297'):GM.index('B302') + 1], NEW2),
          'p-ground-music-fix': page(['B303', 'B304'], NEW2),
          'p-ground-human-fix2': page(['B307', 'B308'], NEW2), 'p-ground-time-fix2': page(['B309', 'B310'], NEW2),
          'sec-ground-fix2': page(GM, W), 'sec-ground-fix2-arrows': page(GM, A)}

# h90c, after h90b (RESULTS-h90b.json): the section read Human, Human, Music and Time High by themselves; the opening by
# itself still AI (High 53 on the order and its most-people-but line). His love line made concrete with two things from
# the menu (way 21); the order said as his, with the reason for meaning last taken from his own panic-loop paragraph in
# The First Five Minutes (way 13), not "it can wait"; the whisper tied to the breath it's listed under.
OPEN3 = ("Grounding is love becoming practical, like a hand on your heart or the smell of a lime peel. You don't have to try "
         "everything on this menu, one or two things is plenty.",
         "I'd start with the room (see [The First Five Minutes](#§the-first-five-minutes)), then the body, a calm person and "
         "time, and leave what it all means for last. The experience feels so cosmic that most people want to make sense of it "
         "right away, but interpreting it while you're still panicking is how people end up in a panic loop.")
OPEN3B = (OPEN_WORDS[0], OPEN3[1])
NEW3 = dict(NEW2)
NEW3['B302'] = NEW2['B302'].replace('- Whisper: "This is a wave.', '- As you breathe out, whisper: "This is a wave.')
assert NEW3['B302'] != NEW2['B302']
C = dict(NEW3, B295=OPEN3[0], B252=OPEN3[1])
TESTS3 = {'p-ground-intro-fix3': page(['B295', 'B252'], C), 'p-ground-intro-fix3b': page(['B295', 'B252'], dict(NEW3, B295=OPEN3B[0], B252=OPEN3B[1])),
          'p-ground-breath-fix3': page(['B301', 'B302'], NEW3), 'sec-ground-fix3': page(GM, C)}

# h90d, after h90c (RESULTS-h90c.json): the love line with its two examples read Human (Low 18); "You don't have to try
# everything on this menu" read AI Low 16 twice (a model's reassurance); the order paragraph AI High 60 in its third
# wording: still a most-people-but line (way 3), and "one or two" against an order of four steps (way 17: the opening said
# both). Now: one or two "things like that", the order for when you're not sure which, meaning last with his panic loop
# as the reason and no contrast. The whisper read Medium 19 by itself: joined to the long exhale it goes with.
OPEN4 = ("Grounding is love becoming practical, like a hand on your heart or the smell of a lime peel, and one or two things "
         "like that from this menu are usually plenty.",
         "If you're not sure which to pick, go in this order: the room first (see [The First Five Minutes]"
         "(#§the-first-five-minutes)), then the body, a calm person, and time. What it all means can wait till last. Trying to "
         "figure that out while you're still panicking, just because it all feels so cosmic, is how people end up in a panic loop.")
_b3 = NEW3['B302'].split('\n')
assert _b3[0] == '- Exhale longer than you inhale for ten breaths.' and _b3[3].startswith('- As you breathe out, whisper:')
NEW4 = dict(NEW3)
NEW4['B302'] = '\n'.join(['- Exhale longer than you inhale for ten breaths, and as you breathe out, whisper: "This is a wave. '
                          'I can love the part of me that feels it."', _b3[1], _b3[2], _b3[4]])
D = dict(NEW4, B295=OPEN4[0], B252=OPEN4[1])
TESTS4 = {'p-ground-intro-fix4': page(['B295', 'B252'], D), 'p-ground-breath-fix4': page(['B301', 'B302'], NEW4),
          'sec-ground-fix4': page(GM, D)}

# h90e, after h90d (RESULTS-h90d.json): the order paragraph AI High in all four wordings (92, 53, 60, 62): it names
# categories, not things to do (way 21). Now the order as acts (settle the body, find a calm person, give it time);
# in parallel, only its two ends (room first, meaning last) to see whether the middle is what reads AI. The whisper's
# second sentence Medium 10: "something like" and one sentence. Time's three-part wave (way 19) said as a build to a
# peak; the walking line, short after its cut (way 18), joined to going outside.
OPEN5 = (OPEN4[0], "Whatever you pick, sort out the room first, as in [The First Five Minutes](#§the-first-five-minutes), then "
         "settle the body, find a calm person and give it time, and leave what it all means for last. Trying to figure that out "
         "while you're still panicking, just because it all feels so cosmic, is how people end up in a panic loop.")
OPEN5B = (OPEN4[0], "Whatever you pick, sort out the room first, as in [The First Five Minutes](#§the-first-five-minutes), and "
          "leave what it all means for last. Trying to figure that out while you're still panicking, just because it all feels "
          "so cosmic, is how people end up in a panic loop.")
NEW5 = dict(NEW4)
NEW5['B302'] = NEW4['B302'].replace('whisper: "This is a wave. I can love the part of me that feels it."',
                                    'whisper something like "This is a wave, and I can love the part of me that feels it."')
NEW5['B310'] = NEW2['B310'].replace("Remember it won't feel like this forever: these states usually rise, peak and then change.",
                                    "Remember it won't feel like this forever, since these states usually build to a peak and then change.")
NEW5['B312'] = NEW['B312'].replace('- Walk slowly with a clear-headed person.\n- Going outside can help too,',
                                   '- Walk slowly with a clear-headed person. Going outside can help too,')
for k in ('B302', 'B310', 'B312'):
    assert NEW5[k] != NEW4[k], k
TESTS5 = {'p-ground-intro-fix5': page(['B295', 'B252'], dict(NEW5, B295=OPEN5[0], B252=OPEN5[1])),
          'p-ground-intro-ends': page(['B295', 'B252'], dict(NEW5, B295=OPEN5B[0], B252=OPEN5B[1])),
          'p-ground-breath-fix5': page(['B301', 'B302'], NEW5), 'p-ground-time-fix3': page(['B309', 'B310'], NEW5),
          'p-ground-move-fix2': page(['B311', 'B312'], NEW5)}

# h90f, after h90e: Breath, Time and the walking list read High by themselves. The opening read AI in all six wordings,
# with or without the middle of the order; narrowed to its sentences: the love line by itself, the order sentence by
# itself, the pair without the reason sentence, and the reason sentence by itself.
ORDER5 = OPEN5[1].split(' Trying to figure')[0]
REASON5 = 'Trying to figure' + OPEN5[1].split(' Trying to figure')[1]
TESTS6 = {'n-ground-love': OPEN5[0], 'n-ground-order': ORDER5, 'p-ground-intro-fix6': OPEN5[0] + '\n\n' + ORDER5,
          'n-ground-reason': REASON5}

# h90g, after h90f: the order sentence is what reads AI, a chain of steps in one sentence (way 1), whatever its wording;
# the love line and the reason read Human High alone. The chain broken up: the room in its own sentence, meaning last
# with its reason; fix7 leaves the middle to the menu's own order (body, then Human, then Time), fix7b says it in a
# sentence of its own.
ROOM = "Sort out the room before any of it, as in [The First Five Minutes](#§the-first-five-minutes)."
LAST = ("And whatever you pick, leave what it all means for last, since trying to figure that out while you're still "
        "panicking, just because it all feels so cosmic, is how people end up in a panic loop.")
MID = "After that, the body comes first, then a calm person, then time."
TESTS7 = {'p-ground-intro-fix7': OPEN5[0] + '\n\n' + ROOM + ' ' + LAST,
          'p-ground-intro-fix7b': OPEN5[0] + '\n\n' + ROOM + ' ' + MID + ' ' + LAST}

# h90h-i, after the tell panel on fix5 (panel-opening/PANEL.md; Sonnet and Haiku; Codex not run, refused by this
# session's permission check): every sentence AGREED, and both WHOLE: notes the same, an epigram opener, a reassurance,
# a parallel procedure and a moral-of-the-story closer. Fixed: his line said as his view ("I think of grounding as"),
# no reassurance, the order in sentences of different shapes, the panic loop in the middle and a plain act last.
OPEN8 = ("I think of grounding as love becoming practical. Pick one or two things from this menu once you've sorted out the "
         "room (see [The First Five Minutes](#§the-first-five-minutes)).",
         "Start with the body, and bring in a calm person once it's settled a bit, then give it time. Trying to work out what it "
         "all means while you're still panicking can get you stuck in a panic loop, so leave that until you've slept.")
TESTS8 = {'p-ground-intro-fix8': page(['B295', 'B252'], dict(NEW5, B295=OPEN8[0], B252=OPEN8[1]))}

if __name__ == '__main__':
    for k, v in TESTS8.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')
    for k, v in TESTS7.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')
    for k, v in TESTS6.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')
    for k, v in TESTS5.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')
    for k, v in TESTS4.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')
    for k, v in TESTS3.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')
    for k, v in TESTS2.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')
    for k, v in TESTS.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')
