#!/usr/bin/env python3
"""apply_h98.py - two near misses finished by the edit search's third round, each held on a second check.

  B437: "If somebody is actively in trouble, use the triage app first. The resources below come afterward." ->
        "If somebody is in trouble right now, use the triage app first, then go to the resources below."
        Second check Human High 18: https://www.pangram.com/history/d5d7e02a-55bb-4bac-a851-cda1e012d173
  B165: "I consider nausea caused by an excessive psychedelic dose acting on" ->
        "I consider whether the nausea is from an excessive psychedelic dose that's acting on"
        Second check Human High 28: https://www.pangram.com/history/5b32f932-86dd-4eea-b81a-99d293e8285f
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
H = ART / 'humanize/h91-20261201'
NEW = {'B437': (H / 'TEST-b437e.txt').read_text(encoding='utf-8').strip(),
       'B165': (H / 'TEST-b165f.txt').read_text(encoding='utf-8').strip()}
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
print('applied B437 and B165')
