"""apply_h89.py - turn 83's texts into the guide, from the repo root:

  python3 articles/bad-trips/humanize/h89-20261129/apply_h89.py

His answers of 2026-11-29 13:28 UTC ("1 yes 2 2nd one") and his methyl B12, his content, so in at once (R-approved-goes-in);
each checked first anyway, all Human High in one window (laptop-h89a.jsonl), his B196 and B197 with one Medium 16 window
by themselves and High in the section (Shungite, Holy Water Human High 371; DMSO Human High 677; Creatine with Methyl B12
Human High 130). The B12 entry goes after Creatine for Brain & Bliss.
"""
import importlib.util
import json
import pathlib

REPO = pathlib.Path(__file__).resolve().parents[4]
ART = REPO / 'articles' / 'bad-trips'
HERE = ART / 'humanize' / 'h89-20261129'
spec = importlib.util.spec_from_file_location('build_h89', HERE / 'build_h89.py')
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
by = {x['id']: x for x in blocks}
for k, v in b.NEW.items():
    assert by[k]['md'] == b.B[k], k + ' changed since the turn began'
    by[k]['md'] = v
assert not any(x['id'].startswith('H89-') for x in blocks)
i = [x['id'] for x in blocks].index('H54-CREATINE')
blocks[i + 1:i + 1] = [{'id': k, 'md': v} for k, v in b.B12]
(ART / 'GUIDE-SO-FAR.md').write_text('\n\n'.join(x['md'] for x in blocks) + '\n', encoding='utf-8')
(ART / 'GUIDE-SO-FAR-blocks.json').write_text(json.dumps(blocks, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('applied: ' + ', '.join(b.NEW) + '; added: ' + ', '.join(k for k, _ in b.B12))
