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
TRIES = {
    'T1': ' '.join([S1, S2a, S3]),
    'T2': ' '.join([S1, S2a, S3a]),
    'T3': ' '.join([S1b, S2b, S3a]),
}


def article_with(p):
    return A.replace(NUMB, p)


def bound(t):
    ps = t.split('\n\n')
    i = [k for k, p in enumerate(ps) if p.startswith('My rule for now is to seek')][0]
    j = [k for k, p in enumerate(ps) if p.startswith('Uridine and 5-HTP are in this protocol')][0]
    return plain('\n\n'.join(ps[i:j]))
