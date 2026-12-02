#!/usr/bin/env python3
"""Put this turn's section B paragraphs (texts_x1201a.NEW) into HUMANIZED-SO-FAR.md, each through the apply gate
(tools/humanization/apply_gate.py: a check of the paragraph by itself, or with its neighbour when under 50 words, read
Human High in every window), after the comparison read beside the post (read-1201a, compare_read.py gate run on the
article as it would be written; lesson neuro-2026-11-25h: the comparison read comes before the checks put text in).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/apply_x1201a.py KEY ... [--write]
"""
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1201a as T  # noqa: E402

ARTICLE = H / 'HUMANIZED-SO-FAR.md'
KEYS = H / 'FIDELITY-KEYS.json'
LEDGER = H / 'pangram-ledger.jsonl'
GATE = H / 'COMPARE-GATE.json'
REC = HERE / 'APPLIED-X1201A.json'
WHOSE = {'p27': 'model text (the post), mine to fix', 'p30': 'mine (the science pass of 2026-11-07/08 on the post\'s '
         'paragraph)', 'p31': 'mine (his approved SB-40b, the Brake)', 'p32': 'mine (the science pass)',
         'p34': 'model text (the post), mine to fix', 'p35': 'his warning as published (R-his-warnings-stay: the facts '
         'stay, the words may change)', 'p41': 'mine (science card SC-52, which he approved on 2026-11-08)', 'p43': 'model text (the post), mine to fix',
         'p45': 'model text (the post and the science pass), mine to fix',
         'p46ex': 'model text (the post and the science pass), mine to fix'}


def main(keys, write):
    text = ARTICLE.read_text(encoding='utf-8')
    before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    G.require(str(LEDGER), [T.plain(T.NEW[k]) for k in keys])
    for k in keys:
        assert text.count(T.OLD[k]) == 1, k
        text = text.replace(T.OLD[k], T.NEW[k], 1)
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1201a.md')
    tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8'))
    cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1201a.gate.json')
    tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-600:], g.stderr.strip()[-300:])
    subprocess.run([sys.executable, str(ROOT / 'tools/humanization/fidelity_keys.py'), 'check', str(KEYS), str(tmp)])
    print(before[:8], '->', after[:8])
    if not write:
        return
    assert 'PASS' in g.stdout, 'the comparison gate does not pass'
    ARTICLE.write_text(text, encoding='utf-8')
    rec = json.loads(REC.read_text(encoding='utf-8')) if REC.exists() else {'about': __doc__.split('\n\n')[0], 'runs': []}
    rec['runs'].append({'applied': [{'key': k, 'whose': WHOSE[k], 'why': T.WHY[k], 'fates': T.FATES[k],
                                     'old': T.OLD[k], 'new': T.NEW[k]} for k in keys],
                        'before_sha256': before, 'after_sha256': after})
    REC.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written', after[:8])


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    main(args, '--write' in sys.argv)
