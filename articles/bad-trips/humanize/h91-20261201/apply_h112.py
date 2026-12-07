#!/usr/bin/env python3
"""apply_h112.py - his round-67 answer BRAIN-ORDER, approved (turn 112; his export of 2026-12-07 20:21 local).

  "My Brain Feels Damaged" goes in the order a helper acts: the five steps (B144) move up to follow the opening (B103),
  and the bleed caution (B106) goes before the evidence paragraph (B105). No word changes. Tested in turn 111: the
  first half reads Human with every window High (2e4d4a8e), the second half High 386 in one window (a6d10942).
  --check prints what would change without writing.
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by = {b['id']: b for b in blocks}
ids = [b['id'] for b in blocks]
OLD = ['B103', 'B104', 'R38-BRAIN-LIST', 'R38-BRAIN-2', 'B105', 'B106', 'B144']
NEW = ['B103', 'B144', 'B104', 'R38-BRAIN-LIST', 'R38-BRAIN-2', 'B106', 'B105']
i = ids.index('B103')
assert ids[i:i + 7] == OLD, ids[i:i + 7]
old = '\n\n'.join(by[k]['md'] for k in OLD)
assert md.count(old) == 1
if '--check' in sys.argv:
    print('would move: B144 after B103; B106 before B105')
    sys.exit(0)
md = md.replace(old, '\n\n'.join(by[k]['md'] for k in NEW), 1)
blocks[i:i + 7] = [by[k] for k in NEW]
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: B144 after B103; B106 before B105')
