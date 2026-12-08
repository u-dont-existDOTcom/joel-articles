"""Round x1208f into HUMANIZED-SO-FAR.md: three of my Shield lines, after his answer to question 94 (every ~850-word part
High): the Target with who needs more first (9608c6aa, Human High), the Menu as sentences (36b13832, Human High with his
Strategy line) and the Strategy B line said straight (4ee0c27b, Human High with his Strategy line).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1208f/apply_x1208f.py [--write]
"""
import hashlib, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1208f as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'; GATE = H / 'COMPARE-GATE.json'
WORDS = 'his revised version on card W-SHIELD-SOURCE, with his check https://www.pangram.com/history/5e9622f0-bff1-420f-9e78-518520743f47'
WHERE = 'his answer of 2026-12-08 13:11 UTC, pasted in chat (fix-20261108/x1208f/ANSWERS-X1208C-20261208-1311.json)'
SHORT = 'under 50 words, which the web app can\'t check alone; read High in every window of the text it is in'
CHANGES = [('target', T.TARGET_OLD, T.TARGET1, False), ('menu', '\n\n'.join(T.MENU_OLD), T.MENU1, False),
           ('stratb', T.STRATB_OLD, T.STRATB2, False)]


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    applied = []
    for key, old, new, his in CHANGES:
        assert text.count(old) == 1, key
        text = text.replace(old, new)
        for para in [p for p in new.split('\n\n') if len(p.split()) >= 8]:
            pl = T.plain(para)
            if his:
                G.require(str(LEDGER), [pl], owner_approved={'card': 'W-SHIELD-SOURCE', 'words': WORDS, 'where': WHERE})
            else:
                G.require(str(LEDGER), [pl], section_ok=SHORT if len(pl.split()) < 50 else None)
        applied.append({'key': key, 'old': old, 'new': new, 'his': his})
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1208f.md'); tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1208f.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-1500:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(text, encoding='utf-8')
    (HERE / 'APPLIED-X1208F.json').write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{
        'applied': applied, 'before_sha256': before, 'after_sha256': after,
        'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]}, indent=1, ensure_ascii=False) + '\n',
        encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
