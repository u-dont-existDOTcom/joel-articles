#!/usr/bin/env python3
"""apply_h109.py - turn 109 (his round-64 export of 2026-12-07 00:45 local, review/r64/ANSWERS-R64-20261207-0045.json, and
his message of the same minute).

  ORDER-LINE: his own order paragraph replaces B252, word for word (his comment on the card). "the environment" links The
    First Five Minutes and "the meaning of the experience" links After the Storm (my links, on his words).
  MANTRA-3X: his version of B83, word for word.
  DEMONS: "a but i fixed the medium sections": B395 and B401 as in his check
    https://www.pangram.com/history/08079d67-08b3-4943-a671-564e3e0d5d28 (Human, High 292, one window); the rest of the
    section already matched it. --check rebuilds his checked text from the guide and prints its SHA-256 (53e87ab8...).
  Systema (his message): the Breath entry's Systema item said from his new words, linked to systema.innerself.love.
  Applied after this script, by hand in the turn's shell and recorded here: the Music entry of the Grounding Menu (B304)
    turned from the helper to the one tripping, as NEW-h110.json has it under MUS (Human High 143 before and after:
    946ee865, 325d3ae8).
"""
import hashlib, json, pathlib, sys
ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
B252 = ('A useful order for grounding starts with noticing [the environment](#§the-first-five-minutes), and whether it can '
        'be more comfortable. Then noticing the body\'s feelings. Then recognizing that time is passing and nothing happening '
        'now is permanent. Once reality is established to that degree, connect to someone who can help with co-regulation. '
        'Then finally consider [the meaning of the experience](#§after-the-storm) from that grounded place, with support. '
        'Most jump straight into the whirlpool of "what does this mean?" because the experience feels so extraordinary.')
B83 = ("Whether you're the tripper or the sitter, the task is to send love to the one who is suffering, in the ways they can "
       "best receive it.")
B395 = ('I have faced demons and jinn during psychedelic and exorcism-type situations. The most important thing I discovered '
        'was that fighting them did not help, because they loved to fight. Sending unconditional love is what they needed, '
        'but couldn\'t ask for.')
B401 = ('When you meet a demon with love, the demon has nothing to hook into, since its hooks catch on hatred, fear, pride '
        'and grandiosity, not on love.')
SYS_OLD = ("- Systema continuous partial breathing in coordination with relaxed movement and muscular detensioning is "
           "excellent for entering a flow state. It helps to watch [a video](https://www.youtube.com/shorts/Nar2-nvomAk) on "
           "how to do it prior though, as it's a bit tricky to understand compared to simple reduced breathing.")
SYS_NEW = json.loads((ART / 'humanize/h91-20261201/NEW-h110.json').read_text(encoding='utf-8'))['SYS']
blocks = json.loads(BL.read_text(encoding='utf-8'))
by = {b['id']: b for b in blocks}
if '--check' in sys.argv:
    ids = [b['id'] for b in blocks]
    i = ids.index('B394')
    sec = [blocks[i]]
    for b in blocks[i + 1:]:
        if b['kind'].startswith('h'):
            break
        sec.append(b)
    print(hashlib.sha256('\n\n'.join(b['md'] for b in sec).encode('utf-8')).hexdigest())
    sys.exit(0)
md = MD.read_text(encoding='utf-8')
for bid, new in (('B252', B252), ('B83', B83), ('B395', B395), ('B401', B401)):
    old = by[bid]['md']
    assert md.count(old) == 1, bid
    md = md.replace(old, new, 1)
    by[bid]['md'] = new
    if by[bid].get('text') is not None:
        by[bid]['text'] = new
if '--no-systema' not in sys.argv:
    b302 = by['B302']
    assert b302['md'].count(SYS_OLD) == 1 and md.count(SYS_OLD) == 1
    md = md.replace(SYS_OLD, SYS_NEW, 1)
    b302['md'] = b302['md'].replace(SYS_OLD, SYS_NEW, 1)
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied')
