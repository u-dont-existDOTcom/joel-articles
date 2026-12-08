"""His answer of 2026-12-08 12:10 UTC to card 92 into HUMANIZED-SO-FAR.md through the owner path (his NAC and sprouts
lines, 2e9d03bc Human High; in place with the Function paragraph after them, 523265b3 Human High), and one tested change
of mine: Strategy A's salt line cut to what the potassium science doesn't say, with the "Potassium:" label it led into
(after read-1208i F1.3, "don't add any extra salt": dbb2ab33, Human High in one window with the Science line).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1208c/apply_x1208c.py [--write]
"""
import hashlib, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1208c as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'; GATE = H / 'COMPARE-GATE.json'
WORDS = 'his revised version on card W-SHIELD-SN, with his check https://www.pangram.com/history/2e9d03bc-14dc-4416-bbc4-1ccb4d0f8baf'
WHERE = 'his answer of 2026-12-08 12:10 UTC, pasted in chat (fix-20261108/x1208c/ANSWERS-X1208B-20261208-1210.json)'
SHORT = 'under 50 words, which the web app can\'t check alone; read High in every window of the text it is in'
CHANGES = [('nac_sprouts', T.OLD, T.NEW, True), ('salt', T.SA_NOW, T.SA5, False)]


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    applied = []
    for key, old, new, his in CHANGES:
        assert text.count(old) == 1, key
        text = text.replace(old, new)
        for para in [p for p in new.split('\n\n') if len(p.split()) >= 8]:
            pl = T.plain(para)
            if his and para != T.FUNC:
                G.require(str(LEDGER), [pl], owner_approved={'card': 'W-SHIELD-SN', 'words': WORDS, 'where': WHERE})
            else:
                G.require(str(LEDGER), [pl], section_ok=SHORT if len(pl.split()) < 50 else None)
        applied.append({'key': key, 'old': old, 'new': new, 'his': his})
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1208c.md'); tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1208c.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-1500:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(text, encoding='utf-8')
    (HERE / 'APPLIED-X1208C.json').write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{
        'applied': applied, 'before_sha256': before, 'after_sha256': after,
        'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]}, indent=1, ensure_ascii=False) + '\n',
        encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
