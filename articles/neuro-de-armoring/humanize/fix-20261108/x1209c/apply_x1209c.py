"""Round x1209c into HUMANIZED-SO-FAR.md: his own version of the lion's mane first sentence, from his answer of 2026-12-09
01:45 UTC to card W-LMA-WHO (his check dd1c6965, Human High 85; in the boundary part 6e27e751, inside a High window of
518 words).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209c/apply_x1209c.py [--write]
"""
import hashlib, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1209c as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'; GATE = H / 'COMPARE-GATE.json'
HIS = {'card': 'W-LMA-WHO', 'where': 'his answer of 2026-12-09 01:45 UTC (x1209c/ANSWERS-X1209B-20261209-0145.json; his version '
       'read back from his check, fix-20261108/joel-20261209-0145-message.txt)',
       'words': 'his own version, checked by him: https://www.pangram.com/history/dd1c6965-27dc-430c-8d17-44d2ee4f59b5'}


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.A, 'the article changed since x1209c was pinned'
    after_text = T.article_after()
    (para,) = [p for p in after_text.split('\n\n') if T.LMA_HIS in p]
    G.require(str(LEDGER), [T.plain(para)], owner_approved=HIS)
    after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1209c.md'); tmp.write_text(after_text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1209c.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-900:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    (HERE / 'APPLIED-X1209C.json').write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{
        'applied': [{'key': 'LMA', 'old': T.LMA_OLD, 'new': T.LMA_HIS, 'his': 'his own words, card W-LMA-WHO revised'}],
        'before_sha256': before, 'after_sha256': after,
        'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]}, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
