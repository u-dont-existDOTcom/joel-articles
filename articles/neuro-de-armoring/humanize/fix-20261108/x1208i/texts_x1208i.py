"""Texts of round x1208i (2026-12-08, after his "logged in" of 22:15 UTC), pinned to ARTICLE-BEFORE-X1208I.md (92a3a3e9).
The Shield part read AI 10% with his answers in (3e4ac631): AI Low over its opening (the headings, my salt line, his
Science's first paragraph) and Medium over his first corticosteroid sentence; the rest one Human High window of 762 words."""
import pathlib
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402,F401

A = (HERE / 'ARTICLE-BEFORE-X1208I.md').read_text(encoding='utf-8')
PARAS = A.split('\n\n')


def para(start):
    (p,) = [x for x in PARAS if x.startswith(start)]
    return p


SALT_OLD = para("If you're in Crisis Mode, on Strategy A")
SCI1 = para('The Science: When you')
# My salt line said "eat more potassium" and his Science paragraph right after it says it again with the reason (the BHB
# salts bring their own sodium, so balance it with potassium); it also named Strategy A twice in two lines. Cut to what
# only it says: no extra salt, for the reader on Strategy A, with where the salt would go.
SALT7 = ("If you're in Crisis Mode, on Strategy A (BHB salts and a low-sugar diet), don't add any extra salt to your food.")

PART_START = '## Part 3: The Shield'
PART_END = 'Agmatine Sulfate (Optional Trial)'


def part(salt=None):
    t = A.replace(SALT_OLD, salt) if salt else A
    ps = t.split('\n\n')
    i = [k for k, p in enumerate(ps) if p.startswith(PART_START)][0]
    j = [k for k, p in enumerate(ps) if p.startswith(PART_END) and k >= i][0]
    return plain('\n\n'.join(ps[i:j + 1]))
