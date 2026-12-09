"""Round x1209m (2026-12-09, his "yes to both" of 20:35 UTC, joel-20261209-2035-message.txt), pinned to
ARTICLE-BEFORE-X1209M.md (18323259, the article as it went into his post at 20:15 UTC).

His observation (joel-20261209-1925-message.txt): "everyone i know pretty much has the same reaction with keto diet where
they feel they think much clearer, but in a less generous way. you start calling people out on their bs on keto. i think
sugar/carbs are a bit like opiates in that way." Into Strategy B, after the keto flu line, as what the reader can expect
once through it, in his words fitted to the paragraph; "they take the edge off" says what "in that way" points to.
"""
import pathlib
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402,F401

A = (HERE / 'ARTICLE-BEFORE-X1209M.md').read_text(encoding='utf-8')
PS = A.split('\n\n')


def para(start):
    (p,) = [x for x in PS if x.startswith(start)]
    return p


SB = para('For the repair weeks (Weeks 3')
ATP = para('If your cortisol is normal or low')
SA = para('You can get those ketones two ways')
ANCHOR = 'After the repair weeks (Week 8+), it\'s low carb, with keto seasons.'
assert SB.endswith(ANCHOR)
ADD = ('Once you\'re through it, you\'ll probably have the same reaction pretty much everyone I know has had on keto: you '
       'feel you think much clearer, but in a less generous way, and you start calling people out on their BS. I think '
       'sugar and carbs are a bit like opiates in that way: they take the edge off. ')
SB_NEW = SB[:-len(ANCHOR)] + ADD + ANCHOR
HEAD = 'Fixing ATP Signaling if Cortisol Isn\'t High'
SECTION = '\n\n'.join([HEAD] + [plain(x) for x in (ATP, SA, SB_NEW)])


def article_after():
    assert A.count(SB) == 1
    return A.replace(SB, SB_NEW)
