"""apply_h85.py - turn 79's checked texts into the guide, from the repo root:

  python3 articles/bad-trips/humanize/h85-20261128/apply_h85.py         B194, B195, B219 to B222 (done first)
  python3 articles/bad-trips/humanize/h85-20261128/apply_h85.py b192    B192 said plainly: Human High 61 with B193 (5648ac7e)

- B194 and B195, Shungite, Holy Water: try 2, Human High 77 in one window together (148800ec). In the section they read
  below High (7bd5b77e, AI Detected), with most of the section's other paragraphs, which read High by themselves: the
  section is the next work there (R-no-hiding-paragraphs).
- B219 and B220, Remedies Needing Caution: try 3, Human High 110 in one window together (372016d4).
- B221 and B222: try 1, Human High 76 in one window together (64519437); "I include that only as a warning." cut (the
  section is Remedies Needing Caution, and the sentence says the danger).
DMSO's first three paragraphs read Human High 180 as they stand (d62fa59f) and the section Human High 678 (73930f08):
nothing to change there. apply_gate.py runs first, on every text of mine here.
"""
import importlib.util
import json
import pathlib
import sys

REPO = pathlib.Path(__file__).resolve().parents[4]
ART = REPO / 'articles' / 'bad-trips'
HERE = ART / 'humanize' / 'h85-20261128'
sys.path.insert(0, str(REPO / 'tools' / 'humanization'))
import apply_gate  # noqa: E402

spec = importlib.util.spec_from_file_location('build_h85', HERE / 'build_h85.py')
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
NEW = {'B194': b.B194_T2, 'B195': b.B195_T1, 'B219': b.B219_T3, 'B220': b.B220_T3, 'B221': b.B221_T1, 'B222': b.B222_T1}
if sys.argv[1:] == ['b192']:
    NEW = {'B192': b.B192_T1}
apply_gate.require(ART / 'humanize' / 'pangram-ledger.jsonl', list(NEW.values()))
blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
by = {x['id']: x for x in blocks}
for k, v in NEW.items():
    assert by[k]['md'] == b.B[k], k + ' changed since the turn began'
    by[k]['md'] = v
(ART / 'GUIDE-SO-FAR.md').write_text('\n\n'.join(x['md'] for x in blocks) + '\n', encoding='utf-8')
(ART / 'GUIDE-SO-FAR-blocks.json').write_text(json.dumps(blocks, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('applied: ' + ', '.join(NEW))
