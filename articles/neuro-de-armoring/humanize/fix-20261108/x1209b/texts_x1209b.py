"""Round x1209b (2026-12-09, his "continue until you need me" of 00:31 UTC): the whole article swept again in x1208e's
fourteen parts, now that it has changed (x1208h to x1209a), pinned to ARTICLE-BEFORE-X1209B.md (6d14f286). Each part
starts where x1208e's did (the first words of its first block, as the article now has them) and runs to the next part."""
import json
import pathlib
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402

A = (HERE / 'ARTICLE-BEFORE-X1209B.md').read_text(encoding='utf-8')
OLD = HERE.parent / 'x1208e' / 'checks-1208s' / 'texts'
# x1208e's part starts; the Shield heading as the article now has it.
RENAME = {'## Part 3: THE SHIELD (Flu-Proofing & Voltage Control)': '## Part 3: The Shield'}


def starts():
    out = []
    for k in ['s%02d' % i for i in range(1, 15)]:
        first = (OLD / (k + '.txt')).read_text(encoding='utf-8').split('\n\n')[0]
        out.append((k, RENAME.get(first, first)[:40]))
    return out


def parts():
    ps = A.split('\n\n')
    pl = [plain(p) for p in ps]
    idx = []
    for k, s in starts():
        hits = [i for i, p in enumerate(pl) if p.startswith(s)]
        assert hits, (k, s)
        idx.append((k, hits[0]))
    out = {}
    for n, (k, i) in enumerate(idx):
        j = idx[n + 1][1] if n + 1 < len(idx) else len(ps)
        out[k] = plain('\n\n'.join(ps[i:j]))
    return out


if __name__ == '__main__':
    for k, v in parts().items():
        print(k, len(v.split()), repr(v[:60]))


# --- The s02 work. s02 (ce069398, AI 26.1%): AI over his lion's mane paragraph (W-LMA-73A, his) and his agmatine intro
# (keep-as-is: "Agmatine, the \"voltage regulator\","). The part starts at the lion's mane paragraph, so it can't show a tie
# to what's before it; BOUND is a part across that boundary: from the Boring Love paragraph to the 5-HTP paragraph.
PS = A.split('\n\n')


def para(start):
    (p,) = [x for x in PS if x.startswith(start)]
    return p


LMA = para("I'm not advising lion's mane")
AGM = para('Agmatine, the "voltage regulator"')
LMA_T = LMA.replace("I'm not advising lion's mane or ashwagandha, even though",
                    "As for supplements, I'm not advising lion's mane or ashwagandha, even though")
AGM_END = "and opioid reward/tolerance."
AGM_T = AGM.replace(AGM_END, "and opioid reward/tolerance, and that's why it clashes with the drugs below.")
assert LMA_T != LMA and AGM_T != AGM


def bound(lma=None, agm=None):
    t = A
    if lma:
        t = t.replace(LMA, lma)
    if agm:
        t = t.replace(AGM, agm)
    ps = t.split('\n\n')
    i = [k for k, p in enumerate(ps) if p.startswith('My rule for now is to seek')][0]
    j = [k for k, p in enumerate(ps) if p.startswith('Uridine and 5-HTP are in this protocol')][0]
    return plain('\n\n'.join(ps[i:j]))


B_TEXTS = {'bNow': bound(), 'bT1': bound(LMA_T, AGM_T), 'bT2': bound(None, AGM_T)}
# checks-1209o: the boundary as it stands 14.9% (dc1880f0: AI Low 37 over his lion's mane first sentence, AI Medium 62 over
# "I wouldn't push through that signal ..."); both ties made it worse (ff8733f5 49.9%, 3faa8b75 49.6%).
# L2: his first sentence says first whom it is for (way 9: what decides whether it applies, before the findings).
LMA_S1 = ("I'm not advising lion's mane or ashwagandha, even though they're popular herbs for focus and stress, because some "
          "people report anhedonia (no joy or desire) and sexual dysfunction long after they stop taking them.")
LMA_S1_L2 = ("If you take lion's mane or ashwagandha for focus or stress, or you're thinking about it, I'm not advising either herb "
             "here, because some people report anhedonia (no joy or desire) and sexual dysfunction long after they stop taking them.")
assert LMA.count(LMA_S1) == 1
B_TEXTS2 = {'bL2': bound(LMA.replace(LMA_S1, LMA_S1_L2))}
# checks-1209p: bL2 Human 0% AI (3b48d1c3): High 131, Medium 18, High 393 (social intuition through his agmatine
# warnings), Low 38 ("I wouldn't push through that signal ..."), Medium 24 ("Also stop if ..."). The sweep's s02 cut with L2:
def s02(lma=None):
    t = A.replace(LMA, lma) if lma else A
    ps = t.split('\n\n')
    i = [k for k, p in enumerate(ps) if p.startswith("I'm not advising") or p.startswith("If you take lion's mane")][0]
    j = [k for k, p in enumerate(ps) if p.startswith('## Psychology is the Software')][0]
    return plain('\n\n'.join(ps[i:j]))


assert s02() == parts()['s02']
S02_TEXTS = {'s02L2': s02(LMA.replace(LMA_S1, LMA_S1_L2))}
