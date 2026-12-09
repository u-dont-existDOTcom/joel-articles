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


# --- checks-1209ap: BL1 (720a503b) one Human High window of 868 (the blind writer, from way 67 alone); S02P (01935403)
# one High window of 749; S04P (710633a0) High 277, Medium 14 over his W-P30 "Because the learning ...", High 669.
# x1209g's apply scripts never called apply_gate (gate bad-trips-2026-11-12l: a paragraph of mine goes in only when a check
# of it by itself read Human High in every window, or with --section-ok when it points at what only its section has).
# They went in on part checks only. checks-1209aq: each of x1209g's paragraphs by itself, as the article now has it.
SOLO_STARTS = ['Tetris works, but', 'How to play: It\'s tempting', 'If your cortisol is normal or low',
               'You can get those ketones two ways', 'Use D-Serine for planned sessions',
               'The Problem: When you\'re under stress', 'The Mechanism: When glutamate floods',
               'Part of why a few seconds works better', 'Dose: Take about 800mg', 'Who this is for: 5-HTP is not']


def solo(start):
    (p,) = [x for x in A2.split('\n\n') if x.startswith(start)]
    return plain(p)


# --- checks-1209aq: Q03 to Q10 each one Human High window by itself. Q01, the Color-Path paragraph, AI-Assisted 50% alone
# (1fd9d8db): it opens on "Tetris works", which points at the lab result in The Fix paragraph just before it. Q02, How to
# play, Low 32 alone over "Waiting a few minutes won't make you miss the window, because ... after the reminder ..."
# (55eafcc3): "the window" and "the reminder" are The Fix's. The gate's --section-ok is for exactly this; K1 and K2 check
# that the paragraphs read High with the paragraph they point at, and nothing more.
FIX = solo('The Fix ("The Jammer")')
K1 = FIX + '\n\n' + solo('Tetris works, but')
K2 = K1 + '\n\n' + solo('How to play: It\'s tempting')


# --- checks-1209ar: K1 (ae004466) with The Fix before it, the Color-Path paragraph's first sentence reads High but the
# rest Low 108; K2 (134055a8) "Waiting a few minutes ..." still Medium 32. So --section-ok doesn't hold: the paragraphs need
# fixing. V1 (the Color-Path paragraph): the untested point said the way his UMP fix says a source ("it isn't shown in the
# studies I've seen": here, "I haven't seen this game tested in a lab"), the reason as what keeps what busy, no colon; the
# counting sentence says what goes wrong in the reader's terms ("they keep the wrong part of your memory busy"). V2 (How to
# play): the window sentence opens on the reader's worry and names what "the window" and "the reminder" were ("your chance
# to jam the memory", "reminders of the film", James 2015: stills from the films).
COL_A = solo_md = None
_ps = A2.split('\n\n')
COLA_OLD = [p for p in _ps if p.startswith('Tetris works, but')][0]
COLB_OLD = [p for p in _ps if p.startswith('How to play: It\'s tempting')][0]
V1_OLD = ('It hasn\'t been tested in a lab the way Tetris has, so we\'re going on the idea behind Tetris: you map out the room '
          'around you in 3D in your head, and while your visual memory is busy doing that, it can\'t put as much into '
          '"saving" the flashback\'s pictures. You might think counting or a word game would do the same job, since you can '
          'play those anywhere too, but they don\'t keep your visual memory busy, and in the lab, people who played a verbal '
          'quiz game after watching a trauma film ended up with more flashbacks')
V1_NEW = ('I haven\'t seen this game tested in a lab, but it should work the same way Tetris does, since mapping the room '
          'in 3D in your head keeps your visual memory busy, and while it\'s busy, it can\'t put as much into "saving" the '
          'flashback\'s pictures. You might think counting or a word game would work too, since you can do those anywhere, '
          'but they keep the wrong part of your memory busy, and in one lab study, people who played a verbal quiz game '
          'after watching a trauma film had more flashbacks afterwards')
V2_OLD = ('Waiting a few minutes won\'t make you miss the window, because in the lab, people didn\'t start Tetris until 10 '
          'minutes after the reminder, and it still cut their flashbacks.')
V2_NEW = ('You won\'t miss your chance to jam the memory by waiting a few minutes, since in the lab, people only started '
          'Tetris 10 minutes after seeing reminders of the film, and it still cut their flashbacks.')
assert V1_OLD in COLA_OLD and V2_OLD in COLB_OLD
COLA_NEW = COLA_OLD.replace(V1_OLD, V1_NEW)
COLB_NEW = COLB_OLD.replace(V2_OLD, V2_NEW)
A3 = A2.replace(COLA_OLD, COLA_NEW).replace(COLB_OLD, COLB_NEW)
VS = plain('\n\n'.join([FIX, COLA_NEW, COLB_NEW]))
_q = A3.split('\n\n')
_i = [n for n, x in enumerate(_q) if x.startswith('While the science is focused')][0]
_j = [n for n, x in enumerate(_q) if x.startswith("Who it's for:")][0]
VB = plain('\n\n'.join(_q[_i:_j + 1]))


# --- checks-1209as: V2 (8d9d9a5e) one High window of 145 by itself; VS (8656164a) one High window of 346; VB (deb3720f)
# one High window of 1025. V1 (311b6e16) High 76 and Medium 52 over its counting sentence, three clauses on "since",
# "but" and "and". V1b says it in his way-14 frame ("While it's natural ..., the problem is ...") and puts the study in a
# sentence of its own, with "actually" for the surprise (it backfires).
V1B_OLD = ('You might think counting or a word game would work too, since you can do those anywhere, but they keep the wrong '
           'part of your memory busy, and in one lab study, people who played a verbal quiz game after watching a trauma '
           'film had more flashbacks afterwards')
V1B_NEW = ('While it\'s natural to reach for counting or a word game instead, since you can do those anywhere, the problem is '
           'they keep the wrong part of your memory busy. In one lab study, people who played a verbal quiz game after '
           'watching a trauma film actually had more flashbacks afterwards')
assert V1B_OLD in COLA_NEW
COLA_NEW2 = COLA_NEW.replace(V1B_OLD, V1B_NEW)
A4 = A3.replace(COLA_NEW, COLA_NEW2)
_q = A4.split('\n\n')
VB2 = plain('\n\n'.join(_q[[n for n, x in enumerate(_q) if x.startswith('While the science is focused')][0]:
                           [n for n, x in enumerate(_q) if x.startswith("Who it's for:")][0] + 1]))


# --- The word-for-sense read (sense-read/, SKILL.md "Word-for-sense read before publication"), on c81296d0 (A4): two
# fresh readers found all six planted errors (score: 6/6) and 23 findings besides. Fixed here, each with the fewest words:
# slips (a typo, a missing or doubled word, punctuation, a case) go in, his rule ("no need to ask me for obvious
# corrections"); the wrong words in model text are corrected (R-accurate-word). Left: block 112's "crystal clean" (his DMSO
# experience; "clean" fits what he says DMSO does, so not a slip), block 122's "his visual distraction approach" (his
# Scenario A credits the visual method to Perry: a question for him, on a card).
SLIPS = [
    ('b10', 'or take a blood pressure drug that holds on to potassium', 'or take a blood pressure drug that makes your body hold on to potassium'),
    ('b13', 'Nicholas Epley, [*Mindwise*]', 'Nicholas Epley, in [*Mindwise*]'),
    ('b15', 'from SSRIs and finasteride users', 'from SSRI and finasteride users'),
    ('b22', 'One reason to think about, is that', 'One reason to think about is that'),
    ('b27', 'as both create the other', 'as each creates the other'),
    ('b38a', 'When glutamate floods into the neuron, it jams open', 'When glutamate floods the synapse, it jams open'),
    ('b38b', 'and anxious behaviour drops in animals', 'and animals behave less anxiously'),  # W06c (35e90abb): one High window; W06 and W06a kept a Medium 13 there
    ('b40', 'improved outcomes to exposure therapy', 'improved outcomes of exposure therapy'),
    ('b47a', 'in a vicious cycle. ([Nestler, 2008]', 'in a vicious cycle ([Nestler, 2008]'),
    ('b47b', 'in order to protect from trauma\'s Glutamate Storm', 'in order to protect itself from trauma\'s Glutamate Storm'),
    ('b48', 'Why Standard Meds Failed You If you have tried SSRIs (antidepressants) and failed,',
     'Why Standard Meds Failed You: If you have tried SSRIs (antidepressants) and they failed,'),
    ('b52', 'Each psychedelic, and even each mushroom strain seems', 'Each psychedelic, and even each mushroom strain, seems'),
    ('b58', 'Memories require visual processing power to be restored.', 'Memories require visual processing power to be stored again.'),
    ('b64', 'nothing else in this protocol here helped him', 'nothing else in this protocol helped him'),
    ('b101', 'helps glutamate storms by turning down', 'helps with glutamate storms by turning down'),
    ('b106', 'I can\'t say to take it with them or not', 'I can\'t say whether to take it with them or not'),
    ('b128', 'Symptoms: Confusion, Disassociation, Low Energy', 'Symptoms: Confusion, Dissociation, Low Energy'),
    ('b140a', '(and maybe d-serine) is more effective', '(and maybe D-serine) is more effective'),
    ('b140b', 'Again, all d-serine is doing', 'Again, all D-serine is doing'),
    ('b146', 'many people find hot baths especially good for anxiety (especially with Epsom salt)',
     'many people find hot baths good for anxiety, especially with Epsom salt'),
]


# The apply gate holds three slips in his own paragraphs: their checks by themselves show his own known Medium lines beside
# the fix (W07 his W-P30 question, W13 his sprouts lines, W14 his "Everyone's different."). They go to him on the page as
# cards (obvious corrections, but the gate needs his yes), not in through a side door.
HIS3 = ('b40', 'b101', 'b106')
# Held too: b128, "Dissociation" for "Disassociation". With the right word, Scenario B's Mechanism label reads Medium 7 in
# s12 (S12Q be144bf9, S12R a65b0147; with the misspelling the part read High, 3dbec166), and the gate holds it. The right
# word stays the aim (R-accurate-word); the next step is Scenario B's labels said so they read High with it.
HELD = HIS3 + ('b128',)
GATED = [x for x in SLIPS if x[0] not in HELD]


def slipped(t=None, slips=None):
    t = t or A4
    for key, old, new in (slips or GATED):
        assert t.count(old) == 1, key
        t = t.replace(old, new)
    return t


A5 = slipped()


def changed_paras():
    """Each changed paragraph as the article will have it (a block under 50 words with the block after it)."""
    old, new = A4.split('\n\n'), A5.split('\n\n')
    assert len(old) == len(new)
    out = []
    for i, (o, n) in enumerate(zip(old, new)):
        if o != n:
            txt = plain(n)
            if len(txt.split()) < 50:
                txt = txt + '\n\n' + plain(new[i + 1])
            out.append((i, n, txt))
    return out


# The card W-PERRY: his Scenario A Fix credits the visual method to Perry ("using Perry's heart rhythm & brainstem
# regulation approach, and then use his visual distraction approach"). Perry's model is regulate first with patterned,
# rhythmic activity, then relate, then reason (his own NMT materials; the Penn State and Suffolk summaries); the Tetris
# method is from the lab of the studies the Save Button section cites (James 2015, Holmes 2010). My try: "a" for "his".
PERRY_OLD = 'and then use his visual distraction approach to jam'
PERRY_NEW = 'and then use a visual distraction approach to jam'
A6 = A5.replace(PERRY_OLD, PERRY_NEW)
_q6 = A6.split('\n\n')
_k = [n for n, x in enumerate(_q6) if PERRY_NEW in x][0]
PERRY_CHECK = plain('\n\n'.join(_q6[_k - 1:_k + 1]))


# --- checks-1209au: fifteen of the changed paragraphs read High by themselves, or High with only his own known Medium
# lines beside them (W07 his D-serine question, W13 his sprouts lines in the pair, W14 his "Everyone's different.").
# W06, the Mechanism paragraph with "floods the synapse" and "behavior": Medium 13 over its Boyle sentence (it read one
# High window of 156 before, 318dc1e1). W15, Scenario B's labels in a 61-word cut: AI High (they read inside a High window
# of 920 in s12, 3dbec166). Round: W06a (the synapse fix, "behaviour" kept) and W06c (the Boyle sentence said with the
# animals as the subject) separate the two; S12Q, s12 as A5 has it, is the part check for the Dissociation fix.
# (W06a and W06c were built from A5 with "anxious behavior drops in animals"; A5 now has W06c's wording, from SLIPS.)
_q5 = A5.split('\n\n')
S12Q = plain('\n\n'.join(_q5[[n for n, x in enumerate(_q5) if x.startswith('Tabernanthe elliptica')][0]:
                            [n for n, x in enumerate(_q5) if x.startswith('Use L-Serine for daily maintenance')][0] + 1]))


# --- checks-1209av: W06c (35e90abb) one High window (its wording now in SLIPS); W06a kept Medium 13, so the synapse fix,
# not the spelling, moved it. S12Q (be144bf9): the Dissociation line inside High 299; Medium 7 over the Mechanism label (a
# phrase) and Medium 20 over the L-Serine line at the cut's end. S12R runs past it, to the kidney warning.
_q5 = A5.split('\n\n')
S12R = plain('\n\n'.join(_q5[[n for n, x in enumerate(_q5) if x.startswith('Tabernanthe elliptica')][0]:
                            [n for n, x in enumerate(_q5) if x.startswith('Warning: High doses of D-Serine')][0] + 1]))
