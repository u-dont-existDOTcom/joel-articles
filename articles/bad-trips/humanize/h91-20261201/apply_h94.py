#!/usr/bin/env python3
"""apply_h94.py - turn 94: his ICEERS point, in the entry that already passed.

His message of 2026-12-02 21:02 local: "ICEERS has trained professionals, we can mention them, they give 6 free consults
for integration." The mention is in. The number is not six: ICEERS's own page says the service is free up to a total of
5 sessions, "conducted by trained professionals with ample expertise in the field"
(https://www.iceers.org/en/support-and-integration/), so five stays and the difference goes to him.

  Human High 63w (https://www.pangram.com/history/15ea3524-efb6-4931-b03a-5a47b6873032), checked because the words changed.
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
NEW = (ART / 'humanize/h91-20261201/TEST-b270e.txt').read_text(encoding='utf-8').strip()

md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by_id = {b['id']: b for b in blocks}
old = by_id['B270']['md'].strip()
assert md.count(old) == 1
md = md.replace(old, NEW, 1)
MD.write_text(md, encoding='utf-8')
by_id['B270']['md'] = NEW
by_id['B270']['text'] = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', NEW).replace('**', '')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied B270 with his ICEERS point')
