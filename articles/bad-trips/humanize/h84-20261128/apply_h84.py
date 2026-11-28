"""apply_h84.py - turn 78's checked texts into the guide, from the repo root:

  python3 articles/bad-trips/humanize/h84-20261128/apply_h84.py         B171, B211, B212 (done first)
  python3 articles/bad-trips/humanize/h84-20261128/apply_h84.py joins   B173 and B176, after the section's checks

- B171, without the sale clause (his round-63 wish: "i don't necessarily want to say i sell it in this guide since then it
  looks like a sales pitch"), its last sentence in his words for where ("ppl can find it in some places growing (railroad
  vine is one name used)"), "still" out since it answered the cut clause: try 5, Human High 59 in one window by itself
  (6d32671e).
- B211 and B212, Niacin's first two paragraphs, without "although I supply it" (the same wish) and with what turn 75's
  fresh read found (h83 reads/READS-ns1.md: "Flushing niacin" read as flushing it out; the Latin name for the plant the
  line before calls beach morning glory; who orthomolecular doctors are): try 3, Human High 93 in one window, the two
  together (6c29346c).
- B173 stays his round-63 version: my "settle" for the nausea's "smooth" read Medium 16 by itself (f48a19c7), where his
  "smooth ... smooth" read High 88 (9bae6cd1).
- joins: B173's first two sentences joined with ", but" (his way 8), Human High 89 in one window by itself (32220667),
  and B176's two sentences joined the same way, the rushing line in the order of his post ("I was rushing to help and may
  have given more than I would now"), Human High 142 in one window with B174 (68297744), where every earlier wording read
  below High. With both, Beach Morning Glory reads Human High 322 in one window (1fcf0738): the section is done.
apply_gate.py runs first, on every text of mine here.
"""
import importlib.util
import json
import pathlib
import sys

REPO = pathlib.Path(__file__).resolve().parents[4]
ART = REPO / 'articles' / 'bad-trips'
HERE = ART / 'humanize' / 'h84-20261128'
sys.path.insert(0, str(REPO / 'tools' / 'humanization'))
import apply_gate  # noqa: E402

spec = importlib.util.spec_from_file_location('build_h84', HERE / 'build_h84.py')
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
NEW = {'B171': b.B171_T5, 'B211': b.B211_N2, 'B212': b.B212_N4}
if sys.argv[1:] == ['joins']:
    NEW = {'B173': b.B173_J, 'B176': b.B176_J}
    b.T0 = {k: b.B[k] for k in NEW}

apply_gate.require(ART / 'humanize' / 'pangram-ledger.jsonl', list(NEW.values()))
blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
by = {x['id']: x for x in blocks}
for k, v in NEW.items():
    assert by[k]['md'] == b.T0[k], k + ' changed since the turn began'
    by[k]['md'] = v
(ART / 'GUIDE-SO-FAR.md').write_text('\n\n'.join(x['md'] for x in blocks) + '\n', encoding='utf-8')
(ART / 'GUIDE-SO-FAR-blocks.json').write_text(json.dumps(blocks, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('applied: ' + ', '.join(NEW))
