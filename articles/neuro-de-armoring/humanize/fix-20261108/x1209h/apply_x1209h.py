"""Round x1209h into HUMANIZED-SO-FAR.md: his own version of the UMP section's last two paragraphs, from his message of
2026-12-09 15:14 UTC (his check 63141ff3, one Human High window of 830 words over them and the 5-HTP section after).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209h/apply_x1209h.py [--write]
"""
import hashlib, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1209h as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'; GATE = H / 'COMPARE-GATE.json'
HIS = {'card': 'his UMP fix (no card: he fixed the section himself)', 'where': 'his message of 2026-12-09 15:14 UTC '
       '(fix-20261108/joel-20261209-1514-message.txt)',
       'words': 'his own version, checked by him: https://www.pangram.com/history/63141ff3-7da6-4c73-ba83-b970afde4053'}


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.A, 'the article changed since x1209h was pinned'
    after_text = T.article_after()
    paras = [p for p in after_text.split('\n\n') if p in (T.SE_HIS, T.REM_HIS)]
    assert len(paras) == 2
    G.require(str(LEDGER), [T.plain(p) for p in paras], owner_approved=HIS)
    after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1209h.md'); tmp.write_text(after_text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1209h.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-900:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    (HERE / 'APPLIED-X1209H.json').write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{
        'applied': [{'key': 'UMP-SE', 'old': T.SE_OLD, 'new': T.SE_HIS, 'his': 'his own words'},
                    {'key': 'UMP-REM', 'old': T.REM_OLD, 'new': T.REM_HIS, 'his': 'his own words'}],
        'before_sha256': before, 'after_sha256': after,
        'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]}, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
