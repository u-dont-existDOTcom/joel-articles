#!/usr/bin/env python3
"""score.py - score each change unit of the one-change test (2026-12-02).

Reads CHECK.log (pangram_api.py output: one JSON line per text) and UNITS.json, and writes RESULTS.md:
for each pair, whether its two versions read now as they did (F0 below High, P0 High), and for each change unit
whether making it alone turned the failing version High (enough) and whether undoing it alone lost High (needed).
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def hh(r):
    w = r['windows']
    return bool(w) and all(x[0].startswith('Human') and x[1] == 'High' for x in w)


def show(r):
    return '[%s](%s)' % ('; '.join('%s %s %d' % (x[0].replace(' Written', '').replace('-Generated', ''), x[1], x[2])
                                   for x in r['windows']), r['dashboard_link'])


def main(log, units, pairs, out):
    rows = {}
    for line in open(log):
        if line.startswith('{'):
            r = json.loads(line)
            rows[r['name']] = r
    U = json.load(open(units))
    P = {p['id']: p for p in json.load(open(pairs))}
    stable = drift = 0
    enough = needed = both = neither = 0
    L = ['# Which edits flipped Pangram? Results', '',
         'How it was run: [README.md](README.md). "Enough": making that one change turned the failing version Human High. '
         '"Needed": undoing that one change made the passing version lose High.', '', '## Each pair', '']
    lines = []
    for pid in sorted(P):
        if pid + '-F0' not in rows:
            continue
        f0, p0 = rows[pid + '-F0'], rows[pid + '-P0']
        ok = (not hh(f0)) and hh(p0)
        stable += ok
        drift += not ok
        lines.append('### %s (%s, %s)' % (pid, P[pid]['article'], P[pid]['lineage']))
        lines.append('')
        lines.append('- Rechecked now: failing version %s; passing version %s%s' % (
            show(f0), show(p0), '' if ok else ' **(reads differently from before)**'))
        k = 1
        while '%s#%d' % (pid, k) in U['units']:
            u = U['units']['%s#%d' % (pid, k)]
            fp, pm = rows.get('%s-F+%d' % (pid, k)), rows.get('%s-P-%d' % (pid, k))
            if fp and pm:
                e, n = hh(fp), not hh(pm)
                if ok:
                    enough += e
                    needed += n
                    both += e and n
                    neither += not e and not n
                tag = ('enough and needed' if e and n else 'enough' if e else 'needed' if n else 'neither')
                lines.append('- unit %d: "%s" → "%s": **%s** (made alone %s; undone alone %s)' % (
                    k, u['fail_words'], u['pass_words'], tag, show(fp), show(pm)))
            k += 1
        lines.append('')
    L.insert(4, '**Summary.** Pairs whose two versions read now as before: %d of %d. In those pairs, units enough by '
                'themselves: %d; needed: %d; both: %d; neither: %d.' % (stable, stable + drift, enough, needed, both, neither))
    L.insert(5, '')
    open(out, 'w').write('\n'.join(L + lines) + '\n')
    print(L[4])


if __name__ == '__main__':
    a = sys.argv[1:] or [os.path.join(HERE, 'CHECK.log'), os.path.join(HERE, 'UNITS.json'),
                         os.path.join(HERE, 'pairs.json'), os.path.join(HERE, 'RESULTS.md')]
    main(*a)
