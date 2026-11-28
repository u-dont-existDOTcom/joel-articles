"""analyze.py - what the sweep found so far: which versions he replaced already read Human High in every window, how his
versions of them read, and how the blind readers' calls did. Writes FINDINGS.md beside it.

  python3 analyze.py
"""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / 'tools' / 'humanization'))
import pangram_ledger as PL  # noqa: E402

PAIRS = {}
for p in json.loads((REPO / 'articles/bad-trips/humanize/h46-20261112/his-fixes/PAIRS.json').read_text(encoding='utf-8'))['kept']:
    PAIRS.setdefault(p['lane'], []).append(p)


def high(res):
    ws = res.get('windows') or []
    return bool(ws) and all(str(w.get('label', '')).startswith('Human') and w.get('confidence') == 'High' for w in ws)


def short(res):
    return ', '.join('%s %s %s' % ('Human' if str(w.get('label', '')).startswith('Human') else 'AI', w.get('confidence'), w.get('words'))
                     for w in res.get('windows') or [])


st = PL.state(PL.read(HERE / 'ledger.jsonl'))
by = {}
for p in st.values():
    if p.get('result'):
        by[p['key']] = p
pairs = sorted({k[2:] for k in by})
rows, both, passed, his_high, right, calls = [], 0, [], 0, 0, 0
for base in pairs:
    b, h = by.get('b-' + base), by.get('h-' + base)
    if b:
        calls += 1
        right += bool(b['result'].get('right'))
    if not (b and h):
        continue
    both += 1
    bh, hh = high(b['result']), high(h['result'])
    his_high += hh
    if bh:
        passed.append(base)
    rows.append((base, bh, hh, short(b['result']), short(h['result']), b['result'].get('link'), h['result'].get('link'),
                 b.get('call'), b.get('chance')))
out = ['# The sweep of his collected fixes: what it found so far', '',
       'Run by `build.py` and `run.py` (turn 79, 2026-11-28); each text predicted blind by a fresh Fable reader (the versions',
       'he replaced) or as his writing (his versions) before its check, all through the API on his laptop. Rebuilt by',
       '`analyze.py` from this folder\'s ledger as results come in.', '',
       '**Pairs with both checks back: %d of 109.** Of the versions he replaced, **%d read Human High in every window** '
       '(slop that passed, if his edit was for his points); his versions read Human High in every window in %d.' % (
           both, len(passed), his_high),
       '', 'The blind readers called %d of %d of the versions he replaced right (AI or Human, the headline).' % (right, calls), '',
       '| Pair | The version he replaced | His version |', '|---|---|---|']
for base, bh, hh, bs, hs, bl, hl, call, ch in rows:
    out.append('| %s | %s[%s](%s) | %s[%s](%s) |' % (base, '**High, every window:** ' if bh else '', bs, bl, '' if hh else 'below High: ', hs, hl))
(HERE / 'FINDINGS.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('pairs with both: %d; replaced versions all High: %d (%s); his all High: %d; blind calls right %d of %d' % (
    both, len(passed), ', '.join(passed[:12]), his_high, right, calls))
