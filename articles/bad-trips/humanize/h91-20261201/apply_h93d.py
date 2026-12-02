#!/usr/bin/env python3
"""apply_h93d.py - turn 93: the section's opening (B262), my first sentence only; his second is untouched.

Try 1 checked it as it stands: Human Medium 11 (my sentence) and Human High 12 (his, OWNER-EDITS r14-contact-plain,
d9ca34ea). Try 2 made my sentence terser and merged the windows, taking his down with it (Human Low 25, 993852a9), so
it was dropped. Try 3 is in: Human High 37, one window
(https://www.pangram.com/history/b809abfb-7192-45d7-b62a-77588ccfdf94). With it, every block of Who to Contact reads
Human High.
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
NEW = (ART / 'humanize/h91-20261201/TEST-b262c.txt').read_text(encoding='utf-8').strip()
HIS = 'Their hours and services change, and some only work in one country.'
assert HIS in NEW, 'his sentence must stay word for word'

md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by_id = {b['id']: b for b in blocks}
old = by_id['B262']['md'].strip()
assert md.count(old) == 1, 'B262 is not in the guide as expected'
md = md.replace(old, NEW, 1)
MD.write_text(md, encoding='utf-8')
by_id['B262']['md'] = NEW
by_id['B262']['text'] = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', NEW).replace('**', '')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied B262')
