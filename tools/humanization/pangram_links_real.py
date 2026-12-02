#!/usr/bin/env python3
"""pangram_links_real.py - every Pangram history link in a record is one a check actually returned.

Usage (from the repo root):
  python3 tools/humanization/pangram_links_real.py --ledger LEDGER.jsonl [--results GLOB] FILE [FILE ...]

Why (bad trips, 2026-12-02, turn 94): the laptop runs printed only the last 12 characters of each result's link, and
I wrote full links into Joel's questions page, the results page, the handoff and a lesson by completing those
fragments from memory. Eleven links pointed to no check at all, one of them in a message to him ("Human High 63").
Two more from turn 92 had the right first 8 characters and an invented rest. A link he clicks has to open the check
it names.

A link counts as real when the ledger has a result with that exact link, or a RESULTS-*.json beside it (the lanes'
results files: {key: [headline, value, words, ..., "/<id>", ...]}) has its id, or the file itself says where it
came from: his own checks are the links in his messages and answers (HIS-MESSAGE-*.md, JOEL-MESSAGE-*.md,
ANSWERS-*.json) anywhere in the article's folder, and those files are not checked themselves; the API's own output
(an edit search's CHECK.log, the laptop runs' laptop-*.jsonl) counts too. Prints each link that is none
of these, with the real link whose first 8 characters match when there is one (the usual way a link gets invented),
and exits 1 if there are any.
"""
import argparse, glob, json, pathlib, re, sys

LINK = re.compile(r'https://www\.pangram\.com/history/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})')


def known_ids(ledger, results_glob):
    ids = set()
    for line in pathlib.Path(ledger).read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        ids.update(LINK.findall(line))   # a result's link, or his own check named in a prediction's fields
    for f in glob.glob(results_glob, recursive=True):
        try:
            data = json.loads(pathlib.Path(f).read_text(encoding='utf-8'))
        except (ValueError, OSError):
            continue
        for v in (data.values() if isinstance(data, dict) else []):
            if isinstance(v, list):
                for x in v:
                    if isinstance(x, str):
                        m = re.fullmatch(r'/?([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})', x)
                        if m:
                            ids.add(m.group(1))
    return ids


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--ledger', required=True)
    ap.add_argument('--results', default='', help='a glob for the lane\'s RESULTS-*.json files')
    ap.add_argument('files', nargs='+')
    a = ap.parse_args(argv)
    ids = known_ids(a.ledger, a.results or str(pathlib.Path(a.ledger).parent / '**' / 'RESULTS-*.json'))
    # his own checks: the links in his messages and answers, word for word, anywhere in the article's folder
    art = pathlib.Path(a.ledger).parent.parent
    # the API's own output: an edit search's CHECK.log and the laptop runs' logs hold each result's full link as it came back
    for pat in ('**/HIS-MESSAGE-*.md', '**/JOEL-MESSAGE-*.md', '**/ANSWERS-*.json', '**/his-*.md', '**/CHECK.log', '**/laptop-*.jsonl'):
        for f in glob.glob(str(art / pat), recursive=True):
            ids.update(LINK.findall(pathlib.Path(f).read_text(encoding='utf-8', errors='ignore')))
    by8 = {}
    for i in ids:
        by8.setdefault(i[:8], []).append(i)
    bad = 0
    for f in a.files:
        if pathlib.Path(f).name.startswith('HIS-MESSAGE-'):
            continue
        text = pathlib.Path(f).read_text(encoding='utf-8', errors='ignore')
        for lineno, line in enumerate(text.splitlines(), 1):
            for m in LINK.finditer(line):
                if m.group(1) in ids:
                    continue
                bad += 1
                near = by8.get(m.group(1)[:8])
                print('%s:%d: %s is not a check on record%s' % (
                    f, lineno, m.group(1), ('; the check that starts the same is ' + near[0]) if near else ''))
    if bad:
        print('%d link(s) not on record' % bad)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
