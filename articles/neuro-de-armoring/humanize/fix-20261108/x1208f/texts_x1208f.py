"""Texts of round x1208f (2026-12-08, after his answer to question 94: every ~850-word part High), pinned to
ARTICLE-BEFORE-X1208F.md. The Shield (part 10 of the x1208e read, AI 25%, b8a34e6e): my lines in it, rewritten."""
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402,F401

A = (pathlib.Path(__file__).resolve().parent / 'ARTICLE-BEFORE-X1208F.md').read_text(encoding='utf-8')
PARAS = A.split('\n\n')


def para(start):
    (p,) = [x for x in PARAS if x.startswith(start)]
    return p


def run(start, end_start):
    i = [k for k, p in enumerate(PARAS) if p.startswith(start)][0]
    j = [k for k, p in enumerate(PARAS) if p.startswith(end_start) and k >= i][0]
    return PARAS[i:j + 1]


NIH = '[NIH, 2022](https://ods.od.nih.gov/factsheets/Potassium-HealthProfessional/)'
CRUZ = '[Cruz, et al, 2001](https://pubmed.ncbi.nlm.nih.gov/11168953/)'
KETO = '[***Keto Adaptation Guide***](http://ketoflu.u-dont-exist.com/)'
SEDLAK = '[Sedlak, et al, 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5981770/)'
LIU = '[Liu, et al, 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC3997618/)'

# In the 872-word read (b8a34e6e): The Target Medium, Low, then AI Low over "You'll need more than that ..."; the Menu's
# label list AI Medium and Low; the Strategy B line AI Low and Medium; the Function paragraph AI Medium and Low.
TARGET_OLD = para('The Target: Aim for 4,700mg')
MENU_OLD = run('The Menu (The "Shield" Foods):', 'Coconut Water:')
STRATB_OLD = para("If you're in Resilience Mode, on Strategy B")
FUNC_OLD = para('Function: In a Glutamate Storm')

# The Target: the reason for more (losses) put with the reader it's for, first; the label line kept (his pattern).
TARGET1 = ('The Target: Aim for 4,700mg of potassium a day, or more if you\'re losing it, as with diarrhea, a water pill '
           'that flushes it out, or an inherited condition that makes your kidneys pass too much of it (%s; %s). 4,700mg '
           'is the older official recommendation, higher than the Adequate Intake above but still far less than Stone '
           'Age diets had, and US food labels still use it for their Daily Value, so a label\'s "%% DV" for potassium is '
           'how much of the 4,700mg that food gives you.') % (NIH, CRUZ)
# The Menu: a label list said as what it tells the reader, which foods have the most, in plain sentences.
MENU1 = ('The Menu: Beet greens have the most, about 1,300mg in a cup of them cooked. A salmon filet has about 1,000mg, '
         'and a potato baked with its skin about 925mg. An avocado has 700-900mg, and a cup of coconut water about 600mg.')
# Strategy B: what "work differently" means for the reader (the diet drains salt, as Part 2 says), then where to read more.
STRATB1 = ('If you\'re in Resilience Mode, on Strategy B (the keto diet), it goes the other way: the diet drains your salt, '
           'so you\'ll need to add some, and my %s says how much, and what to do about the other electrolytes.') % KETO
# Function: the label cut; what sulforaphane does to the extra glutamate said first and once.
FUNC1 = ('Sulforaphane raises glutathione, an antioxidant your brain makes partly out of glutamate, so making more of it '
         'uses up some of the extra glutamate in a storm and clears the oxidative stress that comes with it. A week of '
         'broccoli sprout extract was enough to raise people\'s glutathione, in their blood and in parts of their brains '
         '(%s). It may also help your cells break down worn-out proteins, which is the repair the keto weeks of Strategy '
         'B are for, since it boosted both of the systems that do that, the proteasome and autophagy, in mice (%s).') % (SEDLAK, LIU)

PART_START = '## Part 3: THE SHIELD'
PART_END = 'Agmatine Sulfate (Optional Trial)'

# tShield1 (dc59a024): the Target, the Source, the Menu and the Strategy now sit in one High window (403 words); the
# Strategy B line read AI Low (the "it goes the other way:" colon set-up); the Function paragraph Low.
STRATEGY = para('The Strategy: Eat 2 medium potatoes')
STRATB2 = ('If you\'re in Resilience Mode, on Strategy B (the keto diet), you\'ll actually need to add salt, since the '
           'diet drains it, and my %s says how much, along with what to do about the other electrolytes.') % KETO
