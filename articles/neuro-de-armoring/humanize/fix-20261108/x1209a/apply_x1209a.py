"""Round x1209a into HUMANIZED-SO-FAR.md: my Red Line paragraph R6 (P032), tied to the few seconds at a time just before it,
with the fresh reader's three fixes of R5 (alone one window High 136, 1e07640b; the part Human 0% AI, his P033 High, only
my 11-word line Medium, 5d67f1f5).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209a/apply_x1209a.py [--write]
"""
import hashlib, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1209a as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'; GATE = H / 'COMPARE-GATE.json'


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.A, 'the article changed since x1209a was pinned'
    G.require(str(LEDGER), [T.plain(T.R6)])
    after_text = text.replace(T.P032, T.R6); after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1209a.md'); tmp.write_text(after_text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1209a.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-900:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    (HERE / 'APPLIED-X1209A.json').write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{
        'applied': [{'key': 'P032', 'old': T.P032, 'new': T.R6, 'his': 'mine (card 77 close and earlier humanizing); tested 1e07640b, 5d67f1f5; read-1209a, read-1209b'}],
        'before_sha256': before, 'after_sha256': after,
        'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]}, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
