#!/usr/bin/env python3
"""apply_h111b.py - Systema breathing mentioned, with a link to its heading, where the guide helps a conscious person
calm down (turn 111). His answer on round 66's card SYSTEMA-HEADING: "yes i think systema breathing can help everywhere so
anytime someone is conscious we can just slip in the link to the systema breathing to help them calm down, along with
whatever else is recommended. it's totally safe, it's accessbile to everyone, free, etc."

  Four mentions in three sections, each a few words and the link, with no second explanation (his message of 17:15):
  the medical chapter's first paragraph (two sentences made from his answer), The First Five Minutes (after "dim the
  lights"), and two items of the Lingering Symptoms list. Each reads Human High alone and in its section (h112a). "Alone
  at 3 a.m." is not here: the section reads AI 100% as it stands and in two rewordings, so its mention waits for the rework.

  --check prints what would change without writing.
"""
import json, pathlib, subprocess, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
NEW = json.loads((ART / 'humanize/h91-20261201/NEW-h112.json').read_text(encoding='utf-8'))
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by = {b['id']: b for b in blocks}
L = '[Systema breathing](#§systema-breathing)'
for bid, key in (('B100', 'MED'), ('B240', 'FIVE'), ('B426', 'LING')):
    old, new = by[bid]['md'], NEW[key]
    assert md.count(old) == 1 and new.count(L) >= 1 and new.replace(L, '') != old, bid
    md = md.replace(old, new, 1)
    by[bid]['md'] = new
    if by[bid].get('text') is not None:
        by[bid]['text'] = new
if '--check' in sys.argv:
    print('would apply: B100, B240, B426')
    sys.exit(0)
plain = lambda s: s.replace(L, 'Systema breathing')
texts = [" Whenever they're conscious, Systema breathing can also help them calm down, along with whatever else is recommended here. It's totally safe, free, and accessible to everyone.".strip(),
         "If they can follow along, Systema breathing will help them calm down too.",
         "(like morning or bedtime yin yoga, Systema breathing, meeting a friend for lunch)",
         "slower breathing or Systema breathing, grounding,"]
r = subprocess.run([sys.executable, 'tools/humanization/apply_gate.py', str(ART / 'humanize/pangram-ledger.jsonl')] + sum((['--text', t] for t in texts), []),
                   capture_output=True, text=True)
print((r.stdout + r.stderr).strip()[-400:])
if r.returncode:
    sys.exit('apply_gate.py refused a mention')
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: Systema mentions in B100, B240, B426 (two)')
