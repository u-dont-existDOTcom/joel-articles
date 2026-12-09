#!/usr/bin/env python3
"""apply_h131.py - his round-83 answers (turn 129; his export of 2026-12-09 14:07 local).

UNTRIED: his comment split between the two sections it is about, in his words: mango leaf tea's and lime/EOs' paragraphs
each end on what he has tried them with ("ayahuasca and loveyhuasca"), the to-do said once, and what others report.
BERBERINE-WAIT: his paragraph replaces B366d1, word for word but two typos ("how for how long", "neurotoxicty"); the
berberine study keeps its link, on "berberine", and CBD links to its section.
Checks (h131a): the two sections together High 148 (https://www.pangram.com/history/0463006b-b31e-4f72-9dc9-f139515fe11a),
his paragraph High 84 (https://www.pangram.com/history/fec5e4cf-a45c-4aca-b89d-edf4c974b237), Plan a Trip whole with
it High 597 (https://www.pangram.com/history/fda3f8bc-42b0-4b4f-8050-84b2d6c7ec1a).
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
D = ART / 'humanize/h91-20261201'
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
EXP = json.loads((ART / 'review/r83/ANSWERS-R83-20261209-1407.json').read_text(encoding='utf-8'))
C = {x['id']: x['comment'] for x in EXP['items']}
T = json.loads((D / 'H131-TEXTS.json').read_text(encoding='utf-8'))
blocks = json.loads(BL.read_text(encoding='utf-8'))
assert MD.read_text(encoding='utf-8') == '\n\n'.join(b['md'] for b in blocks) + '\n'
by = {b['id']: b for b in blocks}
his = C['BERBERINE-WAIT'].replace('how for how long', 'for how long').replace('neurotoxicty', 'neurotoxicity')
plain = T['BER'].replace('[berberine](https://link.springer.com/doi/10.1007/s00228-011-1108-2)', 'berberine').replace('[CBD](#§cbd-isolate-simplest)', 'CBD')
assert plain == his.strip(), 'his berberine paragraph changed beyond the two typos'
assert 'ayahuasca and loveyhuasca' in C['UNTRIED'] and 'agua de florida' in C['UNTRIED']
assert T['M'].startswith(by['H54-MANGO']['md']) and T['L'].startswith(by['R30-OILS2']['md'])
by['H54-MANGO']['md'] = T['M']
by['R30-OILS2']['md'] = T['L']
by['B366d1']['md'] = T['BER']
if '--check' in sys.argv:
    print('ok'); sys.exit(0)
MD.write_text('\n\n'.join(b['md'] for b in blocks) + '\n', encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: UNTRIED (mango, lime/EOs), BERBERINE-WAIT (his paragraph)')
