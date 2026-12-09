"""Round x1209l (2026-12-09, his message of 19:25 UTC, joel-20261209-1925-message.txt), pinned to ARTICLE-BEFORE-X1209L.md
(880f0b08, the article as it went into his post at 19:00 UTC).

His fix: "i'd recommend people try real keto if they don't get much immediate benefit from BHB salts btw so need to fix
that in the  article also if it doesn't say that". The article didn't: Strategy A's paragraph ends on the Amazon reviews.
SA_NEW joins his recommendation to that last sentence (his fixes brief, way 8: a short line joined to the sentence it
finishes), with the reason the reader would ask for: the salts not working for you doesn't mean ketones won't.
"""
import pathlib
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402,F401

A = (HERE / 'ARTICLE-BEFORE-X1209L.md').read_text(encoding='utf-8')
PS = A.split('\n\n')


def para(start):
    (p,) = [x for x in PS if x.startswith(start)]
    return p


SA = para('You can get those ketones two ways')
OLD_END = 'Amazon reviews do show many folks noting increased mental clarity, though.'
assert SA.endswith(OLD_END)
NEW_END = ('Amazon reviews do show many folks noting increased mental clarity, though not everyone feels it, so if the salts '
           "don't do much for you right away, try the real keto diet (Strategy B, below) before you write off ketones.")
SA_NEW = SA[:-len(OLD_END)] + NEW_END
ATP = para('If your cortisol is normal or low')
SB = para('For the repair weeks (Weeks 3')
HEAD = '### Fixing ATP Signaling if Cortisol Isn\'t High'
SECTION = '\n\n'.join([HEAD.lstrip('# ')] + [plain(x) for x in (ATP, SA_NEW, SB)])


def article_after():
    assert A.count(SA) == 1
    return A.replace(SA, SA_NEW)


A2 = article_after()

# After L1 (the paragraph by itself: one Human High window, 155261d0) and L2 (the section: AI Low and Medium over the
# paragraph's first two sentences, unchanged ones, Human Medium over the new sentence, Human Low over Strategy B's first,
# 3a824066): L3 is the section as it stood (the baseline: were those windows there before?), and V2 says the
# recommendation in its own sentence, in his register ("I'd"), with the reason after it.
SECTION_OLD = '\n\n'.join([HEAD.lstrip('# ')] + [plain(x) for x in (ATP, SA, SB)])
NEW_END_V2 = ('Amazon reviews do show many folks noting increased mental clarity, though. But if you don\'t notice much from '
              "the salts right away, I'd still try the real keto diet (Strategy B, below) before giving up on ketones.")
SA_V2 = SA[:-len(OLD_END)] + NEW_END_V2
SECTION_V2 = '\n\n'.join([HEAD.lstrip('# ')] + [plain(x) for x in (ATP, SA_V2, SB)])

# L3 (baseline, 16499854): the same weak windows were there before the change: Strategy A's first sentence Human Low, its
# label-led second ("Strategy A, the "Crisis Mode", is for when ...: you drink ...") AI Low, Strategy B's first ("... you
# switch to Strategy B, the "Resilience Mode": a keto diet ...") Human Low. His whole check read them High (another
# segmentation), so no check had shown them until now. L4 (c64455a9): V2's own sentence Human Medium. V3 fixes the
# three: the reader's situation first and the strategy's name after it (payoff first, no label-then-colon), the two
# strategies tied by the same words ("real keto diet"), and V2's recommendation kept.
SA_V3 = SA_V2.replace(
    'Strategy A, the "Crisis Mode", is for when you\'re in a crisis and need the fog to lift fast: you drink BHB '
    '(beta-hydroxybutyrate) salts, which bring their own sodium, and keep eating a standard low-sugar diet.',
    'If you\'re in a crisis and need the fog to lift fast, Strategy A (the "Crisis Mode") has you drink BHB '
    '(beta-hydroxybutyrate) salts, which bring their own sodium, while you keep eating a standard low-sugar diet.').replace(
    'and they\'re opposites when it comes to salt', 'and the two are opposites when it comes to salt')
assert SA_V3 != SA_V2 and SA_V3.count('Strategy A (the "Crisis Mode")') == 1 and 'the two are opposites' in SA_V3
SB_V3 = SB.replace(
    'you switch to Strategy B, the "Resilience Mode": a keto diet with carbs under 20g/day, so your liver makes the '
    'ketones itself.',
    'you\'d switch to Strategy B, the "Resilience Mode", which is a real keto diet with carbs under 20g a day, so your '
    'liver makes the ketones itself.').replace('For the repair weeks (Weeks 3', 'Once you\'re into the repair weeks (Weeks 3')
assert SB_V3 != SB and SB_V3.startswith("Once you're into the repair weeks") and 'which is a real keto diet' in SB_V3
SECTION_V3 = '\n\n'.join([HEAD.lstrip('# ')] + [plain(x) for x in (ATP, SA_V3, SB_V3)])
