"""Round x1208b's tested changes of mine into HUMANIZED-SO-FAR.md (2026-12-08, after his "ok continue until you need my
help as usual" of 01:24 UTC): the Aftermath (1bfba8bb), the magnesium and zinc lines (d2694484) and Strategy B's line
(15b620e6), each Human High in one window, the meaning kept. Two lines of model text cut, each one the reader can lose:
the Shield's "Goal: Stabilize voltage to prevent the "Biological Crash" (Headaches/Panic)." (it restates the Part 3
heading's "Voltage Control", and "Biological Crash" is used nowhere else; AI in every wording, 10aeb2bf, 8261ffe3) and
the Jammer's "Instructions: When the symptom wave hits, identify the Type and apply the Fix." (the scenarios after it say
what to do; AI, 929a30b3).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1208b/apply_x1208b.py [--write]
"""
import hashlib, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1208b as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'; GATE = H / 'COMPARE-GATE.json'
CHANGES = [
    ('aftermath', T.AFT_OLD, '\n\n'.join(T.AFT2)),
    ('magzinc', T.MAG_OLD + '\n\n' + T.ZINC_OLD, T.MAG + '\n\n' + T.ZINC),
    ('strategyb', T.SB_OLD, T.SB),
    ('goal', '\n\n' + T.GOAL_OLD + '\n\n', '\n\n'),
    ('jammer', '\n\n' + T.JAM_OLD + '\n\n', '\n\n'),
]
SHORT = 'under 50 words, which the web app can\'t check alone; read High in every window of the text it is in'


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    applied = []
    for key, old, new in CHANGES:
        assert text.count(old) == 1, key
        text = text.replace(old, new)
        for para in [p for p in new.split('\n\n') if len(p.split()) >= 8]:
            pl = T.plain(para)
            G.require(str(LEDGER), [pl], section_ok=SHORT if len(pl.split()) < 50 else None)
        applied.append({'key': key, 'old': old, 'new': new})
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1208b.md'); tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1208b.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-1500:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(text, encoding='utf-8')
    (HERE / 'APPLIED-X1208B.json').write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{
        'applied': applied, 'before_sha256': before, 'after_sha256': after,
        'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]}, indent=1, ensure_ascii=False) + '\n',
        encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
