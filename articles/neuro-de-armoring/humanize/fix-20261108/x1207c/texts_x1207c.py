"""Round x1207c (2026-12-07, his answers of 01:40 UTC): 80a with his note on beet greens, and 81a."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'x1207b'))
import texts_x1207b as B  # noqa: E402

GUT = 'http://gut.u-dont-exist.com/'
STRAT_OLD = ('The Strategy: Eat 2 large potatoes and 2 cups of greens every single day. That gets you close to the target, '
             'and the rest comes from your other food.')
# 80a: his words for the change; his note on beet greens after it, in his words, with the pointer to his gut article
# said as what the reader finds there.
STRAT = ('The Strategy: Eat 2 medium potatoes and 2 cups of beet greens every single day. That gets you close to the '
         'target, and the rest comes from your other food. Beet greens also help with bile flow and digestion, so that\'s '
         'a win win, but some people are sensitive to oxalates, and beet greens are high in those, like spinach. There '
         'are things you can do to process oxalates better, which I won\'t get deep into here, but my [gut '
         'article](' + GUT + ') touches on the gut bacteria that break them down.')
AGM_OLD = '\n\n'.join(B.OLD)
AGM = B.PROPOSED  # 81a


# checks-1207c1: STRAT Human, High 15 / Low 15 / High 62 (29de9493): the Low window is my sentence from an earlier round,
# "That gets you close to the target, and the rest comes from your other food." It says nothing the reader can check (how
# close?), so it says the sum, ~4,450mg, in his tilde style (s2); or it joins the first sentence (s3).
def strat_with(second):
    return STRAT.replace("That gets you close to the target, and the rest comes from your other food.", second)
S2 = strat_with("That's ~4,450mg, close to the target, and your other food covers the rest.")
S3 = STRAT.replace("every single day. That gets you close to the target, and the rest comes from your other food.",
                   "every single day, which gets you to ~4,450mg, close to the target, and your other food can cover the rest.")
assert S2 != STRAT and S3 != STRAT


# checks-1207c2: worse both ways. s2 (the sum as its own sentence): Low 30 over the first two sentences, Medium over his
# note's first sentence, High (110267a2); s3 (joined): one Low window (b107cce2). The number pulled the first sentence
# down too. So the sentence goes back to s1's shape. s4 cuts it: the reader can add up the menu, and his note follows
# straight on from the strategy (R-cut-repeats: a sentence of mine the reader can lose). s5 keeps the point in plainer
# words, without the target named twice in the stretch's last lines.
S4 = strat_with('').replace('every single day.  Beet', 'every single day. Beet')
S5 = strat_with("That gets you most of the way there, and whatever else you eat covers the rest.")
assert '  ' not in S4
