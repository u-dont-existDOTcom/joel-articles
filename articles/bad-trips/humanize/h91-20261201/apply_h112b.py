#!/usr/bin/env python3
"""apply_h112b.py - his comment on round 67's card BRAIN-ORDER (turn 112): "don't you think it's kinda weird how i'm
explaining dmso twice right there? can we make this more organized like merging the info on the remedies from fist para
into the steps", and his note in the same comment on which remedies suit which substances.

  1. "My Brain Feels Damaged": the opening keeps its first sentence; its remedy sentences go into the steps, word for
     word but for the joins: "I usually know within about a minute whether it is helping" ends the DMSO step; the humic
     acid caveat ("It can help a lot, in my experience, but I'm still collecting data from others") goes into a step of
     its own for the things to smell, with one sentence from his note ("I find these work much better with ..."); "I give
     electrolytes to drink also ..." is a step. "DMSO is my first immediate remedy while I ask what the symptoms actually
     are" is dropped: steps 1 and 2 say it. "ask them what they're actually feeling" follows the DMSO step. Seven steps.
     Tested: every step High alone (093e63b4) and in the section (ad80c828).
  2. His note is the first paragraph of "Too Intense? Stabilizers", word for word; capitals, spacing and links mine.
     Tested: High 115 alone (6332011b), High 276 in the section's opening (f25759db).

  --check prints what would change without writing.
"""
import json, pathlib, subprocess, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
NEW = json.loads((ART / 'humanize/h91-20261201/NEW-h113.json').read_text(encoding='utf-8'))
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


assert by['B103']['md'].startswith(NEW['OPEN']) and ids.index('B144') == ids.index('B103') + 1
setmd('B103', NEW['OPEN'])
assert len(by['B144']['md'].split('\n')) == 5
setmd('B144', '\n'.join(NEW['STEPS']))
at = by['B180']['md'] + '\n\n' + by['B180a']['md']
assert md.count(at) == 1 and ids.index('B180a') == ids.index('B180') + 1 and 'T112-STAB' not in by
md = md.replace(at, by['B180']['md'] + '\n\n' + NEW['STAB'] + '\n\n' + by['B180a']['md'], 1)
blocks.insert(ids.index('B180') + 1, {'id': 'T112-STAB', 'kind': 'p', 'md': NEW['STAB'], 'text': None})
if '--check' in sys.argv:
    print('would apply: B103 to its first sentence, B144 as seven steps, T112-STAB new after B180')
    sys.exit(0)
WHERE = 'articles/bad-trips/review/r67/ANSWERS-R67-20261207-2021.json, turn 112'
r = subprocess.run([sys.executable, 'tools/humanization/apply_gate.py', str(ART / 'humanize/pangram-ledger.jsonl'),
                    '--text', NEW['STAB'], '--owner-card', 'BRAIN-ORDER (round 67), his comment',
                    '--owner-words', 'his own note, word for word: "i find that a number of my remedies, like smelling creatine, b-12, humic/fulvic acid, work much better with ayahuasca/loveyhuasca/dmt/5-meo-dmt than with shrooms, iboga, or lsd ..."',
                    '--owner-where', WHERE], capture_output=True, text=True)
print((r.stdout + r.stderr).strip()[-200:])
if r.returncode:
    sys.exit('apply_gate.py refused his note')
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: B103 one sentence; B144 seven steps; T112-STAB new')
