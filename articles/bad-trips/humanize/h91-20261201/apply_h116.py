#!/usr/bin/env python3
"""apply_h116.py - his round-71 answers (turn 116; his export of 2026-12-08 12:57 local).

HEAD-FIT, answered "a": the helper section's heading is "Anchoring, Not Guruing" (his "Help by Anchoring, Not Guruing" was
cut off in the contents sidebar).

NORASH, revised: his own version of "No Rash Actions", word for word, with the link and the lock sentence's bold put back.
- B316: the first paragraph of the card, which he kept.
- B317: one paragraph, the lock and what to do with it ("... Write it down so it's out of your head, and then get some
  sleep. Tomorrow you can go back over it with a grounded person once your head is clear."). B319 is in it and goes.
- B320, the experience-content paragraph, goes (the card's cut, which his version keeps).
- B321: "That goes double for anything that would harm someone (including yourself), or that the other person hasn't
  consented to." The sentence naming murder and the rest is his cut: "it sounds like you're saying it might be ok
  tomorrow to murder someone".
- B318, his list of don'ts, was not in the box he edited. His three paragraphs stay together as he checked them (Human,
  High 117 in one window, b08985a6) and the list follows them; round 72's card LIST-WHERE asks where he wants it.
--check prints what would change without writing.
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
HEAD = '## Anchoring, Not Guruing'
P1 = ("When you're in an intense altered state, whatever you just saw can feel urgent, like you have to act on it right "
      "now. More likely the urgency is part of the state, and a quick test is whether you can still question the thought "
      "(more on that in [If the Trip Feels Amazing](#§if-the-trip-feels-amazing)).")
P2 = ("**So put yourself on an action lock, and don't do anything life-changing for 24–72 hours.** Write it down so it's "
      "out of your head, and then get some sleep. Tomorrow you can go back over it with a grounded person once your head "
      "is clear.")
CAUT = ("That goes double for anything that would harm someone (including yourself), or that the other person hasn't "
        "consented to.")
blocks = json.loads(BL.read_text(encoding='utf-8'))
assert MD.read_text(encoding='utf-8') == '\n\n'.join(b['md'] for b in blocks) + '\n'
by = {b['id']: b for b in blocks}
ids = [b['id'] for b in blocks]
assert by['B279']['md'].strip() == '## Help by Anchoring, Not Guruing'
i = ids.index('B315')
assert ids[i:i + 8] == ['B315', 'B316', 'B317', 'B318', 'B319', 'B320', 'B321', 'B322'], ids[i:i + 8]
assert by['B316']['md'].startswith('An intense altered state can make everything feel final, cosmic, and urgent')
assert by['B318']['md'].startswith('Until you have slept and eaten, maybe don\'t drive')
assert by['B320']['md'].startswith('Treat trip content first as **experience-content**')
if '--check' in sys.argv:
    print('would apply: B279 "%s"; B316, B317 (with B319 in it), B321 his; B319 and B320 gone; B318 after B321' % HEAD)
    sys.exit(0)
by['B279']['md'], by['B316']['md'], by['B317']['md'], by['B321']['md'] = HEAD, P1, P2, CAUT
new = blocks[:i] + [by[k] for k in ('B315', 'B316', 'B317', 'B321', 'B318')] + blocks[i + 7:]
assert len(new) == len(blocks) - 2 and new[i + 5]['id'] == 'B322'
MD.write_text('\n\n'.join(b['md'] for b in new) + '\n', encoding='utf-8')
BL.write_text(json.dumps(new, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: his heading choice; his No Rash Actions, his list after his three paragraphs')
