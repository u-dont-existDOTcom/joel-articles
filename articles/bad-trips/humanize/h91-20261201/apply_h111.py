#!/usr/bin/env python3
"""apply_h111.py - his round-66 answer STEP5-POINTER, approved (turn 111; his export of 2026-12-07 18:46 local).

  Step 5 of "My Brain Feels Damaged" points to the Call Medics For list in place of naming the conditions again. As
  tested in turn 110 the list reads Human with every step High alone (3b3b64dd) and after the paragraphs it follows
  (8a68add0). --check prints what would change without writing.
"""
import json, pathlib, subprocess, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
NEW5 = json.loads((ART / 'humanize/h91-20261201/NEW-h111.json').read_text(encoding='utf-8'))['stepsE'][4]
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by = {b['id']: b for b in blocks}
lines = by['B144']['md'].split('\n')
assert len(lines) == 5 and lines[4].startswith('5. **Bring in medical help in parallel**') and NEW5.startswith('5. **Call medics while you do all this**')
new = '\n'.join(lines[:4] + [NEW5])
assert md.count(by['B144']['md']) == 1
if '--check' in sys.argv:
    print('would apply: B144 step 5 ->', NEW5)
    sys.exit(0)
r = subprocess.run([sys.executable, 'tools/humanization/apply_gate.py', str(ART / 'humanize/pangram-ledger.jsonl'), '--text',
                    NEW5.split(' ', 1)[1].replace('**', '').replace('[Call Medics For](#§call-medics-for)', 'Call Medics For'),
                    '--owner-card', 'STEP5-POINTER (round 66)', '--owner-words', 'approved (status "approved", no comment, 2026-12-07T18:43:16Z)',
                    '--owner-where', 'articles/bad-trips/review/r66/ANSWERS-R66-20261207-1846.json, turn 111'], capture_output=True, text=True)
print((r.stdout + r.stderr).strip()[-300:])
if r.returncode:
    sys.exit('apply_gate.py refused step 5')
md = md.replace(by['B144']['md'], new, 1)
by['B144']['md'] = new
if by['B144'].get('text') is not None:
    by['B144']['text'] = new
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: B144 step 5')
