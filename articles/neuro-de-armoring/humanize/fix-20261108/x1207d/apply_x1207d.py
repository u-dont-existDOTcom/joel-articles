#!/usr/bin/env python3
"""Put his answers of 2026-12-07 17:24 UTC into HUMANIZED-SO-FAR.md (round x1207d): 82a (the Void Bridge's three lines
out of the Glutamate Shield, cordyceps to Scenario C's add-ons), 83 (his DMSO paragraph, Human High in one window,
f3ebd644) and 84a (zinc and L-serine after the magnesium line). All three are his: his words (83) or cards he approved
(82a, 84a), so they go in through the apply gate's owner path. Then the comparison gate.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1207d/apply_x1207d.py [--write]
"""
import hashlib, json, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1207d as T  # noqa: E402

ARTICLE = H / 'HUMANIZED-SO-FAR.md'
LEDGER = H / 'pangram-ledger.jsonl'
GATE = H / 'COMPARE-GATE.json'
REC = HERE / 'APPLIED-X1207D.json'
WHERE = 'fix-20261108/x1207d/HIS-FIX-20261207-1724.md, his answers of 2026-12-07 17:24 UTC'
plain = lambda s: re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)


def main(write):
    text = ARTICLE.read_text(encoding='utf-8')
    before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    text = text.replace(T.P86_OLD, T.P86)
    vb = '\n\n'.join(T.VB_OLD)
    assert text.count(vb) == 1
    text = text.replace('\n\n' + vb, '')
    text = text.replace(T.ADDON_OLD, T.ADDON).replace(T.MAG, T.MAG + '\n\n' + T.ZINC)
    for v in T.VB_OLD:
        assert v not in text
    G.require(str(LEDGER), [plain(T.P86)], owner_approved={'card': 'question 83', 'words': '83 fixed (his paragraph, Pangram f3ebd644)', 'where': WHERE})
    G.require(str(LEDGER), [plain(T.ADDON)], owner_approved={'card': 'question 82', 'words': '82a', 'where': WHERE})
    G.require(str(LEDGER), [plain(T.ZINC)], owner_approved={'card': 'question 84', 'words': '84a', 'where': WHERE})
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1207d.md'); tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1207d.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-1500:], g.stderr.strip()[-300:])
    print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(text, encoding='utf-8')
    rec = {'about': __doc__.split('\n\n')[0], 'runs': [{'applied': [
        {'key': 'dmso-p86', 'whose': 'his (83)', 'check': 'his f3ebd644, Human High in one window', 'old': T.P86_OLD, 'new': T.P86},
        {'key': 'void-bridge', 'whose': 'his published lines, cut (82a)', 'check': 'owner path, question 82', 'old': T.VB_OLD, 'new': None,
         'where_it_went': 'UMP and 5-HTP: already in Part 2, the timeline, Scenario C and the cautions at the top; cordyceps: Scenario C add-ons'},
        {'key': 'scenario-c-addons', 'whose': 'his line, cordyceps added (82a)', 'check': 'owner path, question 82', 'old': T.ADDON_OLD, 'new': T.ADDON},
        {'key': 'shield-zinc-serine', 'whose': 'mine, approved (84a)', 'check': 'owner path, question 84', 'old': None, 'new': T.ZINC}],
        'before_sha256': before, 'after_sha256': after, 'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]}
    REC.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
