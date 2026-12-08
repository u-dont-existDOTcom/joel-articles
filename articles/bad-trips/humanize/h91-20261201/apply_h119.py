#!/usr/bin/env python3
"""apply_h119.py - his round-74 answer (turn 119; his export of 2026-12-08 21:27 local).

HARM, revised: his own version of "When Talk Turns to Harm", word for word, with the spaces he left after two closing
quotes taken off. His check of the heading and the four paragraphs: Human, High 275 in one window
(https://www.pangram.com/history/1d85f85a-5548-4205-b989-aded18f4d914). Without his two sentences that say why
("because often the real issue is ..." and "We have a natural urge to stand up to delusions and threats, but ...") the
same section read AI 100% in six windows (https://www.pangram.com/history/e2e847b0-d4e4-4eb7-bbfb-3fcea867fa0c).
- B286: the opening, with the reason for starting from what they believe.
- B289: "Or I might say: ..." His "Tonight the commandment ..." line is his cut.
- B291: what to do if the sweet talk fails.
- B293: the call to emergency services, with his bracket for what to say about a weapon.
--check prints what would change without writing.
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
EXP = ART / 'review/r74/ANSWERS-R74-20261208-2127.json'
item = [x for x in json.loads(EXP.read_text(encoding='utf-8'))['items'] if x['id'] == 'HARM'][0]
assert item['status'] == 'revise'
paras = [p.rstrip() for p in item['your_version'].strip().split('\n\n')]
assert paras[0] == '### When Talk Turns to Harm' and len(paras) == 5, paras[:1]
NEW = dict(zip(['B286', 'B289', 'B291', 'B293'], paras[1:]))
blocks = json.loads(BL.read_text(encoding='utf-8'))
assert MD.read_text(encoding='utf-8') == '\n\n'.join(b['md'] for b in blocks) + '\n'
by = {b['id']: b for b in blocks}
ids = [b['id'] for b in blocks]
i = ids.index('B285')
assert ids[i:i + 5] == ['B285', 'B286', 'B289', 'B291', 'B293'], ids[i:i + 5]
assert by['B286']['md'].startswith('When somebody says, "I am God, so I can kill," take it as a sign')
if '--check' in sys.argv:
    for k, v in NEW.items():
        print(k, v[:90])
    sys.exit(0)
for k, v in NEW.items():
    by[k]['md'] = v
MD.write_text('\n\n'.join(b['md'] for b in blocks) + '\n', encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: his When Talk Turns to Harm, word for word')
