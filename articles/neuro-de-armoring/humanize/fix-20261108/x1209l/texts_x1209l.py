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

# L5 (ac919449): V3 in the section read worse, Strategy A's crisis sentence AI High and the recommendation with Strategy
# B's first sentence AI Low 69; by themselves, Strategy A V3 one High window (701e0c54) and Strategy B V3 two Medium
# (0a233a3e). Naming the situation first didn't help: the sentence is still a bare instruction (you drink X, which
# brings Y, while you keep Z). V4 says why, the way his fixes do (way: explain the why while giving the instruction):
# why the salts in a crisis (a keto diet takes a few days to get your liver making ketones), why try the diet if the
# salts don't help (the ketones from one drink are back to baseline within 3-4 hours, Stubbs, et al, 2017, the paper the
# old BHB table's "3-4 hours" comes from), and Strategy B picks up the "few days" (R-connect).
STUBBS = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5670148/'
SA_V4 = SA_V3.replace(
    'If you\'re in a crisis and need the fog to lift fast, Strategy A (the "Crisis Mode") has you drink BHB '
    '(beta-hydroxybutyrate) salts, which bring their own sodium, while you keep eating a standard low-sugar diet.',
    'In a crisis, when you need the fog to lift fast, you can\'t wait the few days it takes a keto diet to get your liver '
    'making ketones, so Strategy A (the "Crisis Mode") has you drink BHB (beta-hydroxybutyrate) salts instead, which bring '
    'their own sodium, while you keep eating a standard low-sugar diet.').replace(
    'But if you don\'t notice much from the salts right away, I\'d still try the real keto diet (Strategy B, below) before '
    'giving up on ketones.',
    'But the ketones from one drink of the salts are gone from your blood within 3–4 hours ([Stubbs, et al, 2017](' + STUBBS +
    ')), and a keto diet keeps them up all day, so if you don\'t notice much from the salts right away, I\'d still try the '
    'real keto diet (Strategy B, below) before giving up on ketones.')
assert SA_V4.count('few days it takes a keto diet') == 1 and SA_V4.count('Stubbs, et al, 2017') == 1
SB_V4 = SB.replace(
    'For the repair weeks (Weeks 3–7 of [the timeline]',
    'For the repair weeks (Weeks 3–7 of [the timeline]').replace(
    ') you switch to Strategy B, the "Resilience Mode": a keto diet with carbs under 20g/day, so your liver makes the '
    'ketones itself.',
    '), when you have those few days to spare, you switch to Strategy B, the "Resilience Mode", a real keto diet with '
    'carbs under 20g a day, so your liver makes the ketones itself.')
assert SB_V4 != SB and 'those few days to spare' in SB_V4
SECTION_V4 = '\n\n'.join([HEAD.lstrip('# ')] + [plain(x) for x in (ATP, SA_V4, SB_V4)])

# L8 (23d2a98e): the section with V4, one Human High window of 474. L9 (5d5d35b4): Strategy A V4 by itself, one High
# window of 180. L10 (93c56dcd): Strategy B V4 by itself, its new opening High, but two unchanged sentences below High,
# as in V3 by itself: the protein sentence Low 52 ("but you shouldn't: ..., which is why the rest has to be fat", a
# colon-explanation and a repeat of the sentence before it, R-cut-repeats) and the last line Medium 13 (a short line
# alone, way 18). They read High in the section and the whole article, but a paragraph doesn't pass by hiding in its
# section (his rule), so V5 fixes them: the repeat cut and "you shouldn't:" gone, the last line said as what you do.
SB_V5 = SB_V4.replace(
    'but you shouldn\'t: your body can only take so much of it, and past about a third of your calories, protein can make '
    'you sick ([Bilsborough & Mann, 2006]',
    'but your body can only take so much of it, and past about a third of your calories, protein can make you sick '
    '([Bilsborough & Mann, 2006]').replace('), which is why the rest has to be fat.', ').').replace(
    'After the repair weeks (Week 8+), it\'s low carb, with keto seasons.',
    'Once the repair weeks are over (Week 8+), you can ease off to low carb, with keto seasons.')
assert SB_V5.count('which is why the rest') == 0 and 'ease off to low carb' in SB_V5 and "you shouldn't" not in SB_V5
SECTION_V5 = '\n\n'.join([HEAD.lstrip('# ')] + [plain(x) for x in (ATP, SA_V4, SB_V5)])

# L11 (d6b8af7f): Strategy B V5 by itself read worse (AI 48%: the protein sentence, the keto flu line and the last line
# AI Low), though its section with Strategy A V4 is one High window of 467 (L12, 908afa56). Strategy B by itself has
# read below High in every version (V3 0a233a3e, V4 93c56dcd, V5), always on its unchanged middle and end. L13 checks
# the section with Strategy A V4 and Strategy B as it stands (the change he asked for is in Strategy A); L14 checks
# Strategy B as it stands by itself, to see what was there before this round.
SECTION_SA4_SB0 = '\n\n'.join([HEAD.lstrip('# ')] + [plain(x) for x in (ATP, SA_V4, SB)])
