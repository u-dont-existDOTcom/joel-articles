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
