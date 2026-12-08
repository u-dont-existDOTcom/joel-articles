#!/usr/bin/env python3
"""apply_h114.py - his round-69 answers (turn 114; his export of 2026-12-08 00:20 local).

  1. STAB-ORDER, approved and then revised with his own lead-in. "Too Intense? Stabilizers" in the order he asked for:
     his paragraph at the top (T112-STAB) goes; the six sections from the Metta Sniffer to Lime or EOs move to the end
     of the chapter, after Shungite, Holy Water; his lead-in (new block T114-LEAD) sits in front of them. His version
     has "but they so far they seem": the doubled word goes, as an obvious correction ("but so far they seem"). The
     link on "Metta Sniffer" is mine, as on the card.
  2. ANCHOR-TEACH, revised: his own version of "Get One Human Anchor", word for word: both paragraphs, the label above
     the script (his own new sentence, which replaces his old label, keep-as-is K33) and the script. Mine on it: the bold
     that was there (the anchor, who backs them up, the label line), the link on "Who to Contact", and the script kept
     as a quoted block, with his quotation marks.
  --check prints what would change without writing.
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
LEAD = ('The following remedies are certainly worth a try with any difficult altered state, but so far they seem to work '
        'best with ayahuasca, DMT, 5-MeO-DMT, loveyhuasca, although the [Metta Sniffer](#§metta-sniffer-chill-love) '
        'definitely has many reports of working well even sober for anxiety. I still have to do more experiments to be '
        'sure, as I have not yet tried the humic, creatine, B-12 during an actual bad trip on shrooms, iboga, or LSD.')
P1 = ('When things get too intense, it usually helps a lot to have a calm person with you (in the room is best, but '
      'failing that, a voice on the phone can work). It\'s when you\'re alone that you tend to be more vulnerable to fear '
      'or "inescapable conclusions." And when there\'s a whole group of people you can ironically feel alone in a crowd, '
      'or stuck with the loudest people by your side.')
P2 = ('So have **one calm person be the anchor** and take the lead (ideally whoever is calmest, which isn\'t always the '
      'one who knows the most about psychedelics). If the anchor is getting worn out or has too much else to deal with, '
      'it\'s time to bring in **one more calm adult** to back them up (just one more though, or you\'re back to the crowd '
      'problem), or **a crisis professional**, which in practice mostly means one of the phone lines under [Who to '
      'Contact](#§who-to-contact). And if they can\'t keep everyone from getting hurt, or there\'s any risk of violence or '
      'self-harm, don\'t wait until they\'re worn out to get that help.')
LAB = '**This is a script that you can use if you\'re in an altered state and need someone to help:**'
SC = ('> "Hi! I\'m in an intense altered state at the moment, and I need someone calm to help me ground and regulate '
      'myself. You don\'t need special training, and I\'m not asking you to solve my life, just please stay with me for a '
      'bit. My mind is going too fast, so please speak slowly. Remind me to breathe, and help me not make any drastic '
      'decisions."')

blocks = json.loads(BL.read_text(encoding='utf-8'))
assert MD.read_text(encoding='utf-8') == '\n\n'.join(b['md'] for b in blocks) + '\n'
ids = [b['id'] for b in blocks]
by = {b['id']: b for b in blocks}
assert 'T114-LEAD' not in by
for bid, new in (('B254', P1), ('B255', P2), ('B257', LAB), ('B258', SC)):
    assert by[bid].get('text') is None
    by[bid]['md'] = new
assert by['B257']['kind'] == 'p' and by['B258']['kind'] == 'blockquote'

i, j = ids.index('B181'), ids.index('R30-OILS2')
assert ids[i - 1] == 'B180d' and ids[j + 1] == 'B199' and ids.index('T112-STAB') == ids.index('B180') + 1
group = blocks[i:j + 1]
assert [g['id'] for g in group][0::3][:5] == ['B181', 'B183', 'H54-CREATINE-H', 'H89-B12-H', 'H54-MANGO-H']
rest = [b for b in blocks if b not in group and b['id'] != 'T112-STAB']
k = [b['id'] for b in rest].index('B208')
assert rest[k - 1]['id'] == 'B197' and rest[k + 1]['id'] == 'B169'
lead = {'id': 'T114-LEAD', 'kind': 'p', 'md': LEAD, 'text': None}
new = rest[:k] + [lead] + group + rest[k:]
assert len(new) == len(blocks)   # one block out, one in
if '--check' in sys.argv:
    a = [b['id'] for b in new]
    print('would apply: B254, B255, B257, B258 as his version; T112-STAB out; order now',
          [x for x in a[a.index('B180'):a.index('B169') + 1] if by.get(x, lead)['kind'].startswith('h') or x == 'T114-LEAD'])
    sys.exit(0)
MD.write_text('\n\n'.join(b['md'] for b in new) + '\n', encoding='utf-8')
BL.write_text(json.dumps(new, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: his Get One Human Anchor; the Stabilizers in his order with his lead-in (T114-LEAD)')
