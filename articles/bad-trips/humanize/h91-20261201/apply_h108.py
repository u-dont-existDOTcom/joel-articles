#!/usr/bin/env python3
"""apply_h108.py - turn 108 (his message of 2026-12-06 23:15 local): his answer to item 12, "cut, it's already expolained
right after that".

  B87 goes from the opening of "My Acute Rescue Remedies": "A horrible thought isn't automatically a revelation. The body
  may need quiet, water, cooling, warmth, rest, or a calmer room. The body is part of the spiritual field." With it out the
  opening reads Human High in one window of 263 (https://www.pangram.com/history/a550e2df-bf06-4f06-baf5-8c7d9357b296);
  with it in, AI 22% (https://www.pangram.com/history/235af7bf-4a91-4e0d-b1a4-89d638262ead). The cut text is kept here and
  in OWNER-EDITS.json (t108-b87-cut), so it can be put back.
"""
import json, pathlib
ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
CUT = ("A horrible thought isn't automatically a revelation. The body may need quiet, water, cooling, warmth, rest, or a "
       "calmer room. The body is part of the spiritual field.")
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
b87 = [b for b in blocks if b['id'] == 'B87'][0]
assert b87['md'] == CUT, b87['md']
assert md.count(CUT + '\n\n') == 1
MD.write_text(md.replace(CUT + '\n\n', '', 1), encoding='utf-8')
BL.write_text(json.dumps([b for b in blocks if b['id'] != 'B87'], indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('B87 cut')


# --- his answers to items 15 and 16, written in (same message) ---------------------------------------------------------
# 15, gratitude: "we can't remove gratitude that's like a core feature here. for me, in a hard trip, i find that if i say
#   "thank you" to the difficulty, it cuts away the fight that produces a lot of the challenge. like let's say there's a
#   voice that says "You're destroying your life!" ok regardless of whether you're in a trip or not, maybe your dad is
#   saying that, you can take it as an attack or you can be like Mr Rogers and say "thank you, can you explain more abotu
#   what you'd recommend?"" B388 is that answer nearly word for word; "Sometimes that shifts the whole field." goes from
#   B387. The section then reads Human High in one window of 189 (693a1883); the paragraph alone High 87 (d316ba43).
# 16, Demons: "i had to show her how to send love to the attacking demon. how to realize it was attacking because of its
#   own lack of love. imagine it as needy." B396 says it where it said only "I had to show her"; B398 and B399 (the
#   slogans) go; B400 loses "Love is a better move, although" and "Practice being the space rather than the storm.". The
#   section reads Human: High 29, Medium 3, High 170, Medium 11, High 76 (3046f4cc); the two Medium windows are his own
#   "Sending love did." and "It might look passive, but this is how you become unhookable."
NEW = json.loads((ART / 'humanize/h91-20261201/NEW-h109.json').read_text(encoding='utf-8'))
OLD = {
 'B387': ' Sometimes that shifts the whole field.',
 'B398': 'Hatred, fear, shame, pride, and rage make hooks. Love removes hooks.',
 'B399': ('The common mistake is fighting the terrifying thing with the energy it already consumes. Panic fights panic, '
          'hatred fights hatred, pride fights pride, and suddenly a small war is running inside consciousness.'),
}
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by = {b['id']: b for b in blocks}
assert by['B398']['md'] == OLD['B398'] and by['B399']['md'] == OLD['B399'] and OLD['B387'] in by['B387']['md']
repl = {'B387': NEW['B387b'], 'B388': NEW['B388b'], 'B396': NEW['B396n'], 'B400': NEW['B400b']}
for bid, new in repl.items():
    old = by[bid]['md']
    assert md.count(old) == 1, bid
    md = md.replace(old, new, 1)
    by[bid]['md'] = new
    by[bid]['text'] = new
for bid in ('B398', 'B399'):
    old = by[bid]['md'] + '\n\n'
    assert md.count(old) == 1, bid
    md = md.replace(old, '', 1)
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps([b for b in blocks if b['id'] not in ('B398', 'B399')], indent=1, ensure_ascii=False) + '\n',
              encoding='utf-8')
print('B387, B388, B396, B400 changed; B398 and B399 cut')
