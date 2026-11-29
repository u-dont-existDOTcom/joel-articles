"""apply_h90.py - turn 84's Grounding Menu parts into the guide, from the repo root:

  python3 articles/bad-trips/humanize/h90-20261129/apply_h90.py

Only what read Human High in every window by itself (gate bad-trips-2026-11-12l), the last try of each:
- B298 (Body, the hands as in his Alone at 3 a.m. line) and B302 (Breath: the whisper joined to the long exhale, Buteyko
  in plain words, the hold warning last): the Breath list High 148 (p-ground-breath-fix5, 2591900e), Body in High 42
  (st-ground-breath-fix2, d7247494).
- B304 (Music, "familiar" said): High 73 (p-ground-music-fix, ea998bd7).
- B308 (Human, what to do and the anchor section linked): High 32 (p-ground-human-fix2, c6476a49).
- B310 (Time, the reminder with its reason, the decision line): High 38 (p-ground-time-fix3, c3600024).
- B312 ("in a safe environment" cut, walking and going outside one item): High 81 (p-ground-move-fix2, 54f3dab0).
Not B295 or B252 (the opening, his lines, read AI in eight wordings) and not B224 (the bridge line): both go to him.
"""
import importlib.util
import json
import pathlib

REPO = pathlib.Path(__file__).resolve().parents[4]
ART = REPO / 'articles' / 'bad-trips'
HERE = ART / 'humanize' / 'h90-20261129'
spec = importlib.util.spec_from_file_location('build_h90', HERE / 'build_h90.py')
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
APPLY = ('B298', 'B302', 'B304', 'B308', 'B310', 'B312')
blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
by = {x['id']: x for x in blocks}
for k in APPLY:
    assert by[k]['md'] == b.B[k], k + ' changed since the turn began'
    by[k]['md'] = b.NEW5[k]
(ART / 'GUIDE-SO-FAR.md').write_text('\n\n'.join(x['md'] for x in blocks) + '\n', encoding='utf-8')
(ART / 'GUIDE-SO-FAR-blocks.json').write_text(json.dumps(blocks, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('applied: ' + ', '.join(APPLY))
