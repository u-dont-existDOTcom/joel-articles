"""Texts of round x1209c (2026-12-09, after his answer of 01:45 UTC to card W-LMA-WHO: revised, with his own version, his
check dd1c6965 Human High 85), pinned to ARTICLE-BEFORE-X1209C.md (6d14f286)."""
import pathlib
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402,F401

A = (HERE / 'ARTICLE-BEFORE-X1209C.md').read_text(encoding='utf-8')
LMA_OLD = ("I'm not advising lion's mane or ashwagandha, even though they're popular herbs for focus and stress, because some "
           "people report anhedonia (no joy or desire) and sexual dysfunction long after they stop taking them.")
# His version's first sentence (his check dd1c6965); his second sentence is unchanged.
LMA_HIS = ("If you take lion's mane or ashwagandha for focus or stress, or you're thinking about it, I need to pass along a "
           "warning, because some people report anhedonia (no joy or desire) and sexual dysfunction long after they stop "
           "taking them.")
# My L2 (card W-LMA-WHO), whose main clause didn't answer its condition.
LMA_L2 = ("If you take lion's mane or ashwagandha for focus or stress, or you're thinking about it, I'm not advising either herb "
          "here, because some people report anhedonia (no joy or desire) and sexual dysfunction long after they stop taking them.")
assert A.count(LMA_OLD) == 1


def article_after():
    return A.replace(LMA_OLD, LMA_HIS)


def bound(t):
    ps = t.split('\n\n')
    i = [k for k, p in enumerate(ps) if p.startswith('My rule for now is to seek')][0]
    j = [k for k, p in enumerate(ps) if p.startswith('Uridine and 5-HTP are in this protocol')][0]
    return plain('\n\n'.join(ps[i:j]))
