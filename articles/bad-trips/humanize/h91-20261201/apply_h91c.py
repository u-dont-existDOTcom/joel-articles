"""apply_h91c.py - his answer on how to smell the powder, from the repo root:

  python3 articles/bad-trips/humanize/h91-20261201/apply_h91c.py

Joel, 2026-12-02 15:09 UTC, answering the question on his page: "ha yes it's funny how many people are smelling the
powders up close and so hard and then wondering why they got powder in their nose. just smell it gently a few inches
away. i never get any powder in my nose."

His two sentences go into the shungite paragraph at the act, right after the sentence that says to smell it. The whole
paragraph read Human High, 116 words: https://www.pangram.com/history/84507c7a-f782-44f3-968f-f00a54ccf78d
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
                    'articles/bad-trips/humanize/pangram-ledger.jsonl', '--file', REL + 'TEST-shungite-first.txt'],
                   cwd=REPO, capture_output=True, text=True)
print('gate |', (r.stdout + r.stderr).strip()[-220:])
if r.returncode:
    sys.exit('apply_gate.py refused the paragraph')

new = (H / 'TEST-shungite-first.txt').read_text(encoding='utf-8').strip()
blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
by = {x['id']: x for x in blocks}
assert by['B189a']['md'].startswith('When a trip gets too intense, smelling shungite powder'), 'B189a moved'
assert 'Smell it gently' in new
by['B189a']['md'] = new
(ART / 'GUIDE-SO-FAR.md').write_text('\n\n'.join(x['md'] for x in blocks) + '\n', encoding='utf-8')
(ART / 'GUIDE-SO-FAR-blocks.json').write_text(json.dumps(blocks, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('applied: his smelling answer is in B189a')
