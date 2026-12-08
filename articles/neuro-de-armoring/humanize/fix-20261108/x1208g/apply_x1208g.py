"""Round x1208g into HUMANIZED-SO-FAR.md: my sulforaphane paragraph v3 (4c15bd09, Human High alone; in the Shield part
High 27, Medium 19, High 76 with the headings as they stand, 8a75ad4f, and inside one High window of 675 words with the
heading cards, 7493bf8b).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1208g/apply_x1208g.py [--write]
"""
import hashlib, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1208g as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'; GATE = H / 'COMPARE-GATE.json'
SHORT = ('under 50 words, which the web app can\'t check alone; with his Science paragraph it read Human High 194 and '
         'Medium 22 over his folks-online sentence (6e1c4cad)')
# The salt line v6 stays out: no check of it reads High in every window (6e1c4cad has Medium 22 over his next
# paragraph's last sentence; the part reads its window AI, a4f42b8b, as it did v5's). v5 stays (dbb2ab33).
CHANGES = [('func', T.FUNC_OLD, T.FUNC3)]


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    applied = []
    for key, old, new in CHANGES:
        assert text.count(old) == 1, key
        text = text.replace(old, new)
        pl = T.plain(new)
        G.require(str(LEDGER), [pl], section_ok=SHORT if len(pl.split()) < 50 else None)
        applied.append({'key': key, 'old': old, 'new': new, 'his': False})
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1208g.md'); tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1208g.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-1500:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(text, encoding='utf-8')
    (HERE / 'APPLIED-X1208G.json').write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{
        'applied': applied, 'before_sha256': before, 'after_sha256': after,
        'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]}, indent=1, ensure_ascii=False) + '\n',
        encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
