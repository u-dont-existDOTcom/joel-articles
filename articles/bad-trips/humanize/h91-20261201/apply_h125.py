#!/usr/bin/env python3
"""apply_h125.py - his round-77 answers (turn 123; his export of 2026-12-09 00:31 local).

LOCAL-TWICE, approved: the last sentence of B278 ("Outside the United States, identify the local emergency number and crisis
line before you ever need them.") is cut; Who to Contact opens with the same advice. The section without it read Human,
High 144 in one window (https://www.pangram.com/history/e5fa4c03-67bc-4889-8a47-96f591f9cf82).

CONTACT, revised: his own version of Who to Contact, word for word, as he checked it (Human, High 334 in one window,
https://www.pangram.com/history/eaeb8e34-15ca-4cc5-8be3-838bfb869c8a). Links go back on the names they were on, the phone
number keeps its bold, and his two lead-in lines are bold as the labels they replace were. His order: the trip lines,
then help afterward, then general crisis lines as the fallback ("For more general mental health crises or if you can't
reach the above services:").
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
EXP = json.loads((ART / 'review/r77/ANSWERS-R77-20261209-0031.json').read_text(encoding='utf-8'))
items = {x['id']: x for x in EXP['items']}
assert items['LOCAL-TWICE']['status'] == 'approved' and items['CONTACT']['status'] == 'revise'
his = [p.strip() for p in items['CONTACT']['your_version'].strip().split('\n\n')]
assert len(his) == 9 and his[0] == '## Who to Contact', len(his)
blocks = json.loads(BL.read_text(encoding='utf-8'))
assert MD.read_text(encoding='utf-8') == '\n\n'.join(b['md'] for b in blocks) + '\n'
by = {b['id']: b for b in blocks}
LOCAL = ' Outside the United States, identify the local emergency number and [crisis line](#§who-to-contact) before you ever need them.'
assert by['B278']['md'].endswith(LOCAL)
L = {'Lingering Symptoms?': '[Lingering Symptoms?](#§lingering-symptoms)',
     'The ICEERS Support Center': 'The [ICEERS Support Center](https://www.iceers.org/en/support-and-integration/)',
     'the CPEP online peer group': 'the [CPEP online peer group](https://challengingpsychedelicexperiences.com/online-support-group/)',
     'Cheetah House': '[Cheetah House](https://www.cheetahhouse.org/cheetah-house-resources)',
     'Find A Helpline': '[Find A Helpline](https://findahelpline.com/)',
     'the 988 Suicide & Crisis Lifeline': 'the [988 Suicide & Crisis Lifeline](https://988lifeline.org/)',
     'Crisis Text Line': '[Crisis Text Line](https://www.crisistextline.org/)'}


def link(t):
    for a, b in L.items():
        if a in t:
            assert t.count(a) == 1, a
            t = t.replace(a, b)
    return t


plain_list = by['B264']['md'].replace('[Fireside Project](https://firesideproject.org/support-line)', 'Fireside Project') \
    .replace('[TripSit live chat](https://tripsit.me/webchat)', 'TripSit live chat').replace('**623-473-7433**', '623-473-7433')
assert his[3] == plain_list and his[4] == by['B264b']['md'], 'his list or volunteers line differs from the guide'
if '--check' in sys.argv:
    print('\n\n'.join([his[1], '**' + his[2] + '**', link(his[5]), '**' + his[6] + '**', link(his[7]), link(his[8])])); sys.exit(0)
by['B278']['md'] = by['B278']['md'][:-len(LOCAL)]
by['B262']['md'] = his[1]
by['B263']['md'] = '**' + his[2] + '**'
by['B265'].update(md=link(his[5]), kind='p')
by['B266'].update(md='**' + his[6] + '**', kind='p')
by['B267'].update(md=link(his[7]), kind='p')
by['B268'].update(md=link(his[8]), kind='p')
new = [b for b in blocks if b['id'] not in ('B269', 'B270')]
MD.write_text('\n\n'.join(b['md'] for b in new) + '\n', encoding='utf-8')
BL.write_text(json.dumps(new, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: B278 cut; his Who to Contact')
