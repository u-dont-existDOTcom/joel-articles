#!/usr/bin/env python3
"""apply_h97.py - REVERTED for R31-ALONE right after: it is his own version (OWNER-EDITS r31-method-where, a
`must_contain` string the lock list did not read), so "While you wait" stays. Only B330b stands.

Originally: two near misses finished by the edit search's second round (R-edit-search), each held on a second check.

  R31-ALONE: "While you wait" -> "As you wait" (his locked words "the other on your solar plexus just under your chest",
             keep-as-is K24, untouched). Second check Human High 41: https://www.pangram.com/history/6dd417d4-d14e-4818-bb75-e51f60427996
  B330b: round 1 "might create unhelpful feedback loops" -> "could set off unhelpful feedback loops", round 2 "only makes it
         heavier" -> "only makes the experience heavier" (his locked "or how hard you pushed a practice." untouched).
         Second check Human High 110: https://www.pangram.com/history/b06b1c0b-20cc-497e-9e4f-adeef1c95386
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
H = ART / 'humanize/h91-20261201'
NEW = {'R31-ALONE': (H / 'TEST-r31e.txt').read_text(encoding='utf-8').strip(),
       'B330b': (H / 'TEST-b330e.txt').read_text(encoding='utf-8').strip()}
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by_id = {b['id']: b for b in blocks}
for bid, new in NEW.items():
    old = by_id[bid]['md'].strip()
    assert md.count(old) == 1, bid
    md = md.replace(old, new, 1)
    by_id[bid]['md'] = new
    by_id[bid]['text'] = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', new).replace('**', '')
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied R31-ALONE and B330b')
