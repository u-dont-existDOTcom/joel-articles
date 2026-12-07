#!/usr/bin/env python3
"""Round x1207e's changes to HUMANIZED-SO-FAR.md, after his "don't stop until you need help" of 2026-12-07 18:47 UTC.
Each change is (key, old, new, how it passes the gate): a check of mine that read Human High, or his standing rule.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1207e/apply_x1207e.py KEY [KEY ...] [--write]
"""
import hashlib, json, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1207e as T  # noqa: E402

ARTICLE = H / 'HUMANIZED-SO-FAR.md'
LEDGER = H / 'pangram-ledger.jsonl'
GATE = H / 'COMPARE-GATE.json'
REC = HERE / 'APPLIED-X1207E.json'
plain = lambda s: re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)
DASH_RULE = {'card': 'his standing rule on dashes (memory 2026-11, "no everything should be the 2 dashes not em-dash"; '
                     'ranges as the timeline has them)', 'words': 'yes make that swapping standard',
             'where': 'preferences, the typographic swap; the timeline line "NAC 1.8–2.4g divided"'}

OBVIOUS = {'card': 'his rule on obvious corrections', 'words': 'no need to ask me for obvious corrections',
           'where': 'preferences; the post\'s own layout in source/substack-editor-20260928.html'}

CHANGES = {
    'plus1': (T.PLUS1_OLD, T.PLUS1_NEW, 'check', 'p46 5342d3a0 Human High', 'the stray "+1" from the published post'),
    'nac-range': (T.NAC_NOW, T.NAC, 'owner', DASH_RULE, 'spaced en dash in the NAC range'),
}
for _i, (_a, _b) in enumerate(T.RUNON):
    CHANGES['runon%d' % _i] = (_a, _b, 'owner', OBVIOUS, 'words run together from the flattened post, or a broken link')


def main(keys, write):
    text = ARTICLE.read_text(encoding='utf-8')
    before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    applied = []
    for k in keys:
        old, new, how, why, what = CHANGES[k]
        assert text.count(old) == 1, k
        text = text.replace(old, new)
        paras = [p for p in text.split('\n\n') if any(seg and seg[:60] in p for seg in new.split('\n\n'))]
        for para in paras:
            if how == 'check':
                G.require(str(LEDGER), [plain(para)])
            else:
                G.require(str(LEDGER), [plain(para)], owner_approved=why)
        applied.append({'key': k, 'what': what, 'gate': why if how == 'check' else why['card'], 'old': old, 'new': new})
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1207e.md'); tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1207e.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-900:], g.stderr.strip()[-300:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(text, encoding='utf-8')
    rec = json.loads(REC.read_text(encoding='utf-8')) if REC.exists() else {'about': __doc__.split('\n\n')[0], 'runs': []}
    rec['runs'].append({'applied': applied, 'before_sha256': before, 'after_sha256': after,
                        'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'})
    REC.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main([a for a in sys.argv[1:] if not a.startswith('--')], '--write' in sys.argv)
