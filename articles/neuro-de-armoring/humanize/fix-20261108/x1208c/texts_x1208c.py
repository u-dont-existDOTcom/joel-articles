"""His answer of 2026-12-08 12:10 UTC to card 92 (W-SHIELD-SN), as it goes into the Glutamate Shield: his two paragraphs
exactly as he sent them (Pangram 2e9d03bc, Human High in one window), the double space in "than  1.8" made one, and in
his order, NAC first and then the sprouts, so the Function paragraph about sulforaphane follows the sprouts line it is
about.
"""
import pathlib, re

A = (pathlib.Path(__file__).resolve().parent / 'ARTICLE-BEFORE-X1208C.md').read_text(encoding='utf-8')  # pinned before the apply


def para(start):
    (p,) = [x for x in A.split('\n\n') if x.startswith(start)]
    return p


def plain(md):
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', md)
    return re.sub(r'(?<!\w)\*([^*]+)\*(?!\w)', r'\1', t)


SULF_OLD = para('Sulforaphane from 1 cup of broccoli sprouts')
FUNC = para('Function: In a Glutamate Storm')
NAC_OLD = para('NAC: 1.8–2.4g (divided doses)')
OLD = '\n\n'.join([SULF_OLD, FUNC, NAC_OLD])
NAC = ('NAC (N-acetylcysteine) helps glutamate storms by turning down how much glutamate your neurons release. People '
       'generally don\'t take more than 1.8–2.4g NAC per day, split up into a few doses.')
SPROUTS = ('Broccoli sprouts are the easy way to get sulforaphane. You can get enough of that by eating about a cup of the '
           'sprouts per day.')
NEW = '\n\n'.join([NAC, SPROUTS, FUNC])
HIS = ("NAC (N-acetylcysteine) helps glutamate storms by turning down how much glutamate your neurons release. People "
       "generally don't take more than  1.8–2.4g NAC per day, split up into a few doses.\n\nBroccoli sprouts are the easy "
       "way to get sulforaphane. You can get enough of that by eating about a cup of the sprouts per day.")

# ---- the two near misses of x1208b, one more edit each (edit only, from the near miss)
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'x1208b'))
import texts_x1208b as B  # noqa: E402
SA_NOW = B.SA_OLD
SCI = B.SCI
SA3 = ('If you\'re in Crisis Mode, on Strategy A (BHB salts and a low-sugar diet), you won\'t need any extra salt, but '
       'you\'ll want to eat more potassium:')
TARGET = B.TARGET
SOURCE_NOW = B.SOURCE_OLD
SOURCE4 = ('The Source: Food is the way to get it. Without a prescription, potassium pills in the US only go up to 99mg, '
           'about 2% of the target, because the FDA has tied larger doses of potassium chloride to injuries of the small '
           'bowel.')

# ---- after the compare read read-1208i: F1.3 (severity 3) found "you won't need any extra salt" softer than his "DO NOT
# load extra salt (Risk of High Blood Pressure)"; the reason (BP) is in the Science line right after, so the fix is the
# verb only.
SA4 = SA3.replace("you won't need any extra salt", "you shouldn't add any extra salt")
# jSalt3 (SA4 with the Science line, plain) read Human, but in four windows, two Medium, both in his Science lines
# (f2421f65); SA3 had read High in one window (bd6e95ed). Plain "don't":
SA5 = SA3.replace("you won't need any extra salt", "don't add any extra salt")
