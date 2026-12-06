#!/usr/bin/env python3
"""apply_h106.py - B327 as he checked it (turn 106; his message of 2026-12-06 17:09 local, "i fixed it").

  His check: https://www.pangram.com/history/419eae42-b731-42b8-b61f-75fc21d2a768 (Human, 86 words: High 32 and High 49;
  "1. Have I slept?" Medium 4, "2." Low 1). Word for word, with the bold the guide gives the first question restored.
  As applied it reads the same by itself (6e176c58). In its section it reads AI under the label and beside B324
  (RESULTS-H106.md); his two sentences read High 81 there as prose, which is on his questions page (item 10).
"""
import json, pathlib

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
NEW = (ART / 'humanize/h91-20261201/TEST-b327his.txt').read_text(encoding='utf-8').strip()
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by = {b['id']: b for b in blocks}
old = by['B327']['md'].strip()
assert md.count(old) == 1
MD.write_text(md.replace(old, NEW, 1), encoding='utf-8')
by['B327']['md'], by['B327']['text'] = NEW, NEW.replace('**', '')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied B327')
