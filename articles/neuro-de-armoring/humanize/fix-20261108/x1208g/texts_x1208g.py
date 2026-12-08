"""Texts of round x1208g (2026-12-08, after his "continue" of 14:59 UTC), pinned to ARTICLE-BEFORE-X1208G.md (db53f64b).
The Shield (part 10 of the x1208e read; the part read AI 24% in x1208f, dc59a024): my sulforaphane paragraph first."""
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402,F401

A = (pathlib.Path(__file__).resolve().parent / 'ARTICLE-BEFORE-X1208G.md').read_text(encoding='utf-8')
PARAS = A.split('\n\n')


def para(start):
    (p,) = [x for x in PARAS if x.startswith(start)]
    return p


def run(start, end_start):
    i = [k for k, p in enumerate(PARAS) if p.startswith(start)][0]
    j = [k for k, p in enumerate(PARAS) if p.startswith(end_start) and k >= i][0]
    return PARAS[i:j + 1]


SEDLAK = '[Sedlak, et al, 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5981770/)'
LIU = '[Liu, et al, 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC3997618/)'

FUNC_OLD = para('Function: In a Glutamate Storm')
NAC = para('NAC (N-acetylcysteine) helps glutamate storms')
SPROUTS = para('Broccoli sprouts are the easy way')
AGM = para('Agmatine Sulfate (Optional Trial)')

# x1208f's try (fe4f0017, AI 75% alone): the label cut, but the effect folded into a "so" clause (AI Low), the study
# sentence with no tie (Human Low), and the proteasome sentence joined with a ", since" tail (AI High).
# FUNC2, read for the reader first (his ways 39, 47, 49, 58): what it does for the storm first, then how, each in its own
# sentence; the hidden link said (the brain spends glutamate to make glutathione); the human study said as what we know
# (his DMSO frame), "small" because it was a pilot (its title: "A Clinical Pilot Study"); the repair line as it stood,
# in two sentences, the mouse study after the claim (lint O83: a sentence opening on "In mice,"); the blood-and-brain
# list said as one place phrase (lint B4: packed).
FUNC2 = ('Sulforaphane may help in a glutamate storm by raising glutathione, an antioxidant your brain makes partly out of '
         'glutamate. Your brain uses up some of the extra glutamate to make that glutathione, and the glutathione then '
         'helps clear out the oxidative stress the storm causes. We know from a small study that a week of broccoli sprout '
         'extract was enough to raise the glutathione in people\'s blood and in parts of their brains (%s). Sulforaphane '
         'may also help your cells break down their worn-out proteins, which is the repair the keto weeks of Strategy B '
         'are for. It boosted both of the systems cells use for that cleanup, the proteasome and autophagy, in mice '
         '(%s).') % (SEDLAK, LIU)

# tFunc2 (6278463d, AI 75%): the same three windows as fe4f0017. Both AI windows carry a noun-phrase gloss in apposition
# ("glutathione, an antioxidant ...", "both of the systems ..., the proteasome and autophagy") and a model's tie ("which
# is the repair the keto weeks ... are for"); the study said as what we know read Human Low both times.
# FUNC3: the point first ("In a glutamate storm, ... may help use up some of the extra glutamate"), the gloss said as the
# reason with one "because" (way 60), the antioxidant its own sentence with what it does to the storm; the tie in his
# words for the protocol ("the repair we're going for", as his "that we've been trying to reduce with this protocol"),
# the mouse study as the reason with "because", and what the two systems do said in a clause, not an appositive.
FUNC3 = ('In a glutamate storm, sulforaphane may help use up some of the extra glutamate, because it raises your '
         'glutathione, which your brain makes partly out of glutamate. Glutathione is also an antioxidant, so it clears '
         'out some of the oxidative stress that all that glutamate causes. We know from a small study that a week of '
         'broccoli sprout extract was enough to raise the glutathione in people\'s blood and in parts of their brains '
         '(%s). Sulforaphane may also help with the repair we\'re going for in the keto weeks of Strategy B, because in '
         'mice it boosted both the proteasome and autophagy, which are how your cells break down their worn-out proteins '
         '(%s).') % (SEDLAK, LIU)

PART_START = '## Part 3: THE SHIELD'
PART_END = 'Agmatine Sulfate (Optional Trial)'


def part(func):
    """The Shield part as x1208e cut it (from its heading to the agmatine dose paragraph), with FUNC_OLD swapped."""
    ps = run(PART_START, PART_END)
    return plain('\n\n'.join(ps).replace(FUNC_OLD, func))

# The part with the heading cards (tShield3, 7493bf8b): AI 10%: the opening AI High 89 (headings, my salt line, his
# Science opening; the same 89 words read Human High by themselves, mpL), his corticosteroid sentence Medium 31, his
# agmatine dose sentence Low 44; everything between (675 words) Human High.
HEADINGS = {'## Part 3: THE SHIELD (Flu-Proofing & Voltage Control)': '## Part 3: The Shield (Flu-Proofing & Voltage Control)',
            '### 1. Electrolytes (Choose Your Path)': '### Electrolytes (Choose Your Path)',
            '### 2. The Glutamate Shield (Anxiety):': '### The Glutamate Shield'}
SALT_OLD = para("If you're in Crisis Mode, on Strategy A")
# My salt line: the colon that pointed at a "Potassium:" label the post had (now "The Science:" follows it) and the coach
# phrase "you'll want to" (lint E41) off; the instruction said plainly, with where the salt would go.
SALT2 = ("If you're in Crisis Mode, on Strategy A (BHB salts and a low-sugar diet), don't add any extra salt to your food, "
         "but eat more potassium.")
SCI = para('The Science: When you')
CORT_OLD = ('Potassium can even ease the mood and behavior problems brought on by corticosteroid drugs, which act like the '
            'stress hormone cortisol that we\'ve been trying to reduce with this protocol.')
# For his card: the sentence Medium in both part reads; its three clauses nested one in the next (problems brought on by
# drugs, which act like the hormone, that we've been trying ...). His tie to the protocol kept word for word.
CORT2 = ('Potassium can even ease the mood and behavior problems that come with corticosteroid drugs. Those drugs act like '
         'the stress hormone cortisol that we\'ve been trying to reduce with this protocol.')
DOSE_OLD = ('Start with 250–500mg in the morning or early afternoon for 3 days, and if it clearly cools that hot, reactive '
            'feeling down, you can get more benefit by going up to 500mg once or twice a day, but don\'t go above that.')
# For his card: the dose as an order and a permission (his way 58: "People generally don't take more than ..."); said as
# his own advice, the way his zinc and L-serine lines say theirs ("I'd use", "I'd do"). Every number and the cap kept.
DOSE2 = ('I\'d start with 250–500mg in the morning or early afternoon for 3 days, and if it clearly cools that hot, '
         'reactive feeling down, 500mg once or twice a day can do more, but I wouldn\'t go above that.')


def part2(func=None, salt=None, cort=None, dose=None):
    t = part(func or FUNC3)
    for a, b in HEADINGS.items():
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    for old, new in ((plain(SALT_OLD), salt), (CORT_OLD, cort), (DOSE_OLD, dose)):
        if new:
            assert t.count(old) == 1, old[:40]
            t = t.replace(old, plain(new))
    return t
