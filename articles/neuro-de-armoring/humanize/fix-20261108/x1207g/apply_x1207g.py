"""Round x1207g's tested changes of mine into HUMANIZED-SO-FAR.md (2026-12-07, after his "keep going until you need my
help" of 22:38 UTC): the Weeks 3-7 lines from the hot showers to Week 8+, each read Human High (the showers paragraph by
itself, 3f7f0eb2; the rest in 001c8b42), the meaning kept, the typos "Hillybilly" and "BaselineState" fixed. A fresh
reader read them beside the published lines (read-1207i): the one finding on them, the heat ban reading as covering only
the hot and cold routine (F1.8), is fixed in the version going in.

Not going in, and why: Scenario C, whose shower reasons change (a card); Weeks 1-2's PS, fuel and rescue lines with the
87a line (the reader found the agmatine stop-sign line lost, F1.1; a card with "The Fire"); the Weeks 3-7 PS stop and the
UMP and 5-HTP lines, whose faithful versions, with UMP's trip-day warning kept, read AI (f88e6f8c, 7b318bed; a card).

Cut, said where the reader is sent: the second "No hot showers if heart rate elevated or heart-rate-variability
reduced" (now one ban covering both showers, with the Metabolic Red Line linked).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1207g/apply_x1207g.py [--write]
"""
import hashlib, json, pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1207g as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'; GATE = H / 'COMPARE-GATE.json'
REC = HERE / 'APPLIED-X1207G.json'

W12_OLD = T.T12_OLD.split('\n\nRescue:')[0]
W12_NEW = '\n\n'.join(T.T12c)
W37_OLD = 'Hot showers for the numbness' + T.T37_OLD.split('\n\nHot showers for the numbness')[1]
W37_NEW = '\n\n'.join([T.HOT_FIX] + T.T37g_TAIL[1:])


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    applied = []
    for key, old, new in [('w37', W37_OLD, W37_NEW)]:
        assert text.count(old) == 1, key
        text = text.replace(old, new)
        for para in new.split('\n\n'):
            if len(para.split()) < 8:
                continue
            short = len(T.plain(para).split()) < 50
            G.require(str(LEDGER), [T.plain(para)], section_ok=('under 50 words, which the web app can\'t check alone; '
                                                                 'read High in every window of the stretch it is in')
                      if short else None)
        applied.append({'key': key, 'old': old, 'new': new})
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1207g.md'); tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8')); cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1207g.gate.json'); tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-1800:], g.stderr.strip()[-300:]); print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(text, encoding='utf-8')
    REC.write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{'applied': applied, 'before_sha256': before,
                   'after_sha256': after, 'compare_gate': 'PASS' if 'PASS' in g.stdout else 'pending reads'}]},
                   indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
