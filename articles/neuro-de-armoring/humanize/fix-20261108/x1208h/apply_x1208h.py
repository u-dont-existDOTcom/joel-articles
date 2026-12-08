"""Round x1208h into HUMANIZED-SO-FAR.md: his answers of 2026-12-08 21:52 UTC (ANSWERS-X1208G-20261208-2152.json):
W-SHIELD-HEADS approved (the Part 3 headings, and the five links to them on their new anchors), W-SHIELD-DOSE approved (my
wording of his dose sentence, fa9ea817 Human High), and his own Science paragraph from W-SHIELD-CORT's comment (his check
a34577f2, Human High 186, one window).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1208h/apply_x1208h.py [--write]
"""
import hashlib, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1208h as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'; GATE = H / 'COMPARE-GATE.json'
WHERE = 'his answers of 2026-12-08 21:52 UTC, pasted in chat (fix-20261108/x1208h/ANSWERS-X1208G-20261208-2152.json)'
DOSE = {'card': 'W-SHIELD-DOSE', 'where': WHERE,
        'words': 'approved as my wording on the card; tested https://www.pangram.com/history/fa9ea817-f57a-4032-ae2a-f70e31b4b389'}
SCI = {'card': 'W-SHIELD-CORT', 'where': WHERE,
       'words': 'his own version in the card\'s comment box, with his check https://www.pangram.com/history/a34577f2-bcef-4332-a5c6-3487afa85d68'}


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.A, 'the article changed since x1208h was pinned'
    after_text = T.article_after()
    G.require(str(LEDGER), [T.plain(T.AGM_NEW)], owner_approved=DOSE)
    for p in (T.SCI1, T.SCI2):
        G.require(str(LEDGER), [T.plain(p)], owner_approved=SCI)
    after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1208h.md'); tmp.write_text(after_text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1208h.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-1800:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    (HERE / 'APPLIED-X1208H.json').write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{
        'headings': T.HEADINGS, 'anchors': T.ANCHORS,
        'applied': [{'key': 'dose', 'old': T.AGM_OLD, 'new': T.AGM_NEW, 'his': 'approved card W-SHIELD-DOSE'},
                    {'key': 'science', 'old': T.SCI_OLD, 'new': T.SCI1 + '\n\n' + T.SCI2, 'his': 'his own words, card W-SHIELD-CORT'}],
        'before_sha256': before, 'after_sha256': after,
        'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]}, indent=1, ensure_ascii=False) + '\n',
        encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
