#!/usr/bin/env python3
"""apply_h96.py - B316 (the opening of No Rash Actions), two single edits from the edit search on paragraphs that read AI.

  round 1: "state, and acting on it isn't safe." -> "state. It isn't safe to act on the urgency."  (AI High 41 to Human Low 23 + Medium 20)
  round 2: "and it might feel like" -> "and you might feel like"  (Human High 43)
  second check: Human High 43, https://www.pangram.com/history/fc03d206-41d8-4016-b175-f36d105f3276
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
NEW = (ART / 'humanize/h91-20261201/TEST-b316f.txt').read_text(encoding='utf-8').strip()
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by_id = {b['id']: b for b in blocks}
old = by_id['B316']['md'].strip()
assert md.count(old) == 1
MD.write_text(md.replace(old, NEW, 1), encoding='utf-8')
by_id['B316']['md'] = NEW
by_id['B316']['text'] = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', NEW).replace('**', '')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied B316')
