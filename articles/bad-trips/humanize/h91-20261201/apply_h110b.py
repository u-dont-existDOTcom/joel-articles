#!/usr/bin/env python3
"""apply_h110b.py - two tested changes of mine that follow from his round-65 answers (turn 110).

  1. Steps 2 to 4 of "My Brain Feels Damaged" said plainly to the helper, in the voice of his new step 1. They read AI
     High as they stood (e5a99c91). As tested in stepsE the list reads Human with every step High alone (3b3b64dd) and
     after the paragraphs it follows (8a68add0). Step 5 is NOT changed here: its tested wording points to the Call Medics
     For list in place of naming the conditions again, which is a change to a safety line, so it is a card (STEP5-POINTER).
  2. The last item of "Get Mental-Health Help If:" said plainly (the generic sweep's row 13). With "You can't function
     afterward", which he approved, the list's window went from Human Medium (53cc0722) to AI Low (896c0686); with the
     last item plain it is one High window of 119 words (26d4d672). "Sleep won't return" stays word for word (his lock).

  --check prints what would change without writing.
"""
import json, pathlib, subprocess, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
LEDGER = str(ART / 'humanize' / 'pangram-ledger.jsonl')
NEW = json.loads((ART / 'humanize/h91-20261201/NEW-h111.json').read_text(encoding='utf-8'))
STEPS = NEW['stepsE'][1:4]
LAST_OLD = "- The trauma material is bigger than the room can hold"
LAST_NEW = "- The trauma that came up is more than you and the people around you can handle"

md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by = {b['id']: b for b in blocks}


def setmd(bid, new):
    global md
    old = by[bid]['md']
    assert md.count(old) == 1, (bid, md.count(old))
    md = md.replace(old, new, 1)
    by[bid]['md'] = new
    if by[bid].get('text') is not None:
        by[bid]['text'] = new


lines = by['B144']['md'].split('\n')
assert len(lines) == 5 and lines[1].startswith('2. **Ask what the symptoms actually are') and lines[0] == NEW['stepsE'][0]
setmd('B144', '\n'.join([lines[0]] + STEPS + [lines[4]]))
assert by['B97']['md'].count(LAST_OLD) == 1 and "- Sleep won't return\n" in by['B97']['md']
setmd('B97', by['B97']['md'].replace(LAST_OLD, LAST_NEW))
if '--check' in sys.argv:
    print('would apply: B144 steps 2 to 4; B97 last item')
    sys.exit(0)
plain = lambda s: s.split(' ', 1)[1].replace('**', '')
r = subprocess.run([sys.executable, 'tools/humanization/apply_gate.py', LEDGER] + sum((['--text', plain(s)] for s in STEPS), []),
                   capture_output=True, text=True)
print((r.stdout + r.stderr).strip()[-700:])
if r.returncode:
    sys.exit('apply_gate.py refused the steps')
r = subprocess.run([sys.executable, 'tools/humanization/apply_gate.py', LEDGER, '--text', LAST_NEW[2:], '--section-ok',
                    'the list is 36 words and the web app takes no text under 50, so it can only be checked with what is '
                    'next to it: with its heading and the heading and first paragraph after it, it reads one High window '
                    'of 119 words (26d4d672)'], capture_output=True, text=True)
print((r.stdout + r.stderr).strip()[-500:])
if r.returncode:
    sys.exit('apply_gate.py refused the list item')
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: B144 steps 2 to 4; B97 last item')
