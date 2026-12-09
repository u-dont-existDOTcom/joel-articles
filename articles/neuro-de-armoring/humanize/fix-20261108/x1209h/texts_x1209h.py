"""Round x1209h (2026-12-09, after his message of 15:14 UTC: "i fixed the UMP section" and "continue"), pinned to
ARTICLE-BEFORE-X1209H.md (b9187109). His two UMP paragraphs from his check 63141ff3 (one Human High window of 830 words),
saved in fix-20261108/joel-20261209-1514-message.txt; the one obvious typo ("get  racing", two spaces) made one space
(his rule: obvious corrections just go in)."""
import pathlib
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402,F401

A = (HERE / 'ARTICLE-BEFORE-X1209H.md').read_text(encoding='utf-8')
PS = A.split('\n\n')


def para(start):
    (p,) = [x for x in PS if x.startswith(start)]
    return p


SE_OLD = para('Side effects / stop signs: In practice')
REM_OLD = para('Vivid dreams and increased sensitivity to psychedelics')
SE_HIS = ("Common side effects vs stop signs: If UMP leaves you with a headache or brain fog, that indicates choline "
          "depletion. And choline depletion with UMP is reported in forums fairly often, even though it isn't shown in the "
          "studies I've seen, but the likely reason why UMP would deplete choline is that UMP speeds up neuronal and "
          "synaptic membrane synthesis, which are both processes that use up choline fast. Stop taking UMP if you get "
          "racing thoughts or jitteriness (which can lead to insomnia), irritability, emotional flatness, nausea, stomach "
          "cramps, or loose stools.")
REM_HIS = ("Remember that UMP *should* produce more vivid dreams and increased sensitivity to psychedelics if it's working. "
           "That means you should not take the old high doses of your psychedelic at first, as it might hit you way harder "
           "than you expected.")


def article_after():
    return A.replace(SE_OLD, SE_HIS).replace(REM_OLD, REM_HIS)


assert A.count(SE_OLD) == 1 and A.count(REM_OLD) == 1
_his = (HERE.parent / 'joel-20261209-1514-message.txt').read_text(encoding='utf-8')
assert SE_HIS.replace('get racing', 'get  racing') in _his and REM_HIS in _his


# The parts not yet read at part scale since they changed: s02 (the warnings, W-AGM-NUMB and x1209f's move) and s04 (the
# Overheating CPU, x1209g's P2 and FEEL). x1208e's part starts, as in x1209b; s02 checked from the paragraph before its
# start (lesson neuro-2026-12-09c).
A2 = article_after()


def part(first, last_excl):
    q = A2.split('\n\n')
    i = [n for n, x in enumerate(q) if x.startswith(first)][0]
    j = [n for n, x in enumerate(q) if x.startswith(last_excl)][0]
    return plain('\n\n'.join(q[i:j]))


S02 = part('On top of that, you\'ll tend to think', '## Psychology is the Software')
S04 = part('The Problem: When you\'re under stress', 'The Problem: If you\'re feeling apathetic')
S04 = part('The Problem: When you\'re under stress', 'Why Standard Meds Failed You')

# The blind test of way 67 (repository rule, lesson romance-2026-11-22h): a Fable writer that hasn't seen his version,
# given way 67's rule without its example (and, as background, the forum reports he named), rewrote the two paragraphs as
# they stood before his fix, in their section. Checked in the cut his check 63141ff3 covered.
BLIND_SE = ('Side effect to fix / signs to stop: The problem people report most often in forums is the "choline headache", '
            'or a spaced-out kind of brain fog. The studies I\'ve seen don\'t show it, but the likely reason is that UMP '
            'speeds up neuronal and synaptic membrane synthesis, which places a higher demand on choline than what people '
            'may normally get from diet alone. So a headache or fog like that most likely means you\'re running short on '
            'choline, and it\'s a side effect you fix by getting more choline in. The stop signs are something else: '
            'jitteriness, racing thoughts and irritability, which can build into insomnia, or emotional flatness, or '
            'nausea, stomach cramps, or loose stools. If you get any of those, stop the uridine.')
BLIND_REM = ('You can tell UMP is working when your dreams get vivid and psychedelics start to hit you harder than before. '
             'That means you should not take the old high doses of your psychedelic at first, as it might hit you way '
             'harder than you expected.')


def his_cut(t):
    q = t.split('\n\n')
    i = [n for n, x in enumerate(q) if x.startswith('The tool: Uridine')][0]
    j = [n for n, x in enumerate(q) if x.startswith('Start lower and do the trial')][0]
    return plain('\n\n'.join(q[i:j + 1]))


BLIND = his_cut(A.replace(SE_OLD, BLIND_SE).replace(REM_OLD, BLIND_REM))
