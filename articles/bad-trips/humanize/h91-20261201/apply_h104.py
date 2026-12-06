#!/usr/bin/env python3
"""apply_h104.py - "Abuse Memories Surface?" as he checked it (turn 104; his message of 2026-12-06 15:24 local).

  The section is my gn8 of turn 103 with his two fixes of 5b, word for word as his check has it
  (https://www.pangram.com/history/02494ec5-733f-478e-b4d4-52ecab114184, Human, one High window of 384 words, with the
  paragraph before it), the links and the label's bold restored, and his one doubled space ("specialist  (the") made
  single. As applied it reads the same (049e8485, one High window of 384); each paragraph alone reads High:
  B406 135 (8bcfec07), B408 140 (ac438957), B409 53 (3c09f7ea). He approved the 1990s reference (5a "fine") and the cut
  of "You don't have to decide tonight." (5c "yeah that's cookie cutter therapy speak").
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
H = ART / 'humanize/h91-20261201'
NEW = {'B406': (H / 'TEST-b406g3.txt').read_text(encoding='utf-8').strip(),
       'B408': (H / 'TEST-b408his.txt').read_text(encoding='utf-8').strip(),
       'B409': (H / 'TEST-b409md.txt').read_text(encoding='utf-8').strip()}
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
print('applied', ', '.join(NEW))
