#!/usr/bin/env python3
"""apply_h99.py - his B291 and B293, word for word, from his checks of 2026-12-05 02:17 local.

  B291 (84 words, Human 0%, one window): https://www.pangram.com/history/15a8c40e-9f15-48d0-921f-0246384f9caa
  B293 (46 words, Human 0%, one window): https://www.pangram.com/history/29f98727-75d4-4f28-8e87-0bbaa0acce80
What each change fixed is in HIS-MESSAGE-20261205-0217.md.
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
H = ART / 'humanize/h91-20261201'
NEW = {'B291': (H / 'TEST-b291-his.txt').read_text(encoding='utf-8').strip(),
       'B293': (H / 'TEST-b293-his.txt').read_text(encoding='utf-8').strip()}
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
print('applied his B291 and B293')
