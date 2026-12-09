"""Texts of round x1209d (2026-12-09, after his resume line of 01:57 UTC), pinned to ARTICLE-BEFORE-X1209D.md (578a3441).
His agmatine numbness paragraph (his, from x1123c) read AI Low 38 over "I wouldn't push through that signal ..." in the
boundary part (6e27e751); every try here is checked in that part, after what precedes it (lesson neuro-2026-12-09c)."""
import pathlib
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402,F401

A = (HERE / 'ARTICLE-BEFORE-X1209D.md').read_text(encoding='utf-8')
S1 = ("Agmatine can leave some folks flat and numb, according to reports online (although in the human studies we've only "
      "seen stomach problems), so stop it right away if you notice you're flatter or more depressed than before you started.")
S2 = ("I wouldn't push through that signal, because a few people say the numbness hung on for weeks after they quit, so it's "
      "not like one of those side effects that you'd only feel at first.")
S3 = ("Also stop if agmatine winds you up instead (more irritable, can't sleep), or you get dizziness, palpitations, nausea, "
      "loose stools or stronger cravings.")
NUMB = ' '.join([S1, S2, S3])
assert A.count(NUMB) == 1

# Way 62: name the reader's first urge (wait it out, since side effects often pass) and why it goes wrong here; his
# "I wouldn't push through" and his reason kept, his "not like one of those side effects you'd only feel at first" said
# as what the reader expects.
S2a = ("You might expect that to pass once your body gets used to agmatine, as a lot of side effects do, but I wouldn't push "
       "through it, because a few people say the numbness hung on for weeks after they quit.")
# The last sentence's "instead" said as what it is (the opposite reaction), and its two conditions each with "if".
S3a = ("Also stop if it does the opposite and winds you up (more irritable, can't sleep), or if you get dizziness, "
       "palpitations, nausea, loose stools or stronger cravings.")
# A causally different try: the urge and the order in one sentence, so the order isn't said twice (way 51), the
# condition's main clause answering it (way 65); S1's "so stop it right away" moves into that sentence.
S1b = ("Agmatine can leave some folks flat and numb, according to reports online (although in the human studies we've only "
       "seen stomach problems).")
S2b = ("If you notice you're flatter or more depressed than before you started, you might expect it to pass once your body "
       "gets used to agmatine, as a lot of side effects do, but I'd stop it right away instead of pushing through, because a "
       "few people say the numbness hung on for weeks after they quit.")
# From T1 (Human 0%, 03d901b9; the paragraph Medium 41, Low 41, Medium 24), what a reader could take two ways: "numb"
# (a body sensation, or feeling nothing) and "after they quit" (in an article on addiction, quitting a drug, or agmatine).
S1c = S1.replace("leave some folks flat and numb", "leave some folks emotionally flat and numb")
S2c = S2a.replace("after they quit.", "after they stopped taking it.")
# From T4 (Human 0%, 26bc9dff; S2 and S3 one Medium 67 window): "that" said as what it is, and "cravings" for what.
S2d = S2c.replace("You might expect that to pass", "You might expect the flatness to pass")
S3d = S3.replace("or stronger cravings.", "or stronger drug cravings.")
# From T5 (Human 0%, cb3691bf; only S2 below High, Medium 44): S2 named one thing two ways ("the flatness", "the
# numbness") and used "it" for two things ("push through it", the numbness; "stopped taking it", agmatine).
S2e = ("You might expect the numbness to pass once your body gets used to agmatine, as a lot of side effects do, but I "
       "wouldn't push through it, because a few people say it hung on for weeks after they stopped taking agmatine.")
# From T7 (Human 0%, 9dc46ece; S1 and S2 inside the High window, his S3 alone Medium 24): S3 is a list of reasons to stop
# with no tie to anything. T8 ties "winds you up" to the brake the paragraph before says agmatine is; T9 ties dizziness to
# blood pressure, his own reason elsewhere ("since it could lower that even more", question 86).
S3e = ("Also stop if agmatine does the opposite of the brake it's meant to be and winds you up (more irritable, can't sleep), "
       "or you get dizziness, palpitations, nausea, loose stools or stronger cravings.")
S3f = ("Also stop if agmatine winds you up instead (more irritable, can't sleep), or you get dizziness (it can lower your "
       "blood pressure), palpitations, nausea, loose stools or stronger cravings.")
TRIES = {
    'T1': ' '.join([S1, S2a, S3]),
    'T2': ' '.join([S1, S2a, S3a]),
    'T3': ' '.join([S1b, S2b, S3a]),
    'T4': ' '.join([S1c, S2c, S3]),
    'T4a': ' '.join([S1c, S2a, S3]),
    'T5': ' '.join([S1c, S2d, S3]),
    'T6': ' '.join([S1c, S2d, S3d]),
    'T7': ' '.join([S1c, S2e, S3]),
    'T8': ' '.join([S1c, S2e, S3e]),
    'T9': ' '.join([S1c, S2e, S3f]),
}


def article_with(p):
    return A.replace(NUMB, p)


def bound(t):
    ps = t.split('\n\n')
    i = [k for k, p in enumerate(ps) if p.startswith('My rule for now is to seek')][0]
    j = [k for k, p in enumerate(ps) if p.startswith('Uridine and 5-HTP are in this protocol')][0]
    return plain('\n\n'.join(ps[i:j]))
