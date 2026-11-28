"""build.py - the sweep of his collected fixes (promise 29; his question of 2026-11-28 18:52 UTC: "there are many instances
where i have replaced sections that already scored high human on pangram, so i guess there's no way to find those?").

Every pair in articles/bad-trips/humanize/h46-20261112/his-fixes/PAIRS.json ("kept": 111 of his fixes, collected
2026-11-12) gives two texts: the version he replaced (b-...) and his version (h-...), each as Pangram sees it (no links,
no bold or italics, no heading or list marks). Only 6 of the 111 versions he replaced had been checked before
(find_passed.py). Each text gets a prediction of its own in this folder's ledger, a uniform prior for the sweep, not a
read of the text (written as such in "decides"), and is checked through the API on his laptop (his credits plan, part 2:
docs/pangram-credits-2026-11-28.md). Run from this folder:

  python3 build.py                      TEST-*.txt, PREDICT.json and KEYS.json
  python3 run.py texts s1 $(python3 build.py --keys)
  python3 run.py predict s1 $(python3 build.py --keys)
"""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[2]
PAIRS = json.loads((REPO / 'articles/bad-trips/humanize/h46-20261112/his-fixes/PAIRS.json').read_text(encoding='utf-8'))['kept']


def plain(md):
    t = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', md or '')
    t = t.replace('**', '').replace('__', '')
    t = re.sub(r'(?<![\w*])\*([^*\n]+)\*(?![\w*])', r'\1', t)
    t = re.sub(r'^\s{0,3}#{1,6}\s+', '', t, flags=re.M)
    t = re.sub(r'^\s*(?:[-*]|\d+\.)\s+', '', t, flags=re.M)
    return re.sub(r'\n{3,}', '\n\n', t).strip()


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def build():
    keys, predict, seen = [], {}, set()
    for p in PAIRS:
        before, his = plain(p['before']), plain(p['his'])
        if len(before) < 40 or before == his:
            continue
        base = '%s-%s' % (slug(p['lane'])[:12], slug(p['id'])[:40])
        while base in seen:
            base += 'x'
        seen.add(base)
        where = '%s, %s (%s)' % (p['lane'], p['id'], p.get('title') or '')
        for kind, text in (('b', before), ('h', his)):
            k = '%s-%s' % (kind, base)
            (HERE / ('TEST-%s.txt' % k)).write_text(text + '\n', encoding='utf-8')
            keys.append(k)
            if kind == 'b':
                predict[k] = {
                    'lineage': 'slop sweep 2026-11-28: %s, the version he replaced' % where,
                    'scope': 'paragraph' if text.count('\n\n') < 1 else 'stretch', 'call': 'AI', 'chance': 0.35,
                    'decides': 'whether the version he replaced already read Human High in every window, so his fix of it is '
                               'slop that passed (promise 29); the call is the sweep\'s uniform prior, not a read of this text',
                    'tells': [], 'human': [],
                    'unchanged': 'the version he replaced, as his answers file has it (%s)' % p['file']}
            else:
                predict[k] = {
                    'lineage': 'slop sweep 2026-11-28: %s, his version' % where,
                    'scope': 'paragraph' if text.count('\n\n') < 1 else 'stretch', 'call': 'Human', 'chance': 0.6,
                    'decides': 'how his version reads beside the one he replaced (the pair\'s other half); the call is the '
                               'sweep\'s uniform prior, not a read of this text',
                    'tells': [], 'human': [],
                    'his': 'his version, as his answers file has it (%s)' % p['file']}
    (HERE / 'PREDICT.json').write_text(json.dumps(predict, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    (HERE / 'KEYS.json').write_text(json.dumps(keys) + '\n', encoding='utf-8')
    return keys


if __name__ == '__main__':
    keys = build()
    if sys.argv[1:] == ['--keys']:
        print(' '.join(keys))
    else:
        words = sum(len((HERE / ('TEST-%s.txt' % k)).read_text(encoding='utf-8').split()) for k in keys)
        units = sum(max(1, -(-len((HERE / ('TEST-%s.txt' % k)).read_text(encoding='utf-8').split()) // 100)) for k in keys)
        print('%d texts (%d pairs), %d words, about %d API units of 100 words ($%.2f at $0.05)' % (
            len(keys), len(keys) // 2, words, units, units * 0.05))
