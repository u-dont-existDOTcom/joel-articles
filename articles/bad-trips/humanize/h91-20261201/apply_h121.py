#!/usr/bin/env python3
"""apply_h121.py - my rewrites that read Human High in his free check of draft B (turn 121; his message of 2026-12-08 22:23
local, https://www.pangram.com/feed/376136d6-cd77-4585-a3cd-30031f6d5f28) and in their own checks (batch h122a).

Way 62 (lesson bad-trips-2026-12-08p): each passage says why, or when you'd use it.
- Who to Contact: the three bold labels (B265, B267, B269) go; my three lists (B266, B268, B270) become paragraphs that say
  when you'd use each line (W1, W2b, W3 in NEW-h121.json). W2b is W2 without its sentence on Fireside, which read Medium
  and says again what his Fireside line says.
- Plan a Trip or Ceremony: B366a is P1, with the reason for planning the end.
- My Acute Rescue Remedies: B86 with its list of six as two pairs.
Not applied: B333 and B336 (my tries read no better, and B336's worse; WHOLE-CHECK-20261208-2223.json).
Applied in turn 121: P1 and B366b ("The work is already done." joined to the sentence before), the two that passed alone and in
the section (p1a: Human High 73; pl2: Human High 241 in one window). W1, W2b, W3 and B86 read AI in the web app (wc2, w12,
b86a; wc3 for the next try) and are not in. Turn 122 ("continue until you need me"): B282b (What to Do and Say, Human High 75 in one window), FRAMEc (the
framing paragraph joined, its repeated last sentence cut: Human High 133 in one window) and B86c (in its section, Human High
102 in one window, where the guide's B86 read AI 54%; under 50 words alone, and every version read AI paired with his line).
Usage: python3 apply_h121.py KEY ...; --check prints without writing.
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
NEW = json.loads((ART / 'humanize/h91-20261201/NEW-h121.json').read_text(encoding='utf-8'))
keys = [a for a in sys.argv[1:] if not a.startswith('--')]
blocks = json.loads(BL.read_text(encoding='utf-8'))
assert MD.read_text(encoding='utf-8') == '\n\n'.join(b['md'] for b in blocks) + '\n'
by = {b['id']: b for b in blocks}
assert by['B266']['md'].startswith('- [Find A Helpline]') and by['B366a']['md'].startswith("If you're planning a session")
drop = set()
for k in keys:
    if k == 'W1':
        by['B266'].update(md=NEW['W1'], kind='p'); drop.add('B265')
    elif k == 'W2b':
        by['B268'].update(md=NEW['W2b'], kind='p'); drop.add('B267')
    elif k == 'W3':
        by['B270'].update(md=NEW['W3'], kind='p'); drop.add('B269')
    elif k == 'P1':
        by['B366a']['md'] = NEW['P1']
    elif k == 'B86':
        by['B86']['md'] = NEW['B86']
    elif k == 'B366b':
        by['B366b']['md'] = NEW['B366b']
    elif k == 'B282b':
        by['B282']['md'] = NEW['B282b']
    elif k == 'FRAMEc':
        by['T110-FRAME']['md'] = NEW['FRAMEc']
    elif k == 'B86c':
        by['B86']['md'] = NEW['B86c']
    else:
        sys.exit('unknown key ' + k)
new = [b for b in blocks if b['id'] not in drop]
if '--check' in sys.argv:
    print('would apply', keys, 'and drop', sorted(drop)); sys.exit(0)
MD.write_text('\n\n'.join(b['md'] for b in new) + '\n', encoding='utf-8')
BL.write_text(json.dumps(new, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied', keys, 'dropped', sorted(drop))
