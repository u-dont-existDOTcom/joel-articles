#!/usr/bin/env python3
"""apply_h128.py - his round-79 answer (turn 125; his export of 2026-12-09 01:24 local).

REDEF, approved: in his "(Re)defining 'Bad Trip'", "Be kind..." joins the sentence before it with "so ... since",
the sentence his garbage-on-the-floor picture says again is cut, and "Samsara..." joins its sentence with "since".
The section with all three read Human, High 261 in one window
(https://www.pangram.com/history/6f749caf-e468-413b-a7d1-af5f67ac7a1b); the script checks that the section it writes
is that text, word for word.
"""
import json, pathlib, sys, importlib.util

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
EXP = json.loads((ART / 'review/r79/ANSWERS-R79-20261209-0124.json').read_text(encoding='utf-8'))
assert {x['id']: x['status'] for x in EXP['items']} == {'REDEF': 'approved'}
src = (ART / 'review/r79/cards_r79.py').read_text(encoding='utf-8')
ns = {}
for name in ('A', 'A2', 'CUT', 'S', 'S2'):
    i = src.index(f'\n{name} = ('); j = src.index(')\n', i)
    ns[name] = eval(src[i + len(f'\n{name} = '):j + 1])
blocks = json.loads(BL.read_text(encoding='utf-8'))
assert MD.read_text(encoding='utf-8') == '\n\n'.join(b['md'] for b in blocks) + '\n'
by = {b['id']: b for b in blocks}
for bid, old, new in (('B330b', ns['A'], ns['A2']), ('B330c', ns['CUT'], None), ('B357', ns['S'], ns['S2'])):
    t = by[bid]['md']
    assert t.count(old) == 1, bid
    by[bid]['md'] = t.replace(old + ' ', '', 1) if new is None and (old + ' ') in t else t.replace(old, new or '', 1)
    assert '  ' not in by[bid]['md'], bid
test = (ART / 'humanize/h91-20261201/TEST-sec56c.txt').read_text(encoding='utf-8').strip()
for bid in ('B330b', 'B330c', 'B357'):
    plain = by[bid]['md'].replace('**', '')
    assert plain in test or all(p in test for p in plain.split('\n')), f'{bid} differs from the checked text'
if '--check' in sys.argv:
    print('ok'); sys.exit(0)
MD.write_text('\n\n'.join(b['md'] for b in blocks) + '\n', encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: REDEF (B330b joined, B330c cut, B357 joined)')
