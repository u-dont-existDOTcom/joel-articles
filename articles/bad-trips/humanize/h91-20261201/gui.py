#!/usr/bin/env python3
"""gui.py - turn 103's helper: run.py's texts/predict with the web app named as the detector, and
`python3 gui.py record BATCH FILE.json` to save what the built-in browser read back from his Pangram history
(key -> [headline, likelihood, words, "label, confidence, words; ...", ISO time, "/uuid", [flagged windows]])
as RESULTS-BATCH.json and enter it in the ledger.

The web app spends his credits, one for every hundred words (his dashboard, 2026-12-08: "1 Credit/100 Words"). `texts`
prints what the batch will cost, and `python3 gui.py spent [YYYY-MM-DD]` what the day's recorded checks came to, so a
reply can say it (lesson bad-trips-2026-12-08o)."""
import json, subprocess, sys
import run

run.DET = 'Pangram web app (his account), built-in browser, pangram_page_helpers.js (the API key is out of credits)'


def words(text):
    return len(text.split())


def cost(batch):
    """Print the words of TEXTS-BATCH.json and what they cost at one credit a hundred words."""
    d = json.loads((run.HERE / ('TEXTS-%s.json' % batch)).read_text(encoding='utf-8'))
    w = sum(words(v if isinstance(v, str) else v[0] if isinstance(v, list) else v.get('text', '')) for v in d.values())
    print('%s: %d texts, %d words, about %d of his credits (one per hundred words)' % (batch, len(d), w, round(w / 100)))


def spent(day):
    """Print the checks recorded on DAY (UTC, from each result's own time) with their words and credits."""
    n = w = 0
    for p in sorted(run.HERE.glob('RESULTS-*.json')):
        for v in json.loads(p.read_text(encoding='utf-8')).values():
            if isinstance(v, list) and len(v) > 4 and str(v[4]).startswith(day):
                n, w = n + 1, w + int(v[2])
    print('%s: %d checks, %d words, about %d of his credits (one per hundred words)' % (day, n, w, round(w / 100)))


def record(batch, src):
    out = json.loads(open(src, encoding='utf-8').read())
    p = run.HERE / ('RESULTS-%s.json' % batch)
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    r = subprocess.run([sys.executable, 'tools/humanization/pangram_ledger.py', 'results', run.L, str(p), '--detector', run.DET],
                       cwd=run.REPO, capture_output=True, text=True)
    print((r.stdout + r.stderr).strip()[-2500:])
    return r.returncode


if __name__ == '__main__':
    cmd, batch, rest = sys.argv[1], (sys.argv[2:3] or [''])[0], sys.argv[3:]
    if cmd == 'spent':
        import datetime
        spent(batch or datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d'))
    elif cmd == 'texts':
        run.texts(batch, rest)
        cost(batch)
    elif cmd == 'predict':
        sys.exit(run.predict(batch, rest))
    elif cmd == 'record':
        sys.exit(record(batch, rest[0]))
