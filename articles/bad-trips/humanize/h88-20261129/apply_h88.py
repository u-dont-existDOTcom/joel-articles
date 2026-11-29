"""apply_h88.py - his version of B196 and B197 into the guide, whole, from the repo root:

  python3 articles/bad-trips/humanize/h88-20261129/apply_h88.py

His message of 2026-11-29 12:56 UTC (HIS-MESSAGE-20261129-1256.md): his check, Human High (59a06cec, "hum high conf");
ours of his text through the API, Human High 101 in one window (43b8f0c5); the section with it, Human High 375 in one
window (f6cfb378): Shungite, Holy Water is done. His words as his message has them; the bold on "I made the mistake of
directly smelling ozone gas" kept from the guide's B197 (a paste into the chat loses it). His content goes in at once
(R-approved-goes-in), so no gate.
"""
import importlib.util
import json
import pathlib

REPO = pathlib.Path(__file__).resolve().parents[4]
ART = REPO / 'articles' / 'bad-trips'
HERE = ART / 'humanize' / 'h88-20261129'
spec = importlib.util.spec_from_file_location('build_h88', HERE / 'build_h88.py')
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
NEW = {'B196': b.B196_HIS, 'B197': b.B197_HIS}
blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
by = {x['id']: x for x in blocks}
for k, v in NEW.items():
    assert by[k]['md'] == b.B[k], k + ' changed since the turn began'
    by[k]['md'] = v
(ART / 'GUIDE-SO-FAR.md').write_text('\n\n'.join(x['md'] for x in blocks) + '\n', encoding='utf-8')
(ART / 'GUIDE-SO-FAR-blocks.json').write_text(json.dumps(blocks, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('applied: ' + ', '.join(NEW))
