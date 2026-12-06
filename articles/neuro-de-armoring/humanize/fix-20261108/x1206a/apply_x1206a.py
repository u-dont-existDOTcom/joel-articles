#!/usr/bin/env python3
"""Put round x1206a's PS changes into HUMANIZED-SO-FAR.md: the dose paragraph (the taught writer's version A, with the
two stress studies linked, and the note about phosphatidylcholine moved into it), the cut of the section "Agmatine vs PS
vs Phosphatidylcholine", the food paragraph (tuna caution where tuna is named, the vague hedge said plainly) and the
catch's last clause (the study that tried the higher doses named by its year). Each new paragraph through the apply gate
(tools/humanization/apply_gate.py: a check of it by itself read Human High in every window), then the comparison gate
(compare_read.py gate on the article as it would be written) and the fidelity check.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1206a/apply_x1206a.py [--write]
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
import texts_x1206a as T  # noqa: E402

ARTICLE = H / 'HUMANIZED-SO-FAR.md'
LEDGER = H / 'pangram-ledger.jsonl'
GATE = H / 'COMPARE-GATE.json'
KEYS = H / 'FIDELITY-KEYS.json'
REC = HERE / 'APPLIED-X1206A.json'

CHANGES = [  # (key, old, new, the check that let it in, why)
    ('dose', T.OLD['dose'], T.NEW['dose_pc2b'], 'checks-1206h d8, Human High in one window (b71621d0)',
     "the dose said why 400 mg, with the two studies linked (both checked: Hellhammer 2004 tested 400/600/800 mg, 2014 "
     "200/400 mg); the one point of the cut section the reader acts on (don't buy phosphatidylcholine for PS) moved here"),
    ('tools', T.OLD['tools'], '', 'no new text; the PC point is in the dose paragraph above',
     "the section repeated the PS part above, its 'PS can push low-cortisol people into flatness' contradicts his catch "
     "(no group's cortisol went too low), and its agmatine warning is in the Agmatine Warning at the top and the Shield's "
     "'Poor fit' line; R-cut-repeats, R-cuts-shown"),
    ('food', T.FOOD, T.FOOD_8, 'checks-1206h f8, Human High in one window (fdf49f61)',
     "how much mackerel gives the 400 mg dose said right after its figure, with what 'harder to compare' meant (the stress "
     "studies tested capsules, not fish); tuna's mercury caution joined to tuna (read-1206a F1.7)"),
    ('catch_end', T.OLD['catch_end'], T.CATCH_END_2, 'checks-1206b c2, Human High in one window (c3c20f84)',
     "the clause said the higher doses didn't work 'in the trial', but the main trial it cites tested only 200 and 400 mg; "
     "600 and 800 mg were in the 2004 study"),
]


def main(write):
    text = ARTICLE.read_text(encoding='utf-8')
    before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    i = text.index('⚠️ The catch, again')
    catch_new = text[i:text.index('\n', i)].replace(T.OLD['catch_end'], T.CATCH_END_2)
    G.require(str(LEDGER), [T.plain(T.NEW['dose_pc2b']), T.plain(T.FOOD_8), T.plain(catch_new)])
    for k, old, new, _, _ in CHANGES:
        assert text.count(old) == 1, k
        text = text.replace(old, new, 1)
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1206a.md')
    tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8'))
    cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1206a.gate.json')
    tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-900:], g.stderr.strip()[-300:])
    subprocess.run([sys.executable, str(ROOT / 'tools/humanization/fidelity_keys.py'), 'check', str(KEYS), str(tmp)])
    print(before[:8], '->', after[:8])
    if not write:
        return
    assert 'PASS' in g.stdout, 'the comparison gate does not pass'
    ARTICLE.write_text(text, encoding='utf-8')
    rec = json.loads(REC.read_text(encoding='utf-8')) if REC.exists() else {'about': __doc__.split('\n\n')[0], 'runs': []}
    rec['runs'].append({'applied': [{'key': k, 'whose': 'mine (model text)', 'check': c, 'why': w, 'old': o, 'new': n}
                                    for k, o, n, c, w in CHANGES],
                        'before_sha256': before, 'after_sha256': after})
    REC.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written', after[:8])


if __name__ == '__main__':
    main('--write' in sys.argv)
