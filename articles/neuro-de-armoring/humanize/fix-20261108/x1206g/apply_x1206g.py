#!/usr/bin/env python3
"""Put the potassium stretch of Strategy A into HUMANIZED-SO-FAR.md (round x1206g): Joel's science paragraph (his fix
of 2026-12-06 22:58 UTC, f5a583af, with Na 2022 called the cohort study it is: "diet study that followed", b92c7496),
then the shortfall paragraph, the target and the source of round x1206e, each Human High by itself. Through the apply
gate, then the comparison gate and the fidelity check.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1206g/apply_x1206g.py [--write]
"""
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1206g as T  # noqa: E402

ARTICLE = H / 'HUMANIZED-SO-FAR.md'
LEDGER = H / 'pangram-ledger.jsonl'
GATE = H / 'COMPARE-GATE.json'
REC = HERE / 'APPLIED-X1206G.json'
def old_block(text):
    i = text.index('Potassium:\n\nThe Science:') + len('Potassium:\n\n')
    j = text.index('The Menu (The', i)
    return text[i:j]


def main(write):
    text = ARTICLE.read_text(encoding='utf-8')
    before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    old = old_block(text)
    new = '\n\n'.join([T.P1, T.P2D, T.E.P3, T.E.P4S1]) + '\n\n'
    text = text.replace(old, new)
    changes = [('potassium-science', old.split('\n\n')[0], T.P1, 'his f5a583af Human High; as it goes in (Na 2022 a "diet study '
                'that followed") checks-1206g8 acc4, Human High in one window (b92c7496)', 'his fix; one word made accurate: Na '
                '2022 is a cohort followed 1997 to 2006, not a trial ("diet trial that studied" to "diet study that followed")'),
               ('potassium-shortfall', '', T.P2D, 'checks-1206g10 k2h, Human High in one window (8d54fe51)', 'the shortfall and his '
                'paleo point, opening on the hedge it answers; "few of us are getting that much" for "few of us do" (read-1206i F1.6)'),
               ('potassium-target', old.split('\n\n')[1], T.E.P3, 'x1206e checks-1206e1 k3f, Human High (38c893e9)', 'what '
                '4,700mg is and who needs more; the doctor step left to the warnings at the top, which say it in full'),
               ('potassium-source', old.split('\n\n')[2], T.E.P4S1, 'x1206e checks-1206e2 k34g with the target, Human High, '
                'Medium 3 over "The Source: Food.", High (90e90681)', 'the 99mg cap with its reason')]
    G.require(str(LEDGER), [T.E.plain(T.P2D), T.E.plain(T.E.P3), T.ACC4])
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1206g.md')
    tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8'))
    cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1206g.gate.json')
    tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-900:], g.stderr.strip()[-300:])
    print(before[:8], '->', after[:8])
    if not write:
        return
    assert 'PASS' in g.stdout, 'the comparison gate does not pass'
    ARTICLE.write_text(text, encoding='utf-8')
    rec = json.loads(REC.read_text(encoding='utf-8')) if REC.exists() else {'about': __doc__.split('\n\n')[0], 'runs': []}
    rec['runs'].append({'applied': [{'key': k, 'whose': 'mine', 'check': c, 'why': w, 'old': o, 'new': n}
                                    for k, o, n, c, w in changes],
                        'before_sha256': before, 'after_sha256': after})
    REC.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
