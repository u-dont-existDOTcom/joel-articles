"""Round x1209i into HUMANIZED-SO-FAR.md: his answers of 2026-12-09 16:38 UTC to the x1209h page (owner path, card C04).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209i/apply_x1209i.py [--write]
"""
import hashlib, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1209i as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'; GATE = H / 'COMPARE-GATE.json'
WHERE = 'his answers of 2026-12-09 16:38 UTC (x1209i/ANSWERS-X1209H-20261209-1638.json)'


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.A, 'the article changed since x1209i was pinned'
    after_text = T.article_after()
    for card, para, words in (('W-PERRY', T.PERRY_NEW, 'approved: "a" for "his"'),
                              ('W-SLIP-DCS', T.DCS_NEW, 'approved: "of" for "to"'),
                              ('W-SLIP-NAC', T.NAC_NEW, 'approved: "helps with"'),
                              ('W-SLIP-NAC', T.SULF_NEW, 'his note "p2 should be switched with p3", his check https://www.pangram.com/history/c2cb0a7a-cf3c-460f-8843-a9323b59b8ad'),
                              ('W-SLIP-WHETHER', T.WHETHER_NEW, 'his own version, revised: "everyone\'s different was overcompletion plus too short"')):
        G.require(str(LEDGER), [T.plain(para)], owner_approved={'card': card, 'words': words, 'where': WHERE})
    after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1209i.md'); tmp.write_text(after_text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1209i.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-700:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    (HERE / 'APPLIED-X1209I.json').write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{
        'applied': [{'card': 'W-PERRY', 'old': T.PERRY, 'new': T.PERRY_NEW},
                    {'card': 'W-SLIP-DCS', 'old': T.DCS, 'new': T.DCS_NEW},
                    {'card': 'W-SLIP-NAC', 'old': T.NAC, 'new': T.NAC_NEW},
                    {'card': 'W-SLIP-NAC (his switch)', 'old': T.SPROUTS + '\n\n' + T.SULF, 'new': T.SULF_NEW},
                    {'card': 'W-SLIP-WHETHER', 'old': T.WHETHER, 'new': T.WHETHER_NEW}],
        'before_sha256': before, 'after_sha256': after,
        'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]}, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
