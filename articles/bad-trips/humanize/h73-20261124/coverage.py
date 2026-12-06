#!/usr/bin/env python3
"""coverage.py - which of the guide's blocks, as they stand now, have a Pangram check of their exact words, and what it
read (turn 65, 2026-11-24): a block counts as checked when its words (links, bold and spacing aside) sit inside a text
the ledger recorded a result for; the latest such result is the block's reading. Blocks with no check, or whose latest
check has a window below Human High, are the work left, worst first.

  python3 coverage.py [--md OUT.md]
"""
import argparse, json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
ART = HERE.parents[1]


def norm(s):
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s or '')
    s = s.replace('**', '').replace('’', "'").replace('“', '"').replace('”', '"')
    s = re.sub(r'^\s*(?:\d+\.|[-*])\s+', '', s, flags=re.M)
    return re.sub(r'\s+', ' ', s).strip()


def one_word(w):
    """A window of one word or one number says nothing and is ignored (Joel, 2026-12-06 20:52 local: "pangram has a bug
    where it treats 1 word or 1 number as a whole section, ignore that"; rule R-every-window-high)."""
    return w.get('words') == 1 or len(str(w.get('text') or '').split()) == 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--md', default='')
    ap.add_argument('--note', default='', help='a Markdown file whose text goes under the count (turn 107: the sections known to read AI whole)')
    a = ap.parse_args()
    blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
    # (turn 94) his own words are not work left, however they read: a block whose words are locked by an applied owner
    # edit or by the keep-as-is list is his, and rewriting it is the error turn 92 made with B255. Those blocks are
    # listed on their own below, with what locks them, instead of counting as what is left.
    locked = []
    p = ART / 'OWNER-EDITS.json'
    if p.exists():
        for e in json.loads(p.read_text(encoding='utf-8'))['entries']:
            if e.get('status') in ('applied', 'claim'):
                # (turn 95) must_contain holds his words too: R31-ALONE is his version (r31-method-where) and sat in the
                # work list, and its opening was rewritten, because only must_contain_exact was read here
                for s in (e.get('must_contain_exact') or []) + (e.get('must_contain') or []):
                    if len(norm(s).split()) >= 5:
                        locked.append((norm(s), e['id']))
    p = ART / 'KEEP-AS-IS.json'
    if p.exists():
        for k in json.loads(p.read_text(encoding='utf-8')).get('keep', []):
            if k.get('quote') and len(norm(k['quote']).split()) >= 5:
                locked.append((norm(k['quote']), k['id']))
    recs = [json.loads(l) for l in (ART / 'humanize' / 'pangram-ledger.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
    preds = {r['id']: r for r in recs if r.get('type') == 'prediction'}
    voided = {r.get('prediction') for r in recs if r.get('type') == 'void'}
    checked = []   # (at, normalized text, result, prediction)
    for r in recs:
        if r.get('type') == 'result' and r.get('prediction') in preds and r.get('prediction') not in voided:
            p = preds[r['prediction']]
            if p.get('text'):
                # (turn 67) older results carry a time of day only ('21:07:12'), which sorted after every dated one, so a
                # section check of 2026-11-11 counted as later than a by-itself check of 2026-11-24 (lesson
                # bad-trips-2026-11-24y): a result's time counts only when it has its date, else the prediction's does
                at = r.get('at') or ''
                if not re.match(r'\d{4}-\d{2}-\d{2}', at):
                    at = p.get('at') or ''
                checked.append((at, norm(p['text']), r, p))
    checked.sort(key=lambda x: x[0])
    heading, rows, hands = '', [], []
    for b in blocks:
        if b['kind'].startswith('h'):
            heading = norm(b['md']).lstrip('# ').strip()
            continue
        t = norm(b['md'])
        if len(t.split()) < 8:
            continue
        his = [(s, i) for s, i in locked if s in t and len(s.split()) >= 0.8 * len(t.split())]
        if his:
            hands.append((b['id'], heading, len(t.split()), his[0][1]))
            continue
        keeps = sorted({i for s, i in locked if s in t})
        hit = None
        # (turn 94) any check holding the block's words with every window Human High means the block is in, whatever a later
        # check of a longer stretch containing it read: that is the rule the apply gate uses (gate bad-trips-2026-11-12l).
        # Without this, four blocks with their own passing paragraph check sat on this list because a stretch check that
        # included them read worse in words that were not theirs (B189a, B240, B395, B396).
        for at, ct, r, p in checked:
            if t in ct:
                ws = [w for w in (r.get('windows') or []) if isinstance(w, dict) and not one_word(w)]
                if ws and all(str(w.get('label', '')).startswith('Human') and w.get('confidence') == 'High' for w in ws):
                    hit = 'done'
                    break
        if hit == 'done':
            continue
        for at, ct, r, p in checked:
            if t in ct:
                hit = (at, ct, r, p)
        if not hit:
            rows.append((0, b['id'], heading, len(t.split()), 'never checked as it stands', '', '', keeps))
            continue
        at, ct, r, p = hit
        ws = [w for w in (r.get('windows') or []) if isinstance(w, dict) and not one_word(w)]
        bad = [w for w in ws if not (str(w.get('label', '')).startswith('Human') and w.get('confidence') == 'High')]
        if ws and not bad:
            continue
        worst = 3 if any(str(w.get('label', '')).startswith('AI') for w in bad) else 2 if any(w.get('confidence') == 'Low' for w in bad) else 1
        shown = '; '.join('%s %s %s' % (w.get('label'), w.get('confidence'), w.get('words', '')) for w in ws) or r.get('verdict', '')
        rows.append((worst, b['id'], heading, len(t.split()), shown, p.get('lineage', ''), (r.get('link') or ''), keeps))
    rows.sort(key=lambda x: (-x[0], x[1]))
    kinds = {3: 'AI window', 2: 'Low window', 1: 'Medium window', 0: 'no check of these words'}
    out = ['# What is left (as of the ledger\'s last result): the guide\'s blocks below Human High or with no check of their words', '',
           '%d blocks of 8 words or more; %d left.' % (sum(1 for b in blocks if not b['kind'].startswith('h') and len(norm(b['md']).split()) >= 8), len(rows)), '',
           *(([pathlib.Path(a.note).read_text(encoding='utf-8').strip(), ''] if a.note else [])),
           '| Block | Section | Words | Why | Latest reading | Lineage | Keeps his words |',
           '|---|---|---|---|---|---|---|']
    for w, bid, h, n, shown, lin, link, keeps in rows:
        out.append('| %s | %s | %d | %s | %s | %s | %s |' % (bid, h[:40], n, kinds[w], shown[:80], lin[:60],
                                                            ', '.join(keeps)))
    if hands:
        out += ['', '## His own words, not work left (%d blocks)' % len(hands), '',
                'Locked by an applied owner edit or the keep-as-is list: these stay as they are, whatever they read.',
                '', '| Block | Section | Words | Locked by |', '|---|---|---|---|']
        for bid, h, n, i in sorted(hands):
            out.append('| %s | %s | %d | %s |' % (bid, h[:40], n, i))
    text = '\n'.join(out) + '\n'
    if a.md:
        pathlib.Path(a.md).write_text(text, encoding='utf-8')
    print(text)


if __name__ == '__main__':
    main()
