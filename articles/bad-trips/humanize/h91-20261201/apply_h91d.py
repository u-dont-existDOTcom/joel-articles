"""apply_h91d.py - the iboga paragraph into the CBD entry, from the repo root:

  python3 articles/bad-trips/humanize/h91-20261201/apply_h91d.py

Human High, 87 words, by itself: https://www.pangram.com/history/5560ffba-cb25-4114-93af-04581f0e2995

It is the entry's last paragraph in the plan, so it goes in now, after "Eating it is the one way I wouldn't bother with".
The two that belong between them (the liver enzymes, where to buy it) are still below Human High and wait on his fixes.
"""
import json
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[4]
H = pathlib.Path(__file__).resolve().parent
ART = REPO / 'articles' / 'bad-trips'
REL = 'articles/bad-trips/humanize/h91-20261201/'

r = subprocess.run([sys.executable, 'tools/humanization/apply_gate.py',
                    'articles/bad-trips/humanize/pangram-ledger.jsonl', '--file', REL + 'TEST-cbd-5.txt'],
                   cwd=REPO, capture_output=True, text=True)
print('gate |', (r.stdout + r.stderr).strip()[-200:])
if r.returncode:
    sys.exit('apply_gate.py refused the paragraph')

text = (H / 'TEST-cbd-5.txt').read_text(encoding='utf-8').strip()
blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
ids = [x['id'] for x in blocks]
assert 'B180d' not in ids, 'already applied'
i = ids.index('B180c')
assert blocks[i]['md'].startswith('Eating it is the one way'), 'B180c moved'
blocks.insert(i + 1, {'id': 'B180d', 'kind': 'p', 'md': text})
(ART / 'GUIDE-SO-FAR.md').write_text('\n\n'.join(x['md'] for x in blocks) + '\n', encoding='utf-8')
(ART / 'GUIDE-SO-FAR-blocks.json').write_text(json.dumps(blocks, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('applied: the iboga paragraph is B180d')
