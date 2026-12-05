#!/usr/bin/env python3
"""apply_h102.py - B406, a fresh writer's version from his fixes in full plus one edit (turn 102).

  B406: TEST-b406x1b.txt. Version x1 read Human High 58 / Medium 25 (8aca5f90); one edit to its last sentence read
        Human High 84 (30e5008f); second check with the paragraph and heading before it, Human High 136 (a7558471).
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
H = ART / 'humanize/h91-20261201'
NEW = {'B406': (H / 'TEST-b406x1b.txt').read_text(encoding='utf-8').strip()}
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
print('applied B406')
