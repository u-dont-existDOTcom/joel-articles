"""Texts of round x1209g (2026-12-09, after his "i have pangram credits" of 13:47 UTC), pinned to
ARTICLE-BEFORE-X1209G.md (bef7b66c, x1209f's move in). The four windows below High in my own text from x1209b's sweep,
each read for the reader first (his way: fix it until it reads right, then check) and checked across its boundary
(lesson neuro-2026-12-09c), as it stands and fixed:

  LAG  s05's end: the Lagging System heading and Problem (Human Low 43 at the part's end, 67ddf375)
  COL  s06: the Color-Path lines (Low 35, Medium 37, Low 18, 02619ced)
  STR  s09: the Calabrese line and the two-strategies line (Medium 48, Low 33, 02c5ef19)
  DSR  s12: the D-Serine EMDR line and "Best price from LifeLab." (Medium 16, cb5225e9)
"""
import pathlib
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402

A = (HERE / 'ARTICLE-BEFORE-X1209G.md').read_text(encoding='utf-8')
PS = A.split('\n\n')


def para(start):
    (p,) = [x for x in PS if x.startswith(start)]
    return p


def cut(first, last, t=None):
    """Blocks from the one starting `first` to the one starting `last`, inclusive, from article text t."""
    q = (t or A).split('\n\n')
    i = [n for n, x in enumerate(q) if x.startswith(first)][0]
    j = [n for n, x in enumerate(q) if x.startswith(last)][0]
    return '\n\n'.join(q[i:j + 1])


def swap(t, old, new):
    assert t.count(old) == 1, old[:60]
    return t.replace(old, new)


# --- LAG. My Problem paragraph opened on a short line ("Part of "Brain Fog" may be a fuel problem.", way 18) and never
# said what "Lagging" is to the reader (way 13): what they feel comes first now, then the study.
LAG_OLD = para('The Problem: Part of "Brain Fog" may be a fuel problem.')
LAG_NEW = swap(LAG_OLD, 'The Problem: Part of "Brain Fog" may be a fuel problem. In brain scans',
               'The Problem: When your thinking feels slow and foggy, like a computer that\'s lagging, part of the '
               'trouble may be that your brain is short on fuel. In brain scans')

# --- COL. Way 36 (a caveat tacked on: "It hasn't been tested the way Tetris has, but it's built on the same idea,
# because ..."), a "because" that doesn't give the reason for what it follows, "Tetris needs a phone or an app" (the
# point is the reader won't have it when a flashback hits). How to play: instructions with no why (way 62); "Do this for
# 10-20 minutes, which is what "jams" ..." (the minutes don't jam; the section already says what jamming is, way 66).
# Facts added, each checked at its source: James 2015's Tetris players played 12 minutes (psychologicalscience.org's
# release: "12 minutes of playing Tetris"; the MRC CBU blog, the same); the red-line reason is the article's own (its
# introduction: "a racing heart means your reasoning brain is offline").
COL1_OLD = para('Tetris needs a phone or an app')
COL1_NEW = ('You won\'t always have Tetris on hand when a flashback hits, so here\'s a game that needs nothing but the '
            'room you\'re in: "Color-Path Connect." It\'s an untested cousin of Tetris: it has you map the '
            'room in 3D in your head, which ties up the same visual working memory your brain needs to "save" a '
            'traumatic memory again. Counting and word games are tempting since you can do them anywhere too, but skip '
            'those, because in the lab a verbal quiz game after a trauma film led to more flashbacks '
            '([Holmes, et al, 2010](https://pubmed.ncbi.nlm.nih.gov/21085661/)).')
assert COL1_OLD.endswith('([Holmes, et al, 2010](https://pubmed.ncbi.nlm.nih.gov/21085661/)).')
COL2_OLD = para('How to play:')
COL2_NEW = ('How to play: Start once your heart rate is back down after the trigger '
            '([Scenario A](https://ibogaqueen.substack.com/i/181671197/scenario-a-the-glutamate-storm)\'s Step 1), since '
            'the game needs the thinking part of your brain, and a racing heart takes that offline. Pick a color, say '
            'blue, find every blue thing in the room, and draw a line between them in your head, from left to right. '
            'Once you\'ve got them all, make it harder: imagine the whole set rotating, or picture each one changing '
            'shape ("That blue chair is now a blue cube"), the way Tetris has you turn its blocks around. Keep it up for '
            '10–20 minutes (in the lab, people played Tetris for 12).')

# --- STR. "That's only three people, but it's part of much broader research." (a caveat and a vague reassurance, ways
# 36 and 4; the broader research is unnamed). The article's own PTSD case reports (the "Hardened" Circuit section:
# Bellamy & Laurent 2025, Laurent 2026, "nearly or fully free of symptoms after months on the diet") say the same at the
# same strength, so the line points there. The strategies paragraph opened on salt before saying what the strategies
# are (way 9); the Shield's Electrolytes section says how each handles salt (way 66), so here it's a pointer.
STR1_OLD = para('If your cortisol is normal or low')
STR1_NEW = swap(STR1_OLD,
                'In [Calabrese, et al (2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11182043/), three adults on a '
                'ketogenic diet all went into full remission of depression and anxiety within a few months. That\'s only '
                'three people, but it\'s part of much broader research.',
                'In a [case series](https://pmc.ncbi.nlm.nih.gov/articles/PMC11182043/) (Calabrese, et al, 2024), three '
                'adults on a ketogenic diet all went into full remission of depression and anxiety within a few months, '
                'much like the women in the PTSD case reports in [the "Hardened" Circuit section]'
                '(https://ibogaqueen.substack.com/i/181671197/the-hardened-circuit-dynorphin-and-deltafosb).')
STR2_OLD = para('There are two ketone strategies')
STR2_NEW = swap(STR2_OLD,
                'There are two ketone strategies, and the one you use decides how you handle salt, since Strategy A\'s '
                'BHB (beta-hydroxybutyrate) salts bring their own sodium, while Strategy B\'s keto diet drains it. '
                'Strategy A, the "Crisis Mode", is for when you\'re in a crisis and need the fog to lift fast: you drink '
                'the BHB salts and keep eating a standard low-sugar diet.',
                'You can get those ketones two ways, and they\'re opposites when it comes to salt (see '
                '[Electrolytes](https://ibogaqueen.substack.com/i/181671197/electrolytes) in the Shield). Strategy A, '
                'the "Crisis Mode", is for when you\'re in a crisis and need the fog to lift fast: you drink BHB '
                '(beta-hydroxybutyrate) salts, which bring their own sodium, and keep eating a standard low-sugar diet.')

# --- DSR. "It can help the changes from EMDR or a similar therapy last. Best price from LifeLab." Two short lines
# between longer ones (way 18), the EMDR reason away from the use it explains. His "Best price from LifeLab" link keeps
# its words, in brackets after the D-serine it's for.
DSR_OLD = para('Use D-Serine for planned sessions')
DSR_NEW = ('Use D-Serine for planned sessions where you need to "force" memory reconsolidation, like EMDR or a similar '
           'therapy, because D-serine can help the changes from the session last. Start once you can stay under '
           '[the red line](https://ibogaqueen.substack.com/i/181671197/the-metabolic-red-line) through a session, '
           'whatever week you\'re in. Take PQQ & Ketones first, then 700–1400mg of D-serine '
           '([Best price from LifeLab](https://www.lifelabsupplements.com/d-serine)) about 45 minutes later, on an empty '
           'stomach apart from those, and start the session about 45 minutes after that, so that your brain is fueled '
           'when the D-serine starts working.')

FIXES = {'LAG': [(LAG_OLD, LAG_NEW)], 'COL': [(COL1_OLD, COL1_NEW), (COL2_OLD, COL2_NEW)],
         'STR': [(STR1_OLD, STR1_NEW), (STR2_OLD, STR2_NEW)], 'DSR': [(DSR_OLD, DSR_NEW)]}
CUTS = {'LAG': ('The Fix (The Unlock):', 'The Fix: If your brain is burning less sugar'),
        'COL': ('#### The "Save Button"', 'Before ketones and before D-Serine'),
        'STR': ('Avoid mixing 5-HTP', 'For the repair weeks'),
        'DSR': ('Step 3: If the showers', 'Use L-Serine for daily maintenance')}


def fixed(keys, t=None):
    t = t or A
    for k in keys:
        for old, new in FIXES[k]:
            t = swap(t, old, new)
    return t


def check(k, fix):
    t = fixed([k]) if fix else A
    return plain(cut(*CUTS[k], t))


if __name__ == '__main__':
    for k in CUTS:
        for f in (0, 1):
            x = check(k, f)
            print(k, f, len(x.split()))
