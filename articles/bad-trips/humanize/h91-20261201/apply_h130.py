#!/usr/bin/env python3
"""apply_h130.py - his message of 2026-12-09 13:03 local (turn 127).

1. TOUCH, approved on round 81: "Even a hug can be too much when they're already overwhelmed, and if you hold them".
2. His Activated Charcoal, as he checked it (https://www.pangram.com/history/d9b6600b-aeb2-4b56-b942-fc7e8b14ec27, Human
   High 76 in one window): B160 and B161 his words, B162 gone ("it was redundant"); the link on "zeolite" kept.
3. New: "### Microsomal Toxin Binder" after it, from his message (bn1, High 67:
   https://www.pangram.com/history/a3dc0223-7bbb-4537-af4e-4a5aec9aa544), the product name linked to the page he gave.
4. New: "# The Next Things I'm Trying" after Plan a Trip or Ceremony, before the appendix, from his message (nx1, High 108:
   https://www.pangram.com/history/5d0d6320-be06-4232-a076-81424d265abc).
Each new text is the checked text word for word; the script checks it.
"""
import json, pathlib, re, sys

ART = pathlib.Path('articles/bad-trips')
D = ART / 'humanize/h91-20261201'
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
EXP = json.loads((ART / 'review/r81/ANSWERS-R81-20261209-1303.json').read_text(encoding='utf-8'))
assert {x['id']: x['status'] for x in EXP['items']} == {'TOUCH': 'approved'}
blocks = json.loads(BL.read_text(encoding='utf-8'))
assert MD.read_text(encoding='utf-8') == '\n\n'.join(b['md'] for b in blocks) + '\n'
by = {b['id']: b for b in blocks}
plain = lambda t: re.sub(r'\]\([^)]*\)', '', t).replace('[', '').replace('**', '')
norm = lambda t: ' '.join(plain(t).split())

# 1. TOUCH
HUG = "A hug can be too much when they're already overwhelmed. And if you hold them"
HUG2 = "Even a hug can be too much when they're already overwhelmed, and if you hold them"
assert by['B391']['md'].count(HUG) == 1
by['B391']['md'] = by['B391']['md'].replace(HUG, HUG2)

# 2. his charcoal
HIS = ("### Activated Charcoal\n\nI don't treat charcoal and zeolite as interchangeable, because drugs bind to activated "
       "charcoal as well as gut toxins, so it can flatten or reduce a trip (and if medics come, it can bind to whatever "
       "they give by mouth also).\n\nSo if the trip is too intense and the gut feels toxic, I give charcoal. \nIf they "
       "don't want to reduce the trip, but just fix the gut, I give zeolite.")
by['B160']['md'] = ("I don't treat charcoal and zeolite as interchangeable, because drugs bind to activated charcoal as well "
                    "as gut toxins, so it can flatten or reduce a trip (and if medics come, it can bind to whatever they "
                    "give by mouth also).")
by['B161']['md'] = ("So if the trip is too intense and the gut feels toxic, I give charcoal. If they don't want to reduce "
                    "the trip, but just fix the gut, I give [zeolite](#§zeocharge-and-ferment).")
assert norm('\n\n'.join(by[k]['md'] for k in ('B159', 'B160', 'B161'))) == norm(HIS)

# 3 and 4: new blocks, each the checked text
def nb(i, kind, md):
    return {'id': i, 'kind': kind, 'md': md, 'text': None}
BIND = [nb('B162a', 'h3', '### Microsomal Toxin Binder'),
        nb('B162b', 'p', "I'd tell anyone about Global Healing's [Microsomal Toxin Binder](https://globalhealing.com/products/"
           "toxin-binder-detox). It has ozonated activated charcoal (and C60), humic and fulvic acid, broccoli sprouts, "
           "chlorophyllin, and \"superconductive, biophotonic liquid gold\". I'm not sure if it's the woo-woo gold in there "
           "or what, but smelling it and eating it both feel amazing for the brain, although it doesn't help the gut.")]
NEXT = [nb('B370a', 'h1', "# The Next Things I'm Trying"),
        nb('B370b', 'p', "There are still times when zeolite doesn't seem to fix the gut, so I'm still looking for other "
           "things that help it without reducing the trip."),
        nb('B370c', 'p', "Modified citrus pectin works for the gut, but it doesn't seem to reduce the toxins in the brain from "
           "the gut, so I'm not sure it's worth recommending yet. ChatGPT thinks regular pectin may work even better than "
           "the modified kind, but I haven't tried regular yet."),
        nb('B370d', 'p', "I'm also in the middle of experiments with vitamin C, glutamine and zinc carnosine, and I'll add what "
           "I find here.")]
assert norm('\n\n'.join(b['md'] for b in BIND)) == norm((D / 'TEST-bn1.txt').read_text(encoding='utf-8'))
assert norm('\n\n'.join(b['md'] for b in NEXT)) == norm((D / 'TEST-nx1.txt').read_text(encoding='utf-8'))
out = []
for b in blocks:
    if b['id'] == 'B162':
        continue
    if b['id'] == 'B431' and out[-1]['id'] == 'B370':
        out += NEXT
    out.append(b)
    if b['id'] == 'B161':
        out += BIND
assert [b['id'] for b in out].count('B162a') == 1 and [b['id'] for b in out].count('B370a') == 1
if '--check' in sys.argv:
    print('ok'); sys.exit(0)
MD.write_text('\n\n'.join(b['md'] for b in out) + '\n', encoding='utf-8')
BL.write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: TOUCH; his Activated Charcoal; Microsomal Toxin Binder; The Next Things I\'m Trying')
