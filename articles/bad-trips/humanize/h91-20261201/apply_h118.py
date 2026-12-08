#!/usr/bin/env python3
"""apply_h118.py - his round-73 answers (turn 118; his export of 2026-12-08 15:01 local).

AMAZING, approved: in the first sentence of "If the Trip Feels Amazing" (B324, his own), the four quoted thoughts are one
sentence, "I am God, I am chosen, everybody must hear this tonight, and I finally understand everything." Every word of
his is kept; the commas and the "and" are the change. After No Rash Actions the two sections read Human: High 373,
Medium 1 on the numeral "2.", High 199 (1b70e1be); as four sentences two of them read Medium (a790daa3).

EXAMPLES, answered "a": nothing to apply; No Rash Actions stays his three paragraphs.
--check prints what would change without writing.
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
OLD = '"I am God. I am chosen. Everybody must hear this tonight. I finally understand everything."'
NEW = '"I am God, I am chosen, everybody must hear this tonight, and I finally understand everything."'
blocks = json.loads(BL.read_text(encoding='utf-8'))
assert MD.read_text(encoding='utf-8') == '\n\n'.join(b['md'] for b in blocks) + '\n'
by = {b['id']: b for b in blocks}
assert by['B324']['md'].count(OLD) == 1
want = json.loads((ART / 'humanize/h91-20261201/NEW-h119.json').read_text(encoding='utf-8'))['B324J']
assert by['B324']['md'].replace(OLD, NEW) == want
if '--check' in sys.argv:
    print('would apply: B324, the four thoughts as one sentence')
    sys.exit(0)
by['B324']['md'] = want
MD.write_text('\n\n'.join(b['md'] for b in blocks) + '\n', encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: B324, the four thoughts as one sentence')
