#!/usr/bin/env python3
"""apply_h93c.py - turn 93: the integration list (B270), four tries, the last Human High 60w (9c20f1f4).

The lineage's path, which is the turn's second finding: AI Low 29 + AI High 54 (catalogue phrasing) -> AI Low 72
(phrasing fixed, but all three entries opened the same way) -> Human Low 50 + Human Low 25 (openings varied, still
three sentences the reader holds open) -> Human High 60 (each entry one clause plus its offerings).
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
NEW = (ART / 'humanize/h91-20261201/TEST-b270d.txt').read_text(encoding='utf-8').strip()

md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by_id = {b['id']: b for b in blocks}
old = by_id['B270']['md'].strip()
assert md.count(old) == 1, 'B270 is not in the guide as expected'
md = md.replace(old, NEW, 1)
MD.write_text(md, encoding='utf-8')
by_id['B270']['md'] = NEW
by_id['B270']['text'] = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', NEW).replace('**', '')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied B270')
