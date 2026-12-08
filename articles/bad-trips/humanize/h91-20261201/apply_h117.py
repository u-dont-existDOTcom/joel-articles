#!/usr/bin/env python3
"""apply_h117.py - his answers to round 72 (turn 117; his chat message of 2026-12-08 13:54 local, and the one answer the
page had saved).

LIST-WHERE: "card 1, cut that para" (on the page: "cut this para"). His list of don'ts (B318) leaves No Rash Actions.
The section is his three paragraphs.

SORROW: "card 2, pangram doesn't like super short sentences like 2-3 words or so. fixed:" with his check of the section
as the card had it and one change of his own, the quote as one sentence: "Missing hurts, but sending love feels good."
(Human, High 168 in one window, 2343e6fd). The card's edits go in with it: B380 is the sentence on the fantasy, B381 and
B383 go, B382 is the two love-states lines as one paragraph that leads into the list. The quote keeps its italics and its
link, now on "sending love".
--check prints what would change without writing.
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
QUOTE = '> *Missing hurts, but [sending love](http://love.u-dont-exist.com/) feels good.*'
P4 = 'Part of what hurts about missing someone is the fantasy that loving them means needing them to come back.'
P5 = ('In love states, people often just enjoy the love, or send heart emojis to everybody, which is nice. But it does more '
      'good where love is missing:')
blocks = json.loads(BL.read_text(encoding='utf-8'))
assert MD.read_text(encoding='utf-8') == '\n\n'.join(b['md'] for b in blocks) + '\n'
by = {b['id']: b for b in blocks}
ids = [b['id'] for b in blocks]
i = ids.index('B315')
assert ids[i:i + 6] == ['B315', 'B316', 'B317', 'B321', 'B318', 'B322'], ids[i:i + 6]
assert by['B318']['md'].startswith("Until you have slept and eaten, maybe don't drive")
j = ids.index('B376')
assert ids[j:j + 10] == ['B376', 'B377', 'B378', 'B379', 'B380', 'B381', 'B382', 'B383', 'B384', 'B385'], ids[j:j + 10]
assert by['B378']['md'] == '> *Missing hurts. [Sending love](http://love.u-dont-exist.com/) feels good.*', by['B378']['md']
assert by['B380']['md'].startswith('Missing someone is a contraction.') and by['B381']['md'] == 'The difference is enormous.'
if '--check' in sys.argv:
    print('would apply: B318 cut; B378 his quote; B380, B382 the card\'s; B381, B383 cut')
    sys.exit(0)
by['B378']['md'], by['B380']['md'], by['B382']['md'] = QUOTE, P4, P5
new = [b for b in blocks if b['id'] not in ('B318', 'B381', 'B383')]
assert len(new) == len(blocks) - 3
MD.write_text('\n\n'.join(b['md'] for b in new) + '\n', encoding='utf-8')
BL.write_text(json.dumps(new, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: his list cut from No Rash Actions; Dealing With Sorrow as on the card with his quote')
