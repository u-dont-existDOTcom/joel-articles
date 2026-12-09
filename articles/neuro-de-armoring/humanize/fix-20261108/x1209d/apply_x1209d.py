"""Round x1209d into HUMANIZED-SO-FAR.md: card W-AGM-NUMB, approved by him at 2026-12-09 12:41 UTC (pasted in chat at 12:42,
x1209d/ANSWERS-X1209D-20261209-1242.json): his agmatine numbness paragraph as my tested try T9 (the boundary part with it,
d0abcb87: Human 0% AI, one Human High window of 592 words).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209d/apply_x1209d.py [--write]
"""
import hashlib, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1209d as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'; GATE = H / 'COMPARE-GATE.json'
HIS = {'card': 'W-AGM-NUMB', 'where': 'his answer of 2026-12-09 12:41 UTC (x1209d/ANSWERS-X1209D-20261209-1242.json)',
       'words': 'my tested try T9, approved as it stands: https://www.pangram.com/history/d0abcb87-39e2-401c-bd3b-725fed6da344'}


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.A, 'the article changed since x1209d was pinned'
    after_text = T.article_with(T.TRIES['T9'])
    G.require(str(LEDGER), [T.plain(T.TRIES['T9'])], owner_approved=HIS)
    after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1209d.md'); tmp.write_text(after_text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1209d.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-900:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    (HERE / 'APPLIED-X1209D.json').write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{
        'applied': [{'key': 'AGM-NUMB', 'old': T.NUMB, 'new': T.TRIES['T9'], 'his': 'his paragraph (x1123c); card W-AGM-NUMB approved'}],
        'before_sha256': before, 'after_sha256': after,
        'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]}, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
