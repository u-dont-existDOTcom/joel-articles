#!/usr/bin/env python3
"""Put his answers of 2026-12-07 21:32 UTC into HUMANIZED-SO-FAR.md (round x1207f): 85 his Scenario A (ef829e3e, Human
High), with Scenario A's step number in the jamming game fixed to match; 86 his agmatine paragraphs (cc8635db, Human
High); 87a; his Systema link where the article asks a reader to calm down. All his, through the owner path.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1207f/apply_x1207f.py [--write]
"""
import hashlib, json, pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1207f as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'; GATE = H / 'COMPARE-GATE.json'
REC = HERE / 'APPLIED-X1207F.json'
WHERE = 'fix-20261108/x1207f/HIS-ANSWERS-20261207-2132.md, his answers of 2026-12-07 21:32 UTC'
CARDS = {'sa': ('question 85', '85 ... now all human high: ef829e3e'), 'p46': ('question 85, Scenario A\'s steps renumbered', 'Step 2: Apply the Jammer approach'),
         'agm': ('question 86', '86 ... now it\'s all human high: cc8635db'), 't87': ('question 87', '87 a'),
         'sys': ('his Systema instruction', "i'd like to add that anywhere people need to relax (just a simple link is fine no need to explain it again)")}


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    steps = [('sa', T.SA_OLD, T.SA), ('p46', T.P46_OLD, T.P46_NEW), ('agm', T.AGM_OLD, T.AGM), ('t87', T.T87_OLD, T.T87)] + \
            [('sys', a, b) for a, b in T.SYSLINKS]
    applied = []
    for key, old, new in steps:
        assert text.count(old) == 1, (key, old[:50])
        text = text.replace(old, new)
        card, words = CARDS[key]
        for seg in new.split('\n\n'):
            para = [p for p in text.split('\n\n') if seg[:60] in p][0]
            G.require(str(LEDGER), [re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', para)], owner_approved={'card': card, 'words': words, 'where': WHERE})
        applied.append({'key': key, 'card': card, 'old': old, 'new': new})
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1207f.md'); tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1207f.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)], capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-1800:], g.stderr.strip()[-300:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(text, encoding='utf-8')
    REC.write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{'applied': applied, 'before_sha256': before, 'after_sha256': after,
                   'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]}, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
