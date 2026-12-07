#!/usr/bin/env python3
"""Put his answers of 2026-12-07 01:40 UTC into HUMANIZED-SO-FAR.md (round x1207c): 80a, the strategy line with medium
potatoes and beet greens and his note on beet greens; 81a, the agmatine paragraph of question 81 in place of the five
label lines. Both are content changes he approved (card C04), so they go in through the apply gate's owner path; their
humanizing stays on the list. Then the comparison gate.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1207c/apply_x1207c.py [--write]
"""
import hashlib, json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1207c as T  # noqa: E402

ARTICLE = H / 'HUMANIZED-SO-FAR.md'
LEDGER = H / 'pangram-ledger.jsonl'
GATE = H / 'COMPARE-GATE.json'
REC = HERE / 'APPLIED-X1207C.json'
WHERE = 'fix-20261108/x1207c/HIS-ANSWERS-20261207-0140.md, his answers of 2026-12-07 01:40 UTC'
WORDS80 = ("80a (and beet greens also help with bile flow and digestion, so that's a win win, but some people are sensitive "
           "to oxalates, and beet greens are high in those, like spinach. ...)")


def main(write):
    text = ARTICLE.read_text(encoding='utf-8')
    before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text.count(T.STRAT_OLD) == 1 and text.count(T.AGM_OLD) == 1
    text = text.replace(T.STRAT_OLD, T.STRAT).replace(T.AGM_OLD, T.AGM)
    G.require(str(LEDGER), [T.B.plain(T.STRAT)], owner_approved={'card': 'question 80', 'words': WORDS80, 'where': WHERE})
    G.require(str(LEDGER), [T.B.plain(T.AGM)], owner_approved={'card': 'question 81', 'words': '81 a', 'where': WHERE})
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1207c.md'); tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1207c.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-1200:], g.stderr.strip()[-300:])
    print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(text, encoding='utf-8')
    rec = json.loads(REC.read_text(encoding='utf-8')) if REC.exists() else {'about': __doc__.split('\n\n')[0], 'runs': []}
    rec['runs'].append({'applied': [
        {'key': 'strategy-a-strategy', 'whose': 'his (80a) and his note', 'check': 'owner path, question 80', 'old': T.STRAT_OLD, 'new': T.STRAT},
        {'key': 'agmatine-block', 'whose': 'mine, approved (81a)', 'check': 'owner path, question 81; ag5 31a3bcf7 AI High',
         'old': T.AGM_OLD, 'new': T.AGM}],
        'before_sha256': before, 'after_sha256': after, 'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'})
    REC.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__' and '--s4' not in sys.argv:
    main('--write' in sys.argv)


def apply_s4(write):
    """Second run: the strategy line without my Low sentence (s4, Human High in one window, 72d3014a)."""
    text = ARTICLE.read_text(encoding='utf-8')
    before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text.count(T.STRAT) == 1
    text = text.replace(T.STRAT, T.S4)
    G.require(str(LEDGER), [T.B.plain(T.S4)])
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1207c.md'); tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1207c.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-600:], g.stderr.strip()[-300:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(text, encoding='utf-8')
    rec = json.loads(REC.read_text(encoding='utf-8'))
    rec['runs'].append({'applied': [{'key': 'strategy-a-strategy', 'whose': 'his (80a) and his note; my sentence cut',
                                     'check': 'checks-1207c3 s4, Human High in one window (72d3014a)',
                                     'why': 'my "That gets you close to the target, and the rest comes from your other food." read Human Low '
                                            '(29de9493); saying the sum (110267a2) or joining it (b107cce2) read worse; the menu above gives '
                                            'the numbers to add up', 'old': T.STRAT, 'new': T.S4}],
                        'before_sha256': before, 'after_sha256': after, 'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'})
    REC.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__' and '--s4' in sys.argv:
    apply_s4('--write' in sys.argv)
