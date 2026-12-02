#!/usr/bin/env python3
"""apply_h97b.py - two AI Low paragraphs taken to Human High by the edit search in two rounds, each held on a second check.

  B384: "without demanding their return." -> "without demanding that they come back." (round 1, off AI),
        "and exiled parts." -> "and exiled parts of you." (round 2). Second check Human High 51:
        https://www.pangram.com/history/bbb233fb-e3cb-4d1c-87bc-d0d2ba46fc4a
  R37-CHEST-2: "Keep in mind that" -> "Remember that" (round 1), "if the pain fades" -> "if you feel the pain fade"
        (round 2). Second check Human High 26: https://www.pangram.com/history/77cc8329-544b-4a0b-8758-8ee4361a883e
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
H = ART / 'humanize/h91-20261201'
NEW = {'B384': (H / 'TEST-b384e.txt').read_text(encoding='utf-8').strip(),
       'R37-CHEST-2': (H / 'TEST-r37c2e.txt').read_text(encoding='utf-8').strip()}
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
print('applied B384 and R37-CHEST-2')
