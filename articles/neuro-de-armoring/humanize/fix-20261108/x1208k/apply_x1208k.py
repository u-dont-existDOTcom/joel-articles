"""Round x1208k into HUMANIZED-SO-FAR.md: his answers of 2026-12-08 23:31 UTC (ANSWERS-X1208J-20261208-2331.json):
W-SHIELD-BARE approved (the Part 3 and Electrolytes headings without their bracketed subtitles; the Electrolytes link on
its new anchor), W-SHIELD-CORT2 approved (try C on his corticosteroid and folks-online sentences, 465e9c37 one Human High
window in the part, 952b068e Human High alone); and, as W-SHIELD-BARE said, the other Parts' headings the same way (Part 1
and its A to E, Part 4, Part 5), each checked in its part (checks-1208ap), with their links on the new anchors.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1208k/apply_x1208k.py [--write]
"""
import hashlib, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1208k as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'; GATE = H / 'COMPARE-GATE.json'
WHERE = 'his answers of 2026-12-08 23:31 UTC, pasted in chat (fix-20261108/x1208k/ANSWERS-X1208J-20261208-2331.json)'
CORT = {'card': 'W-SHIELD-CORT2', 'where': WHERE,
        'words': 'approved as my wording on the card; tested https://www.pangram.com/history/952b068e-3a33-4100-a13e-b322168fb0c0'}


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.A, 'the article changed since x1208k was pinned'
    after_text = T.article_after()
    (para,) = [p for p in after_text.split('\n\n') if T.CORT_C in p]
    G.require(str(LEDGER), [T.plain(para)], owner_approved=CORT)
    old_anchors = [a for a, _ in T.CARD_ANCHORS + T.OTHER_ANCHORS]
    left = [a for a in old_anchors if a in after_text]
    assert not left, left
    after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1208k.md'); tmp.write_text(after_text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1208k.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-1500:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    (HERE / 'APPLIED-X1208K.json').write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{
        'headings': T.CARD_HEADINGS + T.OTHER_HEADINGS, 'anchors': T.CARD_ANCHORS + T.OTHER_ANCHORS,
        'applied': [{'key': 'cort', 'old': T.CORT_HIS, 'new': T.CORT_C, 'his': 'approved card W-SHIELD-CORT2'}],
        'before_sha256': before, 'after_sha256': after,
        'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]}, indent=1, ensure_ascii=False) + '\n',
        encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
