#!/usr/bin/env python3
"""gui.py - turn 103's helper: run.py's texts/predict with the web app named as the detector, and
`python3 gui.py record BATCH FILE.json` to save what the built-in browser read back from his Pangram history
(key -> [headline, likelihood, words, "label, confidence, words; ...", ISO time, "/uuid", [flagged windows]])
as RESULTS-BATCH.json and enter it in the ledger."""
import json, subprocess, sys
import run

run.DET = 'Pangram web app (his account), built-in browser, pangram_page_helpers.js (the API key is out of credits)'


def record(batch, src):
    out = json.loads(open(src, encoding='utf-8').read())
    p = run.HERE / ('RESULTS-%s.json' % batch)
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    r = subprocess.run([sys.executable, 'tools/humanization/pangram_ledger.py', 'results', run.L, str(p), '--detector', run.DET],
                       cwd=run.REPO, capture_output=True, text=True)
    print((r.stdout + r.stderr).strip()[-2500:])
    return r.returncode


if __name__ == '__main__':
    cmd, batch, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    if cmd == 'texts':
        run.texts(batch, rest)
    elif cmd == 'predict':
        sys.exit(run.predict(batch, rest))
    elif cmd == 'record':
        sys.exit(record(batch, rest[0]))
