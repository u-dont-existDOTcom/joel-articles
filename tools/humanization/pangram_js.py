#!/usr/bin/env python3
"""Print the two browser calls for a pushed Pangram batch, one per tab (turn 76: fewer rounds of calls per batch).

  python3 tools/humanization/pangram_js.py RUN N [--sha SHA] [--article inner-child-therapy]

RUN is the batch's file stem in the article's tools/pangram-runs/ (for example 2026-10-19-turn76-a) and N is how many
checks it has. Send the tab-11 call (forward) and the tab-6 call (reverse) together. Then send the third call, "read",
once the batch has had time to run (about 10 seconds a check per tab): it reads the results once, keeps them in
window.__res, and returns how many of the N are in with each one's headline. The browser tool stops a call after 45
seconds and one read can take 10 seconds or more (it pages through Pangram's history), so the read doesn't poll; send it
again until all N are in, then save window.__res. The files are fetched from raw.githubusercontent.com at SHA (default
HEAD, which must be pushed).
"""
import argparse
import json
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[2]


def calls(run, n, sha, article='inner-child-therapy'):
    base = 'https://raw.githubusercontent.com/u-dont-existDOTcom/joel-articles/%s/articles/%s/tools/pangram-runs/%s' % (
        sha, article, run)
    fwd = "window.__reverse = false; const src = await fetch('%s.js').then(r => r.text()); (0, eval)(src);" % base
    poll = ("const rd = (await fetch('%s-read.js').then(r => r.text())).replace('JSON.stringify(out)', 'return JSON.stringify(out)'); "
            "window.__res = await new (Object.getPrototypeOf(async function () {}).constructor)(rd)(); const o = JSON.parse(window.__res); "
            "Object.keys(o).length + ' of %d: ' + Object.entries(o).map(([k, v]) => k + ' ' + v.headline + ' ' + v.avg_ai_likelihood.toFixed(3)"
            " + ' [' + v.windows.join('; ') + ']').join(' | ')") % (base, n)
    rev = "window.__reverse = true; const src = await fetch('%s.js').then(r => r.text()); (0, eval)(src);" % base
    return fwd, rev, poll


def admitted_run(run, n, sha, article, ledger):
    """Recheck the exact pushed script and its inputs against the open ledger."""
    import pangram_gate
    import pangram_ledger
    prefix = 'articles/%s/tools/pangram-runs/%s' % (article, run)

    def committed(suffix):
        return subprocess.run(['git', 'show', sha + ':' + prefix + suffix], cwd=REPO,
                              capture_output=True, check=True).stdout.decode('utf-8')

    try:
        receipt = json.loads(committed('-admission.json'))
        if receipt.get('schema') != 'joel-gated-batch-v1':
            raise ValueError('missing or older admission schema')
        rows = receipt['predictions']
        keys = [row[0] for row in rows]
        if len(keys) != n or len(set(keys)) != n:
            raise ValueError('batch size or keys differ')
        drafts = json.loads(committed('-drafts.json'))
        items = [(key, drafts[key]) for key in keys]
        program = committed('.js')
        if program != pangram_gate.batch_js(receipt['name'], items) or receipt['script_sha256'] != pangram_gate.sha(program):
            raise ValueError('pushed script differs from the admitted literal inputs')
        admitted = pangram_ledger.require_reviews(dict(items), ledger, REPO / (prefix + '-drafts.json'))
        if rows != [[key, row['sha256'], row['id']] for key, _, row in admitted]:
            raise ValueError('the batch admission no longer matches the open predictions')
    except (KeyError, ValueError, TypeError, OSError, subprocess.CalledProcessError) as exc:
        raise SystemExit('REFUSED: regenerate this batch with pangram_gate.py and review its open ledger: ' + str(exc)) from exc
    return receipt


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('run')
    ap.add_argument('n', type=int)
    ap.add_argument('--sha')
    ap.add_argument('--ledger', help='open predictions for the exact pushed batch; default beside its drafts')
    ap.add_argument('--read-only', action='store_true', help='history reader only, including for historical checks')
    ap.add_argument('--article', default='inner-child-therapy')
    a = ap.parse_args(argv)
    sha = a.sha or subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=REPO, capture_output=True, text=True, check=True).stdout.strip()
    fwd, rev, poll = calls(a.run, a.n, sha, a.article)
    if not a.read_only:
        admitted_run(a.run, a.n, sha, a.article, a.ledger)
        print('tab-11:', fwd)
        print('tab-6:', rev)
    print('read:', poll)
    return 0


if __name__ == '__main__':
    sys.exit(main())
