#!/usr/bin/env python3
"""apply_h113b.py - turn 113: the heading of his "Alone at 3 in the morning" section in title case, "Alone at 3 in the
Morning". His headings follow one rule, title case (Joel, 2026-11-20: "Earning Trust, Day to Day should be title case...
i mean, there should be a rule that the headings follow"), and an obvious correction in his own version goes in without a
question. Checked first, because he said the heading read Medium until he changed it: his section with the capital reads
Human, High 184 in one window (https://www.pangram.com/history/c1b88eb9-8079-4c7c-a192-800d0f395b46), the same as
without it. The anchor does not change. --check prints what would change without writing.
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
OLD, NEW = '### Alone at 3 in the morning', '### Alone at 3 in the Morning'
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
b = next(x for x in blocks if x['id'] == 'B271')
assert b['md'] == OLD and md.count(OLD + '\n') == 1, (b['md'], md.count(OLD + '\n'))
if '--check' in sys.argv:
    print('would apply: B271 "%s" -> "%s"' % (OLD, NEW))
    sys.exit(0)
md = md.replace(OLD + '\n', NEW + '\n', 1)
b['md'] = NEW
if b.get('text') is not None:
    b['text'] = NEW
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: B271 in title case')
