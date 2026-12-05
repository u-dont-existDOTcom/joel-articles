#!/usr/bin/env python3
"""apply_h99b.py - the rewrites that read Human High and held on a second check (turn 99).

  B95:  "The remedies below can begin while help is being arranged." ->
        "You can start the remedies below while you wait for help to arrive."
        Human High 112 with the naloxone paragraph before it (7baf5885); second check Human High 85 with the heading
        and paragraph after it (10cacc1b)
  B336: "Practice says love is here, so we make the room safer, call for help when needed, stop pretending, and hold
        the experience without becoming it." -> TEST-b336ca.txt
        Human High 77 with the Bypassing sentence before it (171e8b63); second check Human High 90 with the two
        paragraphs before it (0e4043db)
  B321: the fresh writer's rewrite (writers-h99/OUT-3.md), TEST-b321w.txt
        Human High 70 by itself (3298cc9f); second check Human High 121 with the paragraph before it (956e1e3c)
  B337: the fresh writer's rewrite (writers-h99/OUT-4.md), TEST-b337w.txt
        Human High 68 after my B336 (033f2d6e); second check Human High 137 with the heading and paragraph after it
        (13e115e9)
Not in: B97 (its second check read AI High 53 in its section, 527d1c24) and B409 (second check Human Medium 8 + High 85,
e39e8a03).
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
H = ART / 'humanize/h91-20261201'
NEW = {'B95': (H / 'TEST-b95ca.txt').read_text(encoding='utf-8').strip(),
       'B336': (H / 'TEST-b336ca.txt').read_text(encoding='utf-8').strip(),
       'B321': (H / 'TEST-b321w.txt').read_text(encoding='utf-8').strip(),
       'B337': (H / 'TEST-b337w.txt').read_text(encoding='utf-8').strip()}
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by_id = {b['id']: b for b in blocks}
for bid, new in NEW.items():
    old = by_id[bid]['md'].strip()
    assert md.count(old) == 1, bid
    md = md.replace(old, new, 1)
    by_id[bid]['md'] = new
    by_id[bid]['text'] = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', new).replace('**', '')
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied B95, B336, B321 and B337')
