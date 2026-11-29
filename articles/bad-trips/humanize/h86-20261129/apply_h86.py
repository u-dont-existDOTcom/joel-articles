"""apply_h86.py - turn 80's checked text into the guide, from the repo root:

  python3 articles/bad-trips/humanize/h86-20261129/apply_h86.py

- B194, Shungite, Holy Water: try 3, its causes said as a reader meets them: Human High 74 in one window with B195
  (f0e46bc6), and in the section Human Low 42 where try 2 read AI Medium 45 (8397c965 against 436a91ce).
B196 and B197 stay as the guide has them: with their meta lines changed they read AI beside each other (82e14f5f).
apply_gate.py runs first.
"""
import importlib.util
import json
import pathlib
import sys

REPO = pathlib.Path(__file__).resolve().parents[4]
ART = REPO / 'articles' / 'bad-trips'
HERE = ART / 'humanize' / 'h86-20261129'
sys.path.insert(0, str(REPO / 'tools' / 'humanization'))
import apply_gate  # noqa: E402

spec = importlib.util.spec_from_file_location('build_h86', HERE / 'build_h86.py')
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
NEW = {'B194': b.B194_T3}
apply_gate.require(ART / 'humanize' / 'pangram-ledger.jsonl', list(NEW.values()))
blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
by = {x['id']: x for x in blocks}
for k, v in NEW.items():
    assert by[k]['md'] == b.B[k], k + ' changed since the turn began'
    by[k]['md'] = v
(ART / 'GUIDE-SO-FAR.md').write_text('\n\n'.join(x['md'] for x in blocks) + '\n', encoding='utf-8')
(ART / 'GUIDE-SO-FAR-blocks.json').write_text(json.dumps(blocks, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('applied: ' + ', '.join(NEW))
