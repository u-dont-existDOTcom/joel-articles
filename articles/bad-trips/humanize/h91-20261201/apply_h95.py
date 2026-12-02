#!/usr/bin/env python3
"""apply_h95.py - the edit search's first two winners in this lane (R-edit-search, round 1, 2026-12-02).

  B333: "Some people believe they deserve suffering" -> "Some people think they deserve to suffer"
        (search: https://www.pangram.com/history/70815b02-27d6-40c8-9ea8-b7ea0de44d7f; second check Human High 42,
         https://www.pangram.com/history/3f40fab7-505b-444c-9a6f-72605b332709)
  B380: "There's hunger and ache in it" -> "There's a hunger and an ache to it"
        (search: https://www.pangram.com/history/8d4224fd-4bfb-4de1-86d3-5585cec4ecd6; second check Human High 56,
         https://www.pangram.com/history/e3242e43-b276-4ae4-bfa1-d12b933adfcd)
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
EDITS = [('B333', 'Some people believe they deserve suffering', 'Some people think they deserve to suffer'),
         ('B380', "There's hunger and ache in it", "There's a hunger and an ache to it")]

md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by_id = {b['id']: b for b in blocks}
for bid, old, new in EDITS:
    block = by_id[bid]['md']
    assert block.count(old) == 1 and md.count(block) == 1, bid
    nb = block.replace(old, new, 1)
    md = md.replace(block, nb, 1)
    by_id[bid]['md'] = nb
    by_id[bid]['text'] = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', nb).replace('**', '')
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied B333 and B380')
