"""apply_h91e.py - his two fixed paragraphs and the berberine mention, from the repo root:

  python3 articles/bad-trips/humanize/h91-20261201/apply_h91e.py

His message of 2026-12-02 18:10 UTC. He fixed the two CBD paragraphs himself and they read Human in his own checks
(e39934cd then 6356f088 for the DMSO one, b0a19756 for the interactions one). What goes in is his wording with the
study links back on and one figure corrected, checked again as it will appear:

  cbd-3         Human High 95w   https://www.pangram.com/history/472f3669-9b39-44d2-b412-53a2dca51de1
  cbd-4         Human High 100w  https://www.pangram.com/history/e9b9653f-2101-4f47-a843-6a4f65f85a02
  st-berberine  Human High 114w  https://www.pangram.com/history/e96a6423-8e0c-40f9-bd91-77dce7c48e1a

He also cut the three Plan a Trip paragraphs: "we don't need that paragraph. berberine is not in this guide. don't go
off topic or else it will bloat it. i'd simply mention that berberine is among the things to watch out for." So one
sentence goes in after his own paragraph on looking up what the drug mixes badly with, and nothing about waiting times
or exposure figures goes in at all.
"""
import json
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[4]
H = pathlib.Path(__file__).resolve().parent
ART = REPO / 'articles' / 'bad-trips'
REL = 'articles/bad-trips/humanize/h91-20261201/'
LEDGER = 'articles/bad-trips/humanize/pangram-ledger.jsonl'

for key, extra in (('cbd-3', []), ('cbd-4', []),
                   ('berberine-mention', ['--section-ok', REL + 'TEST-st-berberine.txt'])):
    r = subprocess.run([sys.executable, 'tools/humanization/apply_gate.py', LEDGER,
                        '--file', REL + 'TEST-%s.txt' % key] + extra, cwd=REPO, capture_output=True, text=True)
    print('gate', key, '|', (r.stdout + r.stderr).strip()[-200:])
    if r.returncode:
        sys.exit('apply_gate.py refused %s' % key)

read = lambda k: (H / ('TEST-%s.txt' % k)).read_text(encoding='utf-8').strip()
blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
ids = [x['id'] for x in blocks]
assert 'B180e' not in ids and 'B366d1' not in ids, 'already applied'
assert blocks[ids.index('B180c')]['md'].startswith('Eating it is the one way'), 'B180c moved'
assert blocks[ids.index('B180d')]['md'].startswith('The one trip where I don'), 'B180d moved'

out = []
for x in blocks:
    if x['id'] == 'B180d':                       # his two go between "eating it" and the iboga paragraph
        out.append({'id': 'B180e', 'kind': 'p', 'md': read('cbd-3')})
        out.append({'id': 'B180f', 'kind': 'p', 'md': read('cbd-4')})
    out.append(x)
    if x['id'] == 'B366d':                       # the berberine mention, one sentence, after his own paragraph
        out.append({'id': 'B366d1', 'kind': 'p', 'md': read('berberine-mention')})

(ART / 'GUIDE-SO-FAR.md').write_text('\n\n'.join(x['md'] for x in out) + '\n', encoding='utf-8')
(ART / 'GUIDE-SO-FAR-blocks.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('applied: %d blocks (was %d)' % (len(out), len(blocks)))
