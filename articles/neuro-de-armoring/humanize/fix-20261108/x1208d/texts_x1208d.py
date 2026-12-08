"""Texts of round x1208d (2026-12-08, after his answer to card 93 of 13:11 UTC), pinned to ARTICLE-BEFORE-X1208D.md."""
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402,F401

A = (pathlib.Path(__file__).resolve().parent / 'ARTICLE-BEFORE-X1208D.md').read_text(encoding='utf-8')


def para(start):
    (p,) = [x for x in A.split('\n\n') if x.startswith(start)]
    return p


SOURCE_OLD = para('The Source: Food. Without a prescription')
# his, card W-SHIELD-SOURCE (his check 5e9622f0, with The Target before it: Human High in one window)
SOURCE_HIS = ('The Source: Food is the safest way to get it, because pure potassium chloride when undiluted can damage the '
              'small intestine, and too much of it at once, even diluted, can cause heart problems.')

RED = 'https://ibogaqueen.substack.com/i/181671197/a-the-metabolic-red-line'
DS_OLD = para('Advanced tactic: The D-Serine Memory Re-consolidator')
# AI tells in it: a label and a coined name standing as the first sentence ("Advanced tactic: The D-Serine Memory
# Re-consolidator, for ..."); a "While X, Y" contrast; a dose in parentheses mid-clause; two "which" clauses chained; the
# jargon "affective tone" for how a memory feels.
DS1 = ('D-serine is an advanced step, for a planned session once you can stay under [the red line](%s) through one, '
       'whatever week you\'re in. It can help the benefits of a therapy like EMDR stick, since those therapies try to '
       'change how a memory feels, and D-serine acts as a "memory (re)consolidator." L-serine is different, it gives your '
       'brain the building blocks for myelin. People take 700–1400mg of D-serine before a de-armoring session, on an '
       'empty stomach, so no meal, though the PQQ and ketones are fine.') % RED
DS2 = ('D-serine is an advanced step. It\'s for a planned session, once you can stay under [the red line](%s) through '
       'one, whatever week you\'re in. Therapies like EMDR try to change how a memory feels, and D-serine can help that '
       'change stick, as a "memory (re)consolidator." L-serine does something else: it gives your brain the building '
       'blocks for myelin. People take 700–1400mg of D-serine on an empty stomach before a de-armoring session. That '
       'means no meal, but the PQQ and ketones are fine.') % RED

W37_TITLE = para('Weeks 3–7: The Void (Depression Phase)')
STATE_OLD = para('State: The anxiety mostly stops')
W37_NEXT = para('So you can tell what each new thing does')
# AI tells: a "State:" label; "gray/boring" with a slash.
STATE1 = 'The anxiety mostly stops in these weeks, but the world can turn gray and boring.'
STATE2 = 'By now the anxiety has mostly stopped, but the world may start to feel gray and boring.'

# kDS1 read AI 42% (d93d1a3c): Human Low over the opening, AI Low over the L-serine aside and over the dose sentence.
# The section already has a line for L-serine ("Use L-Serine for daily maintenance ...") and a paragraph with the steps
# ("Take PQQ & Ketones first, the D-serine about 45 minutes later ..."); the aside and the dose were a rule before the
# thing it's about. v3 moves each to the line about it: the myelin reason to the L-serine line, the dose and the empty
# stomach into the step where the reader takes it.
DS_HEAD = '### D-Serine Sessions'
DS_IDEA = para('The idea is that D-serine facilitates')
LS_OLD = para('Use L-Serine for daily maintenance')
DU_OLD = para('Use D-Serine for planned sessions')
DS_WARN = para('Warning: High doses of D-Serine')
DS3 = ('D-serine is an advanced step, for a planned session once you can stay under [the red line](%s) through one, '
       'whatever week you\'re in. Therapies like EMDR try to change how a memory feels, and taking D-serine before the '
       'session can help that change stick, which is why it gets called a "memory (re)consolidator."') % RED
LS3 = 'Use L-Serine for daily maintenance and background hardware support, since it gives your brain the building blocks for myelin.'
DU3 = DU_OLD.replace('Take PQQ & Ketones first, the D-serine about 45 minutes later, and start',
                     'Take PQQ & Ketones first, then 700–1400mg of D-serine about 45 minutes later, on an empty stomach '
                     'apart from those, and start')
assert DU3 != DU_OLD
DS_SECTION_OLD = '\n\n'.join([DS_OLD, DS_IDEA, LS_OLD, DU_OLD])
DS_SECTION3 = '\n\n'.join([DS3, DS_IDEA, LS3, DU3])

# kDS3a (the opening v3 alone) read AI 96% (6ccd702f), though High inside the section; it still says again the use
# line's "for planned sessions" (way 57). v4: the planned-session condition and "advanced" go into the use line; the
# opening keeps what it alone says, the EMDR point.
DS4 = ('Therapies like EMDR try to change how a memory feels, and taking D-serine before a de-armoring session can help '
       'that change stick, which is why it gets called a "memory (re)consolidator."')
DU4 = DU3.replace('Use D-Serine for planned sessions where you need to "force" memory reconsolidation.',
                  'D-Serine is the advanced step. Use it for planned sessions where you need to "force" memory '
                  'reconsolidation, once you can stay under [the red line](%s) through one, whatever week you\'re in.' % RED)
assert DU4 != DU3
DS_SECTION4 = '\n\n'.join([DS4, DS_IDEA, LS3, DU4])

# kDS4 (c4d57348): High except Medium over the L-serine line with "D-Serine is the advanced step." and over "Best price
# from LifeLab."; kDU4 (bc9a7920): Medium over "D-Serine is the advanced step." only. "Advanced" is the label; what it
# means is the condition the line already gives (once you can stay under the red line through one), so v5 drops it.
DU5 = DU3.replace('Use D-Serine for planned sessions where you need to "force" memory reconsolidation.',
                  'Use D-Serine for planned sessions where you need to "force" memory reconsolidation, once you can stay '
                  'under [the red line](%s) through one, whatever week you\'re in.' % RED)
assert DU5 != DU3
DS_SECTION5 = '\n\n'.join([DS4, DS_IDEA, LS3, DU5])

# kDU5 (7745e6fe) High; kDP1 (95b7ccd7): the opening v4 Low before his idea paragraph. The opening's one point left,
# EMDR, goes into the use line, which now opens the section, so his "The idea is that ..." follows what it explains.
DU6 = DU5.replace("whatever week you're in.", "whatever week you're in. It can help the changes from EMDR or a similar "
                  "therapy last.", 1)
assert DU6 != DU5
DS_SECTION6 = '\n\n'.join([DU6, DS_IDEA, LS3])
