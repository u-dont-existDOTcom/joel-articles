#!/usr/bin/env python3
"""apply_h101.py - his B278, word for word, from his check of 2026-12-05 18:00 local, with the guide's link on
"crisis line" kept (#§who-to-contact): Pangram reads the words, not the link, and his check is of the words.

  B278 (73 words, Human High, one window): https://www.pangram.com/history/6cce2a8e-2d18-440f-ba86-8f08a61aa613
What it fixed is in HIS-MESSAGE-20261205-1800.md.
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
H = ART / 'humanize/h91-20261201'
NEW = {'B278': (H / 'TEST-b278-his.txt').read_text(encoding='utf-8').strip()}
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
print('applied his B278')
