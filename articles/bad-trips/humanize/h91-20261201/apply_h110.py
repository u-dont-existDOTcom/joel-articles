#!/usr/bin/env python3
"""apply_h110.py - his round-65 answers and his message of 2026-12-07 17:15 local (turn 110).

  His export: articles/bad-trips/review/r65/ANSWERS-R65-20261207-1715.json.
  1. WHO-BRAIN-STEPS, "revise": step 1 of "My Brain Feels Damaged" is his own version, word for word. Mine on it: the
     links (DMSO, the humic acid evidence, creatine, B-12 and the sniffer to their sections, sniffrelax.com), the bold on
     its first words like the other steps, "dilluted" spelled "diluted", and the stop moved inside the bracket.
  2. WHO-CHEST, approved: "even if their pain fades ... getting them a medical checkup later."
  3. AUDIENCE, approved: the framing paragraph after the Tripsitting chapter's opening. It read Human with two windows
     below High (b80429d2), so it goes in through the gate as a card he approved (rules audit card C04) and stays on
     the list of what is left.
  4. SYSTEMA, his comment: his two paragraphs replace the Breath entry's Systema item, under a little subheading, as his
     message asks ("maybe you can make a little subheading for systema brewathing part so that if it's referenced
     elsewhere in the article it can point back to that anchor"). Mine: the heading's words, and the link to
     systema.innerself.love on his first two words (his instruction of 00:45).
  5. MENU-ORDER, approved: the Time entry before Human.
  6. WHO-MH-LIST, approved: "You can't function afterward".

  --check prints what would change without writing.
"""
import json, pathlib, subprocess, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
LEDGER = ART / 'humanize' / 'pangram-ledger.jsonl'
WHERE = 'articles/bad-trips/review/r65/ANSWERS-R65-20261207-1715.json, turn 110'

STEP1 = ("1. **[DMSO](#§dmso) is the first thing** and it can be rubbed onto clean skin, but once it dries out it stops "
         "working. Smelling also works, but again, they need to keep smelling. The only way that seems to help continuously "
         "is oral ingestion, diluted in whatever drink (if they can handle the taste). Also have them smell humic acid; if "
         "that doesn't help, give them a 5mg lick of it. (See [humic acid evidence here](http://humicacid.u-dont-exist.com).) "
         "[Creatine](#§creatine-for-brain-and-bliss) and [vitamin B-12](#§methyl-b12-for-clarity) (especially methylated) are "
         "also helpful to smell. If you have my [Metta Sniffer](#§metta-sniffer-chill-love), that contains many of these + "
         "other beneficial ingredients, although I find it works best with ayahuasca, loveyhuasca, DMT and 5-MeO-DMT. More "
         "info at [sniffrelax.com](http://sniffrelax.com).")
CHEST_OLD = "so even if you feel the pain fade, it could still be worth having a medical checkup later."
CHEST_NEW = "so even if their pain fades, it could still be worth getting them a medical checkup later."
FRAME = ("I wrote this for two people: the one tripping and the one sitting with them. If you're tripping alone, you're "
         "both, because the tripper is also the sitter of their own trip, and can take the role of the inner adult caring "
         "for the inner child (my [Inner Child Therapy guide](http://innerchild.u-dont-exist.com) shows how). When a part "
         "talks to the sitter and nobody's sitting with you, do it for yourself.")
SYS_H = "#### Systema Breathing"
SYS_1 = ("[Systema breathing](https://systema.innerself.love) is more subtle to understand, but can be more relaxing and "
         "blissful also. The idea here is to keep your breath flowing continuously (inhaling through the nose), without "
         "forcing any timing or volume (it's not a breathwork exercise). Normally we put our breath in the back seat, and we "
         "even forget to breathe when we are focused on something \"more important.\" By putting breathing into the driver's "
         "seat, as priority number #1, the parasympathetic nervous system takes control automatically, helping to relax all "
         "our thoughts and movements.")
SYS_2 = ("As you breathe, imagine the breath going through and infusing into everything the body and mind do. Keep awareness "
         "of the breath and awareness of the body as disjoint awareness streams that interweave, rather than hyperfocusing on "
         "whether you are breathing or not. It's really amazing the kind of durable flow state this can produce instantly.")
MH_OLD, MH_NEW = "- The person can't function afterward", "- You can't function afterward"

check_only = '--check' in sys.argv
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by = {b['id']: b for b in blocks}
ids = lambda: [b['id'] for b in blocks]


def setmd(bid, new):
    global md
    old = by[bid]['md']
    assert md.count(old) == 1, (bid, md.count(old))
    md = md.replace(old, new, 1)
    by[bid]['md'] = new
    if by[bid].get('text') is not None:
        by[bid]['text'] = new


def newblock(after, bid, kind, text):
    assert bid not in by
    b = {'id': bid, 'kind': kind, 'md': text, 'text': None}
    blocks.insert(ids().index(after) + 1, b)
    by[bid] = b


# 1. step 1 of the brain steps
lines = by['B144']['md'].split('\n')
assert lines[0].startswith('1. **[DMSO](#§dmso) immediately.') and len(lines) == 5
setmd('B144', '\n'.join([STEP1] + lines[1:]))
# 2. Chest Pain's last line
assert by['R37-CHEST-2']['md'].count(CHEST_OLD) == 1
setmd('R37-CHEST-2', by['R37-CHEST-2']['md'].replace(CHEST_OLD, CHEST_NEW))
# 3. the framing paragraph, after the chapter's opening and before "The First Five Minutes"
join = by['B232']['md'] + '\n\n' + by['B233']['md']
assert md.count(join) == 1 and ids().index('B233') == ids().index('B232') + 1
md = md.replace(join, by['B232']['md'] + '\n\n' + FRAME + '\n\n' + by['B233']['md'], 1)
newblock('B232', 'T110-FRAME', 'p', FRAME)
# 4. Systema breathing: its item leaves the Breath list; a little heading and his two paragraphs follow the list
items = by['B302']['md'].split('\n')
assert len(items) == 4 and items[2].startswith('- Or try [Systema breathing](https://systema.innerself.love):')
setmd('B302', '\n'.join(items[:2] + items[3:]))
at = by['B302']['md'] + '\n\n' + by['B303']['md']
assert md.count(at) == 1 and ids().index('B303') == ids().index('B302') + 1
md = md.replace(at, '\n\n'.join([by['B302']['md'], SYS_H, SYS_1, SYS_2, by['B303']['md']]), 1)
newblock('B302', 'T110-SYS-H', 'h4', SYS_H)
newblock('T110-SYS-H', 'T110-SYS-1', 'p', SYS_1)
newblock('T110-SYS-1', 'T110-SYS-2', 'p', SYS_2)
# 5. the Time entry before Human
order = ['B307', 'B308', 'B309', 'B310']
i = ids().index('B307')
assert ids()[i:i + 4] == order
old = '\n\n'.join(by[k]['md'] for k in order)
assert md.count(old) == 1
moved = ['B309', 'B310', 'B307', 'B308']
md = md.replace(old, '\n\n'.join(by[k]['md'] for k in moved), 1)
blocks[i:i + 4] = [by[k] for k in moved]
# 6. the mental-health list
assert by['B97']['md'].count(MH_OLD) == 1
setmd('B97', by['B97']['md'].replace(MH_OLD, MH_NEW))

if check_only:
    print('would apply: B144 step 1 (his), R37-CHEST-2, T110-FRAME (new), B302 with T110-SYS-H, -1, -2 (new), '
          'Time before Human, B97')
    sys.exit(0)
# the framing paragraph is mine on his idea, approved on a card with two windows below High: the gate records that
r = subprocess.run([sys.executable, 'tools/humanization/apply_gate.py', str(LEDGER), '--text', FRAME,
                    '--owner-card', 'AUDIENCE (round 65)',
                    '--owner-words', 'approved (status "approved", no comment, 2026-12-07T17:06:51Z)',
                    '--owner-where', WHERE], capture_output=True, text=True)
print((r.stdout + r.stderr).strip()[-600:])
if r.returncode:
    sys.exit('apply_gate.py refused the framing paragraph')
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: B144 step 1 his; R37-CHEST-2; T110-FRAME new; B302 without its Systema item, T110-SYS-H, T110-SYS-1, '
      'T110-SYS-2 new; Time before Human; B97')
