#!/usr/bin/env python3
"""apply_h113.py - his round-68 answers (turn 113; his export of 2026-12-07 22:31 local).

  1. BRAIN-MERGE, "a change "I give" to "I'd give"": step 4 of "My Brain Feels Damaged".
  2. ALONE-TEACH, his own version of the whole section, word for word, heading included ("Alone at 3 in the morning").
     His check of it: Human, High 184 in one window (68317008). Mine on it: the triage app's link and the note's bold, as
     they were; "Systema breathing" linked to its heading; "warm line" linked to Who to Contact; "human-anchor script"
     linked to the section that holds it.
  --check prints what would change without writing.
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
H = "### Alone at 3 in the morning"
P1 = ('The [triage app](https://ibogaqueen.com/1625-2/) has the stripped-down plan for when you find yourself in an overly '
      'intense altered state late at night with nobody around to help. Basically, start by turning a lamp on (unless it '
      'projects scary shadows on the wall!), putting the car keys out of reach, and maybe even sticking a **"No big actions '
      'until morning"** sign somewhere you\'ll see it.')
P2 = ('You\'ll find you can usually soothe yourself a lot easier than you might imagine. While practicing [Systema '
      'breathing](#§systema-breathing), try this: put one hand on your heart and the other just below it (on your solar '
      'plexus) and say to yourself: "I am a cosmic conduit for energies that need to move. I now effortlessly allow this '
      'feeling to rise and fall, while I love the part of me that feels it."')
P3 = ('If you still need some extra help, dial up a calm friend (wait, that might not work at 3a.m., maybe try a [warm '
      'line](#§who-to-contact)), and if they need a little help to help you, send them the [human-anchor '
      'script](#§get-one-human-anchor).')
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by = {b['id']: b for b in blocks}
ids = [b['id'] for b in blocks]


def setmd(bid, new):
    global md
    old = by[bid]['md']
    assert md.count(old) == 1, (bid, md.count(old))
    md = md.replace(old, new, 1)
    by[bid]['md'] = new
    if by[bid].get('text') is not None:
        by[bid]['text'] = new


lines = by['B144']['md'].split('\n')
assert len(lines) == 7 and lines[3].startswith('4. **I give electrolytes to drink also**')
lines[3] = lines[3].replace('4. **I give electrolytes to drink also**', "4. **I'd give electrolytes to drink also**", 1)
setmd('B144', '\n'.join(lines))
i = ids.index('B271')
assert ids[i:i + 4] == ['B271', 'B272', 'B273', 'R31-ALONE']
old = '\n\n'.join(by[k]['md'] for k in ids[i:i + 4])
assert md.count(old) == 1
md = md.replace(old, '\n\n'.join([H, P1, P2, P3]), 1)
for k, t in zip(ids[i:i + 4], (H, P1, P2, P3)):
    by[k]['md'] = t
    if by[k].get('text') is not None:
        by[k]['text'] = t
if '--check' in sys.argv:
    print("would apply: B144 step 4 \"I'd give\"; B271, B272, B273, R31-ALONE as his version of the section")
    sys.exit(0)
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print("applied: B144 step 4; the section \"Alone at 3 in the morning\" as his version")
