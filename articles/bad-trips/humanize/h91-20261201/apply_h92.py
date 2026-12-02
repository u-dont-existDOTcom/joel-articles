"""apply_h92.py - the opening paragraph of Get One Human Anchor, from the repo root:

  python3 articles/bad-trips/humanize/h91-20261201/apply_h92.py

Human High, 42 words, by itself, first try:
https://www.pangram.com/history/e61e8087-5b9d-4d5a-bb65-e25c609fe0cf

B255, the anchor paragraph under it, is not in: three tries, the last two below High, so the ledger stops the lineage
and it goes to him (OWNER-QUESTIONS.md, turn 90).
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
                    'articles/bad-trips/humanize/pangram-ledger.jsonl', '--file', REL + 'TEST-b254.txt'],
                   cwd=REPO, capture_output=True, text=True)
print('gate |', (r.stdout + r.stderr).strip()[-200:])
if r.returncode:
    sys.exit('apply_gate.py refused the paragraph')

text = (H / 'TEST-b254.txt').read_text(encoding='utf-8').strip()
blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
by = {x['id']: x for x in blocks}
assert by['B254']['md'].startswith('Being alone with a frightened'), 'B254 already changed'
by['B254']['md'] = text
(ART / 'GUIDE-SO-FAR.md').write_text('\n\n'.join(x['md'] for x in blocks) + '\n', encoding='utf-8')
(ART / 'GUIDE-SO-FAR-blocks.json').write_text(json.dumps(blocks, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('applied: B254')
