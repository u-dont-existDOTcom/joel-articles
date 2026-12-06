#!/usr/bin/env python3
"""Regression cases: paragraphs Joel had to fix himself, kept so a lesson can be tested on them before it is trusted.

Joel, 2026-12-06 22:58 UTC, after fixing the neuro de-armoring potassium paragraph himself: "make this a strong
regression case because i keep fixing this kind of thing over and over". Each case in regression_cases.json holds my
version (before) and his (after) with their Pangram checks, the minimal pairs that show which of his changes carry it,
the blind rewrites tried so far and their checks, and its status. A case is open until a blind rewrite reads Human High.

  python3 tools/humanization/regression_cases.py list
  python3 tools/humanization/regression_cases.py brief CASE --lessons FILE [--examples FILE] --out BRIEF.txt
  python3 tools/humanization/regression_cases.py leak CASE BRIEF.txt
  python3 tools/humanization/regression_cases.py lint CASE

`brief` builds the blind writer's brief: the lessons and examples you give it, the case's context and its before text,
and the rules every replay keeps (every fact, source and the order of points; no sentence opening on a study; nothing
new). It refuses to write a brief that leaks the case's after text. `leak` checks any brief: a run of 4 words that is in
his version but not in mine, found in the brief, is a leak, since the test is whether the lessons alone get there.
`lint` runs tells_lint.py on both versions and checks the case's recorded expectations (O84: at least N flags on mine,
at most M on his).
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
CASES = HERE / 'regression_cases.json'
RULES = ("Keep every fact, number, source and the order of points; no sentence may open on a study; add no fact, no claim "
         "about the author's own life or experience, and no line that would fit any article.")


def load(path=CASES):
    return json.loads(pathlib.Path(path).read_text(encoding='utf-8'))


def case(cid, path=CASES):
    for c in load(path)['cases']:
        if c['id'] == cid:
            return c
    raise SystemExit('no regression case %r' % cid)


def words(t):
    return re.findall(r"[a-z0-9']+", t.lower().replace('’', "'"))


def grams(t, n=4):
    w = words(t)
    return {' '.join(w[i:i + n]) for i in range(len(w) - n + 1)}


def leaks(c, brief, n=4):
    """The runs of n words in his version and not in mine that the brief holds: the case's answer given away."""
    only_his = grams(c['after'], n) - grams(c['before'], n) - grams(c.get('context', ''), n)
    return sorted(only_his & grams(brief, n))


def status(c):
    passed = [r for r in c.get('replays', []) if r.get('headline') == 'Human Written' and 'AI' not in r.get('windows', '')
              and 'Medium' not in r.get('windows', '') and 'Low' not in r.get('windows', '')]
    return ('closed' if passed else 'open'), len(passed), len(c.get('replays', []))


def lint_counts(text, code):
    with tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8') as f:
        f.write(text)
    out = subprocess.run([sys.executable, str(HERE / 'tells_lint.py'), f.name], capture_output=True, text=True)
    lines = (out.stdout + out.stderr).splitlines()
    n, on = 0, False
    for ln in lines:
        if ln.startswith('-- '):
            on = (' %s ' % code) in (ln + ' ')
            continue
        if on and ln.strip().startswith('* '):
            n += 1
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('list')
    b = sub.add_parser('brief')
    b.add_argument('case')
    b.add_argument('--lessons', required=True)
    b.add_argument('--examples')
    b.add_argument('--out', required=True)
    lk = sub.add_parser('leak')
    lk.add_argument('case')
    lk.add_argument('brief')
    li = sub.add_parser('lint')
    li.add_argument('case')
    a = ap.parse_args()
    if a.cmd == 'list':
        for c in load()['cases']:
            st, p, n = status(c)
            print('%s  %s  (%d of %d blind rewrites Human High)  %s' % (c['id'], st, p, n, c['kind']))
        return
    c = case(a.case)
    if a.cmd == 'leak':
        found = leaks(c, pathlib.Path(a.brief).read_text(encoding='utf-8'))
        print('\n'.join('LEAK  "%s"' % g for g in found) or 'no leak')
        sys.exit(1 if found else 0)
    if a.cmd == 'lint':
        bad = []
        for code, want in c.get('lint', {}).items():
            nb, na = lint_counts(c['before'], code), lint_counts(c['after'], code)
            print('%s: %d on mine, %d on his' % (code, nb, na))
            if nb < want.get('before_at_least', 0) or na > want.get('after_at_most', 99):
                bad.append(code)
        print('verdict: %s' % ('FAIL ' + ', '.join(bad) if bad else 'PASS'))
        sys.exit(1 if bad else 0)
    parts = []
    if a.examples:
        parts.append(pathlib.Path(a.examples).read_text(encoding='utf-8').strip())
    parts.append(pathlib.Path(a.lessons).read_text(encoding='utf-8').strip())
    parts.append('THE PARAGRAPH (%s). %s\n\n%s' % (c['paragraph'], c.get('context', ''), c['before']))
    parts.append('Rewrite it the way the lessons and his fixes show, twice: VERSION 1 and VERSION 2, each different in how '
                 'it does it. ' + RULES + ' Then, in one line each, what you changed.')
    brief = '\n\n'.join(parts) + '\n'
    found = leaks(c, brief)
    if found:
        raise SystemExit('refused: the brief holds his answer: ' + '; '.join(found[:8]))
    pathlib.Path(a.out).write_text(brief, encoding='utf-8')
    print('wrote %s (%d characters, no leak)' % (a.out, len(brief)))


if __name__ == '__main__':
    main()
