"""Every paragraph LEFT.md lists as never checked as it stands, checked as it stands (Joel, 2026-12-02 14:23 UTC: "we
have $180 in api credits and tons of gui credits to use up on this account within a week so you can feel free to do
whatever makes sense"): 50 words or more by itself, under 50 with the paragraph after it in its section (or before it,
when it is the section's last). A baseline, so the passes that follow know which paragraphs need work at all; P38 and P42
read Human High as they stood (checks-1202e).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/sweep_x1202f.py   (writes checks-1202f/IN.json)
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
sys.path.insert(0, str(H))
import coverage as C  # noqa: E402

done = C.checks()
paras, heading, n = [], '', 0
for b in C.cr.sr.blocks(C.ARTICLE.read_text(encoding='utf-8')):
    text = b['text']
    if b.get('kind', '').startswith('h') or re.match(r'^#{1,6} ', b.get('md', '') or ''):
        heading = C.norm(text)
        continue
    t = C.norm(text)
    if len(t.split()) < 8 or t.startswith('[image') or t.startswith('image '):
        continue
    n += 1
    own = {C.sha(v) for v in (text, text + ' ', text + '\n', text.strip())}
    hit = any(c[1] in own or c[2] == t or (c[2] and t in c[2]) for c in done)
    paras.append({'n': n, 'heading': heading, 'text': t, 'never': not hit})
items = {}
for i, p in enumerate(paras):
    if not p['never']:
        continue
    words = len(p['text'].split())
    if words >= 50:
        items['p%03d' % p['n']] = dict(lineage='neuro-de-armoring/SWEEP-P%03d' % p['n'], scope='paragraph',
                                       name='P%d as it stands (%s)' % (p['n'], p['heading'][:60]), text=p['text'])
        continue
    nb = paras[i + 1] if i + 1 < len(paras) and paras[i + 1]['heading'] == p['heading'] else paras[i - 1]
    first, second = (p, nb) if nb['n'] > p['n'] else (nb, p)
    items['p%03d-pair' % p['n']] = dict(lineage='neuro-de-armoring/SWEEP-PAIR-%03d-%03d' % (first['n'], second['n']),
                                        scope='pair', name='P%d (%d words) with P%d, as they stand' % (p['n'], words, nb['n']),
                                        text=first['text'] + '\n\n' + second['text'])
for v in items.values():
    v.update(chance=0.4, tells='unknown: a baseline of text not checked as it stands',
             diagnosis='never checked as it stands (LEFT.md); a baseline before any sense pass on it',
             unchanged='the paragraph as the article has it', humanized='not yet: baseline')
(HERE / 'checks-1202f' / 'IN.json').write_text(json.dumps(items, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print(len(items), sum(len(v['text'].split()) for v in items.values()))
