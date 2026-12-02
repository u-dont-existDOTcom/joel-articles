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
         'p46ex': 'model text (the post and the science pass), mine to fix',
         'p47': 'model text (the post), mine to fix', 'p50': 'model text (the post), mine to fix',
         'p66': 'HIS version (Y-90, 2026-11-04): put in by mistake, then reverted; it goes on a card',
         'p60': 'mine (Y-82, which he approved on 2026-11-04)',
         'p55': 'model text (the post), mine to fix', 'p72': 'model text (the post), mine to fix'}


def _norm(t):
    return T.plain(t).replace('\u201c', '"').replace('\u201d', '"').replace('\u2019', "'").replace('\u2018', "'")


def his_versions():
    """Every version of his on record in this lane: the "your_version" of each card answer and the "his_version" (or
    "his", "his_words", "his_text") of any record, such as the versions he sent in a message (2026-12-02: P59 was his
    version from his message of 2026-11-04 10:01 UTC, recorded in fix-20261104/b081/APPLIED-B081.json, not on a card)."""
    out = []
    for f in H.glob('fix-*/**/*.json'):
        if '/checks' in str(f) or f.name.startswith(('TEXTS', 'PREDICTIONS', 'RESULTS')):
            continue
        try:
            d = json.loads(f.read_text(encoding='utf-8'))
        except (ValueError, OSError):
            continue
        stack = [d]
        while stack:
            x = stack.pop()
            if isinstance(x, dict):
                for k, v in x.items():
                    if k in ('your_version', 'his_version', 'his', 'his_words', 'his_text') and isinstance(v, str) \
                            and len(v) > 40:
                        out.append((f.name, x.get('id') or x.get('card') or k, _norm(v)))
                    else:
                        stack.append(v)
            elif isinstance(x, list):
                stack.extend(x)
    for pat in ('fix-*/**/HIS-MESSAGE*.md', 'fix-*/**/JOEL-MESSAGE*.md', 'fix-*/**/joel-*message*.txt'):
        for f in H.glob(pat):
            out.append((f.name, 'his message', _norm(f.read_text(encoding='utf-8', errors='ignore'))))
    return out


def check_whose(keys):
    """2026-12-02: I put a change to P66 in as model text, though it was his version on card Y-90; a change to his own
    words goes on a card (AGENTS.md). So before any write, a paragraph whose old text holds a sentence of one of his
    card versions is refused unless WHOSE says it is his and he approved the change here."""
    his = his_versions()
    bad = []
    for k in keys:
        old = _norm(T.OLD[k])
        sents = [s.strip() for s in old.replace('!', '.').split('. ') if len(s.split()) >= 6]
        for name, cid, v in his:
            hit = [s for s in sents if s[:50] in v]
            if hit and not WHOSE[k].startswith('HIS, approved'):
                bad.append('%s: "%s..." is in his version on card %s (%s); it goes on a card, not in'
                           % (k, hit[0][:60], cid, name))
                break
    return bad


def main(keys, write):
    bad = check_whose(keys)
    for b in bad:
        print('REFUSED', b)
    if bad and write:
        raise SystemExit(1)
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
