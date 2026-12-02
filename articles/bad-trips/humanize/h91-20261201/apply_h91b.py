"""apply_h91b.py - turn 86's changes, from the repo root:

  python3 articles/bad-trips/humanize/h91-20261201/apply_h91b.py

Everything here read Human High in every window, checked by itself (or with a neighbour under 50 words):
  shungite-first  Human High 82w   https://www.pangram.com/history/a9e65aed-c081-4795-a8b5-0355ea6f31eb
  b190-moved      Human High 76w   https://www.pangram.com/history/7de32617-0860-44f3-a8b7-924fe48d8fb8
  b192-fix        Human High 71w   https://www.pangram.com/history/90ee585e-7218-4fb7-9700-eb83f2605ba6
  st-cbd-12       Human High 155w  https://www.pangram.com/history/43d130c9-4e01-4746-9dda-2bc9d3d08d3d
  (cbd-1 alone    Human High 121w  https://www.pangram.com/history/4b3e0572-b540-44a8-ba1b-5bc8e2b54da5)

His words of 2026-12-01 16:14 UTC and 2026-12-02 00:45 UTC. What this does:
1. Shungite, Holy Water, reordered as he asked ("shungite should go first, we can mention holy water as an aside"):
   the new first paragraph is smelling shungite powder; his B198 splits, its purifier-and-boiling sentence moving down
   to the recipe where the reader knows what the purifier is for (the fresh reader's answer A, SENSE-READ.md), the rest
   of it staying as the second paragraph; B192 opens on what it is making instead of "What I usually use"; B190 loses
   the gloss that is now in the first paragraph.
2. CBD Isolate: Simplest, a new entry first under Too Intense? Stabilizers, in his words, with its first two paragraphs.
   The other three (where to buy it, the liver enzymes, iboga) are not in: they read below Human High and go to him.
"""
import json
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[4]
H = pathlib.Path(__file__).resolve().parent
ART = REPO / 'articles' / 'bad-trips'
LEDGER = 'articles/bad-trips/humanize/pangram-ledger.jsonl'

REL = 'articles/bad-trips/humanize/h91-20261201/'
for key in ('shungite-first', 'b190-moved', 'b192-fix', 'cbd-1', 'cbd-2'):
    args = [sys.executable, 'tools/humanization/apply_gate.py', LEDGER, '--file', REL + 'TEST-%s.txt' % key]
    if key == 'cbd-2':   # 32 words: its check is the pair with cbd-1 above it (st-cbd-12)
        args += ['--section-ok', REL + 'TEST-st-cbd-12.txt']
    r = subprocess.run(args, cwd=REPO, capture_output=True, text=True)
    print('gate', key, '|', (r.stdout + r.stderr).strip()[-280:])
    if r.returncode:
        sys.exit('apply_gate.py refused %s' % key)

read = lambda k: (H / ('TEST-%s.txt' % k)).read_text(encoding='utf-8').strip()
blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
ids = [x['id'] for x in blocks]
B198_FIRST = ('Without an ozone-water purifier--which can cost around $20 on Amazon--boiling water with charcoal gives '
              'some of the benefit.')
b198 = blocks[ids.index('B198')]
assert b198['md'].startswith(B198_FIRST), 'B198 changed since the turn began'
b198_rest = b198['md'][len(B198_FIRST):].strip()
assert 'Touching or holding shungite' in b198_rest

by = {x['id']: x for x in blocks}
by['B190']['md'] = read('b190-moved')
by['B192']['md'] = read('b192-fix')          # his purifier sentence is inside this now
b198['md'] = b198_rest                        # the rest of his paragraph stays in the section
new_shungite = {'id': 'B189a', 'kind': 'p', 'md': read('shungite-first')}

out = []
for x in blocks:
    if x['id'] == 'B198':
        continue                              # re-placed below, in his order after the new paragraph
    if x['id'] == 'B190':
        out += [new_shungite, b198, by['B192'], by['B190']]
        continue
    if x['id'] == 'B192':
        continue
    if x['id'] == 'B181':                     # the Metta Sniffer heading: the CBD entry goes in before it
        out += [{'id': 'B180a', 'kind': 'h3', 'md': '### CBD Isolate: Simplest'},
                {'id': 'B180a-TAG', 'kind': 'p', 'md': '**[Tried by Me]**'},
                {'id': 'B180b', 'kind': 'p', 'md': read('cbd-1')},
                {'id': 'B180c', 'kind': 'p', 'md': read('cbd-2')}]
    out.append(x)

(ART / 'GUIDE-SO-FAR.md').write_text('\n\n'.join(x['md'] for x in out) + '\n', encoding='utf-8')
(ART / 'GUIDE-SO-FAR-blocks.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('applied: %d blocks (was %d)' % (len(out), len(blocks)))
