"""Texts of round x1209f (2026-12-09, after his "continue until you need me" of 13:04 UTC), pinned to
ARTICLE-BEFORE-X1209F.md (efb2da08, W-AGM-NUMB in)."""
import pathlib
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1209d'))
sys.path.insert(0, str(HERE.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402,F401
import texts_x1209d as D  # noqa: E402

A = (HERE / 'ARTICLE-BEFORE-X1209F.md').read_text(encoding='utf-8')
assert D.s01(A) == D.s01(D.A), 's01 is unchanged since x1209d'
DMSO_OLD, K_OLD, K_K2 = D.DMSO_OLD, D.K_OLD, D.K_K2
DMSO_PARA = [p for p in A.split('\n\n') if p.startswith(DMSO_OLD)][0]
K_PARA = [p for p in A.split('\n\n') if K_OLD in p][0]

# A causally different try at the DMSO caution: five wordings of a sentence that says what DMSO does read AI, so no
# such sentence; the reason goes with each thing the reader does, where they do it (his 2026-12-08 rule: explain why
# while giving the instruction; his W-AGM note: ideas "broken up, and islanded").
DMSO_F1 = DMSO_PARA.replace(
    "It's a solvent that goes straight through your skin and lungs into your blood, and it can carry in whatever else is in "
    "the bottle or on your skin. So you should use 99.9% Pharmaceutical Grade DMSO, ideally in a glass bottle, since it can "
    "leach chemicals out of some plastics.",
    "Buy 99.9% Pharmaceutical Grade DMSO, because anything else in the bottle goes into your blood along with it, and get "
    "it in glass if you can, because DMSO can leach chemicals out of some plastics.").replace(
    "Before using it, wash any lotions or other products off your hands and nose.",
    "Before using it, wash any lotions or other products off your hands and nose, because DMSO takes what's on your skin "
    "into your blood the same way.")
assert DMSO_F1 != DMSO_PARA and DMSO_F1.count('because') == 3


def s01(t=None):
    return D.s01(t or A)

# The diagnostic X1 (7827ab1e): s01 without the potassium caution reads one Human High window of 746 words, the DMSO
# caution as it stands included. So the potassium caution (mine, x1125a/x1126c) is what pulls the block down. Its second
# sentence is a definition on its own ("Those are the ACE inhibitors and ARBs, and with either kind, ..."), the islanded
# idea his W-AGM note names; K6 joins it to the order it explains, in his Shield wording ("like an ACE inhibitor or an
# ARB"), with "ask your doctor" for "consult a doctor"; K7 adds why a heart condition is on the list.
K_K6 = ("than most people get, so ask your doctor first if you have kidney disease or a heart condition, or take a blood "
        "pressure drug that holds on to potassium, like an ACE inhibitor or an ARB, since with those drugs, or with weak "
        "kidneys, potassium can build up in your blood.")
K_K7 = ("than most people get, so ask your doctor first if you have kidney disease or a heart condition, or take a blood "
        "pressure drug that holds on to potassium, like an ACE inhibitor or an ARB, since with those drugs, or with weak "
        "kidneys, potassium can build up in your blood (and too much of it can throw off your heart rhythm).")

# The position test (checks-1209ad): the potassium caution after the plant medicines reads High as it stands (M1,
# e56691c3) and as K7 (M2, 97c92cd2); the one window left is his "On top of that ..." (W-COG-SEC) at the cut's end.
_ps = A.split('\n\n')
_i = _ps.index(K_PARA)
assert _ps[_i + 1].startswith('The plant medicines in this protocol')


def moved(kpara, t=None):
    q = list((t or A).split('\n\n'))
    i = q.index(K_PARA)
    q[i], q[i + 1] = q[i + 1], kpara
    return '\n\n'.join(q)


K7_PARA = K_PARA.replace(K_OLD, K_K7)


def s01_plus2(t):
    """s01 and the two paragraphs after it (the lion's mane warning and agmatine's optional add-on), so his sentence at
    s01's end is read with what follows it."""
    ps = t.split('\n\n')
    j = [k for k, p in enumerate(ps) if p.startswith("If you take lion's mane")][0]
    i = 1 if plain(ps[0]).strip() == 'image 1' else 0
    return plain('\n\n'.join(ps[i:j + 2]))
