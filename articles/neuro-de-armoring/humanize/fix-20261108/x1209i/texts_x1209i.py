"""Round x1209i (2026-12-09, his answers of 16:38 UTC to the x1209h page, ANSWERS-X1209H-20261209-1638.json), pinned to
ARTICLE-BEFORE-X1209I.md (c131ddbd):

  W-PERRY          approved: "his visual distraction approach" -> "a visual distraction approach"
  W-SLIP-DCS       approved: "improved outcomes to exposure therapy" -> "of"
  W-SLIP-NAC       approved: "helps glutamate storms" -> "helps with", and his note: "p2 should be switched with p3 that's
                   why it makes no sense" (his check c2cb0a7a, one Human High window of 147: the sulforaphane paragraph,
                   then the sprouts lines, in one paragraph)
  W-SLIP-WHETHER   revised: "whether", and "Everyone's different." cut ("everyone's different was overcompletion plus
                   too short")
"""
import json
import pathlib
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402,F401

A = (HERE / 'ARTICLE-BEFORE-X1209I.md').read_text(encoding='utf-8')
ANS = {it['id']: it for it in json.loads((HERE / 'ANSWERS-X1209H-20261209-1638.json').read_text(encoding='utf-8'))['items']}
assert [ANS[k]['status'] for k in ('W-PERRY', 'W-SLIP-DCS', 'W-SLIP-NAC', 'W-SLIP-WHETHER')] == ['approved', 'approved', 'approved', 'revise']
PS = A.split('\n\n')


def para(start):
    (p,) = [x for x in PS if x.startswith(start)]
    return p


PERRY = para('The Fix: Cool the signaling down first')
DCS = para('Why would D-serine make therapy work better?')
NAC = para('NAC (N-acetylcysteine) helps glutamate storms')
SPROUTS = para('Broccoli sprouts are the easy way to get sulforaphane.')
SULF = para('In a glutamate storm, sulforaphane may help')
WHETHER = para('Agmatine with psychedelics is more complicated')
assert ANS['W-PERRY']['before'] == plain(PERRY) and ANS['W-SLIP-DCS']['before'] == plain(DCS)
assert ANS['W-SLIP-NAC']['before'] == plain(NAC) and ANS['W-SLIP-WHETHER']['before'] == plain(WHETHER)

PERRY_NEW = PERRY.replace('and then use his visual distraction approach', 'and then use a visual distraction approach')
DCS_NEW = DCS.replace('improved outcomes to exposure therapy', 'improved outcomes of exposure therapy')
NAC_NEW = NAC.replace('helps glutamate storms', 'helps with glutamate storms')
WHETHER_NEW = WHETHER.replace("I can't say to take it with them or not", "I can't say whether to take it with them or not").replace(
    ' Everyone\'s different.', '')
assert plain(WHETHER_NEW) == ANS['W-SLIP-WHETHER']['your_version'].rstrip()
assert plain(NAC_NEW) == ANS['W-SLIP-NAC']['your_version'] and plain(PERRY_NEW) == ANS['W-PERRY']['my_version']
assert plain(DCS_NEW) == ANS['W-SLIP-DCS']['my_version']
# His switch: the sprouts lines after the sulforaphane paragraph, in one paragraph, as his check c2cb0a7a has them.
SULF_NEW = SULF + ' ' + SPROUTS
HIS_CHECK = (HERE.parent / 'joel-20261209-1638-check-c2cb0a7a.txt')


def article_after():
    t = A
    for old, new in ((PERRY, PERRY_NEW), (DCS, DCS_NEW), (NAC, NAC_NEW), (WHETHER, WHETHER_NEW)):
        assert t.count(old) == 1
        t = t.replace(old, new)
    assert t.count('\n\n' + SPROUTS + '\n\n') == 1 and t.count(SULF) == 1
    t = t.replace('\n\n' + SPROUTS + '\n\n', '\n\n').replace(SULF, SULF_NEW)
    return t


# --- Scenario B, after his answers (article 61b3c8f0, A2). x1209h held "Dissociation" for "Disassociation": with the
# right word the Mechanism label under it reads Medium 7 in s12 (a65b0147). Scenario B is two labels with no sentence:
# "Symptoms: ..." and "Mechanism: Hypometabolism (Low Fuel) or Toxicity (Static)." B1 keeps the Symptoms line with the
# right word and says the Mechanism as a sentence a reader can follow (what each term means for them). B2 adds where the
# article says what to do about the fuel side (the "Lagging" System section), since Scenario B, unlike A and C, has no Fix.
A2 = article_after()
SB_SYM_OLD = 'Symptoms: Confusion, Disassociation, Low Energy, "Lagging."'
SB_SYM_NEW = 'Symptoms: Confusion, Dissociation, Low Energy, "Lagging."'
SB_MECH_OLD = 'Mechanism: Hypometabolism (Low Fuel) or Toxicity (Static).'
SB_MECH_B1 = ('Mechanism: Either your brain is running low on fuel (hypometabolism), or toxins are putting "static" on its '
              'signals.')
SB_MECH_B2 = ('Mechanism: Either your brain is running low on fuel (hypometabolism), or toxins are putting "static" on its '
              'signals. For the fuel side, see the ['
              '"Lagging" System section](https://ibogaqueen.substack.com/i/181671197/the-lagging-system-toxicity-and-hypometabolism).')


def sb(mech):
    t = A2.replace(SB_SYM_OLD, SB_SYM_NEW).replace(SB_MECH_OLD, mech)
    q = t.split('\n\n')
    i = [n for n, x in enumerate(q) if x.startswith('Tabernanthe elliptica')][0]
    j = [n for n, x in enumerate(q) if x.startswith('Warning: High doses of D-Serine')][0]
    return t, plain('\n\n'.join(q[i:j + 1]))


# --- checks-1209ax: B1 (000aa829) Low 18 and B2 (33ab761d) Low 27 over the Mechanism sentence: worse than the label's
# Medium 7. B3 follows his Scenario A, which has no Mechanism label: its Symptoms line ends on what they come from ("All
# this is related to your brain's signal transmission firing too hot."). So Scenario B's two labels become one Symptoms
# block in that shape, the list in sentence case like Scenario A's. B4: B3 without the term in brackets.
SB_B3 = ('Symptoms: Confusion, dissociation, low energy, "lagging." All this can come from your brain running low on fuel '
         '(hypometabolism), or from toxins putting "static" on its signals.')
SB_B4 = ('Symptoms: Confusion, dissociation, low energy, "lagging." All this can come from your brain running low on fuel, '
         'or from toxins putting "static" on its signals.')


def sb2(block):
    t = A2.replace(SB_SYM_OLD + '\n\n' + SB_MECH_OLD, block)
    assert t != A2
    q = t.split('\n\n')
    i = [n for n, x in enumerate(q) if x.startswith('Tabernanthe elliptica')][0]
    j = [n for n, x in enumerate(q) if x.startswith('Warning: High doses of D-Serine')][0]
    return t, plain('\n\n'.join(q[i:j + 1]))


# --- checks-1209ay: B4 (78a8a054) one Human High window of 1007 over s12; B3 (23f297d0) Low 20 over its sentence with the
# bracketed term (and his Scenario A line Medium 13 beside it). B4 goes in. Its block is under 50 words, so the gate's
# check is the pair: B4 with the Scenario C symptoms paragraph after it (the image placeholder between left out).
A3, _ = sb2(SB_B4)
_q3 = A3.split('\n\n')
_b = [n for n, x in enumerate(_q3) if x == SB_B4][0]
_c = [n for n, x in enumerate(_q3) if x.startswith('Symptoms: If you feel numb')][0]
PAIR_B4 = plain(SB_B4) + '\n\n' + plain(_q3[_c])
