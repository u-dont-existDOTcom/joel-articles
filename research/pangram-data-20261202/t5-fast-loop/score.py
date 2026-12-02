#!/usr/bin/env python3
"""score.py - score the fast-loop trial (2026-12-02).

Reads CHECK.log (pangram_api.py output), SELECTION.json, paragraphs.json and both arms' edits.json, and writes
PASSING.json (every candidate that read Human with every window High, with its edit) and RESULTS.md.
"""
import json, sys


def hh(r):
    w = r['windows']
    return bool(w) and all(x[0].startswith('Human') and x[1] == 'High' for x in w)


def show(r):
    return '[%s](%s)' % ('; '.join('%s %s %d' % (x[0].replace(' Written', '').replace('-Generated', ''), x[1], x[2])
                                   for x in r['windows']), r['dashboard_link'])


def main(folder='.'):
    rows = {}
    for line in open(folder + '/CHECK.log'):
        if line.startswith('{'):
            r = json.loads(line)
            rows[r['name']] = r
    sel = json.load(open(folder + '/SELECTION.json'))
    edits = {tag: json.load(open('%s/%s/edits.json' % (folder, arm))) for arm, tag in (('arm-codex', 'C'), ('arm-opus', 'O'))}
    passing, table = [], []
    stats = {'C': 0, 'O': 0, 'either': 0, 'still_near': 0, 'now_high': 0, 'cands': {'C': 0, 'O': 0}, 'pass': {'C': 0, 'O': 0}}
    for s in sel:
        pid = s['id']
        s0 = rows.get(pid + '-S0')
        if not s0:
            continue
        now_high = hh(s0)
        stats['now_high'] += now_high
        stats['still_near'] += not now_high
        got = {}
        for tag in ('C', 'O'):
            ok = []
            for k, e in enumerate(edits[tag].get(pid, []), 1):
                r = rows.get('%s-%s%d' % (pid, tag, k))
                if not r:
                    continue
                stats['cands'][tag] += 1
                if hh(r):
                    ok.append(k)
                    stats['pass'][tag] += 1
                    passing.append({'id': '%s-%s%d' % (pid, tag, k), 'paragraph': pid, 'arm': tag, 'old': e['old'], 'new': e['new'],
                                    'link': r['dashboard_link'], 'start_now_high': now_high})
            got[tag] = ok
        if not now_high:
            for tag in ('C', 'O'):
                stats[tag] += bool(got[tag])
            stats['either'] += bool(got['C'] or got['O'])
        table.append('| %s | %s | %s | %s | %s | %s |' % (
            pid, s['article'], s['lane_tries_to_high'] or 'not reached', show(s0),
            ', '.join('C%d' % k for k in got['C']) or '-', ', '.join('O%d' % k for k in got['O']) or '-'))
    n = stats['still_near']
    L = ['# The faster loop for paragraphs that just miss: a trial on past near-misses (2026-12-02)', '',
         'Joel, 2026-12-02 19:09 UTC: "yes try the faster way".', '',
         'Each paragraph is the first version, in a lane\'s ledger, that read Human with some window below High, from a lineage the lane then needed two or more further tries to bring to Human High (18) or never did (6 of the 103 such, at random). Codex and Opus each proposed 8 single edits per paragraph from the same [brief](BRIEF.md), with the edit kinds from [the one-change test](../t4-ablation/README.md) as examples; [build.py](build.py) applied them, dropping any that changed a digit or a link (none did); every candidate and the starting version were checked by themselves in one round through the API.', '',
         '**Result.** %d of the 24 starting versions read High today without any edit (Pangram\'s drift; they are left out of the counts). Of the %d that still read below High, one round of single edits found a version reading Human with every window High for **%d** (Codex\'s edits: %d; Opus\'s: %d). Candidates reading High: Codex %d of %d, Opus %d of %d.' % (
             stats['now_high'], n, stats['either'], stats['C'], stats['O'], stats['pass']['C'], stats['cands']['C'], stats['pass']['O'], stats['cands']['O']),
         '', 'Whether each passing edit still reads right is in [SENSE.md](SENSE.md).', '',
         '| id | article | tries the lane needed after this version | this version, rechecked | Codex edits reading High | Opus edits reading High |',
         '|---|---|---|---|---|---|'] + table
    open(folder + '/RESULTS.md', 'w').write('\n'.join(L) + '\n')
    json.dump(passing, open(folder + '/PASSING.json', 'w'), ensure_ascii=False, indent=1)
    print(L[6])


if __name__ == '__main__':
    main(*sys.argv[1:])
