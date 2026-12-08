"""His answers of 2026-12-08 00:52 UTC into HUMANIZED-SO-FAR.md through the owner path: his Scenario C (card W-SCEN-C,
15c82597 Human High), his Weeks 1-2 lines (W-W12, 414e1b6d Human High), his Weeks 3-7 lines (W-W37, d92b65dd Human
High), and his "let's change the fire to: "DMSO (or niacin if you can handle the heat flush)"" (Q-FIRE).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1207h/apply_x1207h.py [--write]
"""
import hashlib, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1207h as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'; GATE = H / 'COMPARE-GATE.json'
WHERE = 'fix-20261108/x1207h/ANSWERS-X1207G-20261208-0052.json, his answers of 2026-12-08 00:52 UTC'
ANS = {i['id']: i for i in json.loads((HERE / 'ANSWERS-X1207G-20261208-0052.json').read_text(encoding='utf-8'))['items']}
CHANGES = [
    ('sc', 'W-SCEN-C', T.SC_OLD, '\n\n'.join(T.SC)),
    ('w12', 'W-W12', T.W12_OLD, '\n\n'.join(T.W12)),
    ('rescue', 'Q-FIRE', T.RESCUE_OLD, T.RESCUE_HIS),
    ('w37', 'W-W37', T.W37_OLD, '\n\n'.join(T.W37)),
]


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    applied = []
    for key, card, old, new in CHANGES:
        assert text.count(old) == 1, key
        text = text.replace(old, new)
        words = ANS[card]['comment'].strip()
        for para in new.split('\n\n'):
            if len(para.split()) >= 8:
                G.require(str(LEDGER), [T.plain(para)], owner_approved={'card': card, 'words': words, 'where': WHERE})
        applied.append({'key': key, 'card': card, 'old': old, 'new': new})
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1207h.md'); tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1207h.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-1500:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(text, encoding='utf-8')
    (HERE / 'APPLIED-X1207H.json').write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{
        'applied': applied, 'before_sha256': before, 'after_sha256': after,
        'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]}, indent=1, ensure_ascii=False) + '\n',
        encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
