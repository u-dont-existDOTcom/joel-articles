#!/usr/bin/env python3
"""apply_h93b.py - turn 93: the directories entry (B266) and the U.S. crisis list (B268), his four moves applied.

His six checks of 2026-12-02 showed a resource list can read Human: what read AI was the construction of the sentences,
not the list form (lesson 2026-12-02-2030-bad-trips). These two blocks are rewritten with the same moves - the clause
opens on the reader's case, the entry stays in the second person, no connective that answers nothing, and the unit named.

  B266: Human High 46w (https://www.pangram.com/history/1148a048-0d2e-4dcc-b818-3fcd1572d06b), try 2
  B268: Human High 57w (https://www.pangram.com/history/a57bf296-8369-4f12-b00b-6c5601886838), try 2
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
HERE = ART / 'humanize/h91-20261201'

PAIRS = [
 ('B266',
  "- [Find A Helpline](https://findahelpline.com/): a global directory of free helplines, many offering phone, text, "
  "online chat, or WhatsApp. It is not psychedelic-specific, but it can put a human on the other end quickly.",
  (HERE / 'TEST-b266b.txt').read_text(encoding='utf-8').strip()),
 ('B268',
  "- [988 Suicide & Crisis Lifeline](https://988lifeline.org/): U.S. call, text, and chat for suicidal or mental-health "
  "crises.\n- [Crisis Text Line](https://www.crisistextline.org/): U.S. text, chat, and WhatsApp support, with partner "
  "text lines listed for Canada, the UK, and Ireland.",
  (HERE / 'TEST-b268b.txt').read_text(encoding='utf-8').strip()),
]

md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by_id = {b['id']: b for b in blocks}
for bid, old, new in PAIRS:
    assert md.count(old) == 1, '%s: not in the guide as expected' % bid
    assert by_id[bid]['md'].strip() == old, '%s: not the block this script expects' % bid
    md = md.replace(old, new, 1)
    by_id[bid]['md'] = new
    by_id[bid]['text'] = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', new).replace('**', '')
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied B266 and B268')
