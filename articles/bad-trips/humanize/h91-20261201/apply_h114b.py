#!/usr/bin/env python3
"""apply_h114b.py - turn 114: the iboga paragraph of "CBD Isolate: Simplest" (B180d) ends on his own sentence.

With his paragraph at the top of the chapter gone (apply_h114.py), the chapter's opening read Human with one Low window,
this paragraph's last sentence: "The same person can get it one way in one session and the other way the next, so deep in
an iboga trip CBD is a gamble." (https://www.pangram.com/history/766d91e4-e55c-42bf-bb79-142262b03027). The paragraph is a
model's draft from his note of 2026-12-02 00:45, and that sentence is the model's closer: a balanced pair and an aphorism
that says the first sentence again. His own words were "hard to understand how it affects each person differently each
time", so the paragraph now ends "It's hard to understand how it affects each person differently each time.", and "and I
haven't worked out what decides which", which said the same, goes with the closer. Human High by itself (64), at the end
of its section (423 in one window) and where it meets DMSO (182). --check prints what would change without writing.
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
n = json.loads((pathlib.Path(__file__).resolve().parent / 'NEW-h116.json').read_text(encoding='utf-8'))
OLD, NEW = n['B180d_old'], n['B180d_new']
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
b = next(x for x in blocks if x['id'] == 'B180d')
assert b['md'] == OLD and md.count(OLD) == 1 and b.get('text') is None
if '--check' in sys.argv:
    print('would apply: B180d ends "%s"' % NEW[-76:])
    sys.exit(0)
b['md'] = NEW + (' ' if OLD.endswith(' ') else '')
MD.write_text(md.replace(OLD, b['md'], 1), encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: B180d ends on his own sentence')
