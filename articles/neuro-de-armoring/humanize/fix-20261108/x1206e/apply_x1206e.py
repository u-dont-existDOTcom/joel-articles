#!/usr/bin/env python3
"""Put round x1206e's sulforaphane line into HUMANIZED-SO-FAR.md (after Joel refused card W-P76 on 2026-12-06 20:55 UTC):
the Glutamate Shield's "Function:" paragraph, redone for the reader first (both things it does first, how second, the
one human study after the claim it shows). Through the apply gate (its check by itself read Human High in every window),
then the comparison gate and the fidelity check. The potassium stretch waits for its science paragraph.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1206e/apply_x1206e.py [--write]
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
import texts_x1206e as T  # noqa: E402

ARTICLE = H / 'HUMANIZED-SO-FAR.md'
LEDGER = H / 'pangram-ledger.jsonl'
GATE = H / 'COMPARE-GATE.json'
REC = HERE / 'APPLIED-X1206E.json'
OLD_FN = ('Function: It acts as a "Guardian of the Proteasome," preventing the premature degradation of the cleanup machinery '
          'you are working so hard to build. Sulforaphane is also a potent Nrf2 activator; if you are in a "Glutamate '
          'Storm," it helps clear oxidative stress.')


def main(write):
    text = ARTICLE.read_text(encoding='utf-8')
    before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text.count(OLD_FN) == 1
    text = text.replace(OLD_FN, T.FN16)
    changes = [('sulforaphane', OLD_FN, T.FN16, 'checks-1206e14 fn16, Human High in one window (02fb1733); its stretch with '
                'the sprouts and NAC lines, checks-1206e14 fst6, Human High 138, Medium 4 (the NAC line\'s "Turns down '
                'glutamate release.", as it stands) (a9671563)',
                'card W-P76 refused (his message of 20:55 UTC: the card\'s studies opened sentences out of nowhere); redone '
                'for the reader: what it does for a Glutamate Storm first (tie up glutamate, clear oxidative stress, the '
                'post\'s own point), how (glutathione, made partly from glutamate, so making more glutathione uses up some of the extra glutamate), the one human '
                'study after the claim; the post\'s proteasome point kept in the form that holds (Liu 2014, in mice: the '
                'proteasome and autophagy), tied to the keto weeks\' repair. Cut: the name Nrf2 (the reader can\'t act on '
                'it; with it the sentence read Human Medium, 5a58f6d4) and "preventing the premature degradation of the '
                'cleanup machinery you are working so hard to build" (no source shows that; Liu 2014 shows the cleanup '
                'boosted)')]
    G.require(str(LEDGER), [T.plain(T.FN16)])
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1206e.md')
    tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8'))
    cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1206e.gate.json')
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
