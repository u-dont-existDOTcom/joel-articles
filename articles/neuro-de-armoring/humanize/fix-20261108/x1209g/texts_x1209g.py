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


# --- checks-1209ag (results in checks-1209ag/RESULTS.md): DSR0 and DSR1 one Human High window each; STR1 lifts the
# Calabrese and strategies lines into a High window of 323, leaving Medium 35 over "image 3" and Strategy B's first
# sentence; LAG1's simile reads AI High 60 (worse than LAG0's Medium 60); COL0 and COL1 both read AI (64%, 74%) in a cut
# from the Save Button heading to Part 2's PS paragraph, which reads AI High at the cut's end though High in s07.
# Round 2 (checks-1209ah): one ~850-word cut from the "While the science" paragraph to Part 2's "Who it's for", so neither
# the Lagging heading nor Part 2's opening sits at a cut's edge.
BIG = ('While the science is focused', "Who it's for:")

# LAG2: the Fix's first sentence said the Problem again ("If your brain is burning less sugar", way 66); joined to the
# sentence after it, which gives the reason ketones help.
LAG_FIX_OLD = ("The Fix: If your brain is burning less sugar, give it ketones, which it can consume instead. Ketones work even "
               "when the brain isn't able to burn glucose efficiently, as in early Alzheimer's")
LAG_FIX_NEW = ("The Fix: Give your brain ketones instead, which it can burn even when it can't burn glucose efficiently, as "
               "in early Alzheimer's")
# LAG3: the Problem's short first line joined to its evidence, no simile.
LAG3_OLD = 'The Problem: Part of "Brain Fog" may be a fuel problem. In brain scans of people with PTSD, some regions burn'
LAG3_NEW = ('The Problem: Part of "Brain Fog" may be a fuel problem, which shows up in brain scans of people with PTSD, '
            'where some regions burn')

# COL2: in the plain register his fixes show (x1207g: literal words with the subject named, no idioms, no ", since"
# tails; his 2026-12-08 rule: say why while giving the instruction). Facts as COL1, plus "a racing heart means your
# reasoning brain is offline", the article's own words in its introduction.
COL2A = ('Tetris works, but you won\'t always have it with you when a flashback hits, and that\'s what the "Color-Path '
         'Connect" game is for. Nobody has tested it in a lab, but it works on the same idea as Tetris. You map out the '
         'room around you in 3D in your head, and while your visual memory is busy doing that, it can\'t put as much into '
         '"saving" the flashback\'s pictures. You might think counting or a word game would do the same job, since you can '
         'play those anywhere too, but they don\'t keep your visual memory busy, and in the lab, people who played a verbal '
         'quiz game after watching a trauma film ended up with more flashbacks '
         '([Holmes, et al, 2010](https://pubmed.ncbi.nlm.nih.gov/21085661/)).')
COL2B = ('How to play: Get your heart rate back down first '
         '([Scenario A](https://ibogaqueen.substack.com/i/181671197/scenario-a-the-glutamate-storm)\'s Step 1), because '
         'the game takes concentration, and a racing heart means your reasoning brain is offline. Then pick a color, say '
         'blue, and find every blue thing in the room. Connect them in your head with a line, going from left to right. '
         'Once you\'ve found them all, imagine the whole set of blue things rotating, or picture each one changing shape '
         '("That blue chair is now a blue cube"), which is the part most like Tetris, where you\'re turning the shapes '
         'around. Keep this up for 10–20 minutes, about as long as people played Tetris in the lab (12 minutes).')
FIXES.update({'LAG2': [(LAG_FIX_OLD, LAG_FIX_NEW)], 'LAG3': [(LAG3_OLD, LAG3_NEW)],
              'COL2': [(COL1_OLD, COL2A), (COL2_OLD, COL2B)]})


def big(keys):
    return plain(cut(*BIG, fixed(keys)))


def strip_image(t, n):
    return t.replace('\n\nimage %d\n\n' % n, '\n\n')


S09P = ('Side effects / stop signs: The most dangerous', "If you're in Crisis Mode, on Strategy A")
S12P = ('Tabernanthe elliptica', 'Use L-Serine for daily maintenance')


# --- checks-1209ah: at part scale the Lagging opening reads High as it stands (B0, 1f6a479c: inside a High window of 575),
# so its Low window was the part's edge: no change (LAG1, LAG2, LAG3 each made it worse or no better). STR1 reads one High
# window over s09 into Part 3 (S09P, 9cf8a358); DSR1 one High window of 920 over s12 (S12P, 3dbec166). COL2 lifts the
# Color-Path lines from AI to Human (B2, aab96a66) with Medium 16 ("Nobody has tested it in a lab, but it works on the same
# idea as Tetris."), Medium 30 (How to play's first sentence), Medium 55 (the connect and rotate lines), Low 19 (the
# minutes). COL3, from COL2: the untested caveat tied to what follows from it ("so we're going on the idea behind
# Tetris", way 36: no hedge standing alone); How to play opens on the reader's urge to start at once (way 14) and answers
# it with the lab's timing (James 2015: Tetris began after a 10-minute filler task and ran 12 minutes, the APS release
# and the MRC CBU blog), the minutes joined to that reason; the short connect line joined to the line before it (way 18);
# the rotate step ends on why it's there.
COL3A = ('Tetris works, but you won\'t always have it with you when a flashback hits, and that\'s what the "Color-Path '
         'Connect" game is for. It hasn\'t been tested in a lab the way Tetris has, so we\'re going on the idea behind '
         'Tetris: you map out the room around you in 3D in your head, and while your visual memory is busy doing that, it '
         'can\'t put as much into "saving" the flashback\'s pictures. You might think counting or a word game would do the '
         'same job, since you can play those anywhere too, but they don\'t keep your visual memory busy, and in the lab, '
         'people who played a verbal quiz game after watching a trauma film ended up with more flashbacks '
         '([Holmes, et al, 2010](https://pubmed.ncbi.nlm.nih.gov/21085661/)).')
COL3B = ('How to play: It\'s tempting to start the moment the flashback ends, but get your heart rate back down first '
         '([Scenario A](https://ibogaqueen.substack.com/i/181671197/scenario-a-the-glutamate-storm)\'s Step 1), because '
         'the game takes concentration, and a racing heart means your reasoning brain is offline. You won\'t miss the '
         'window by waiting, since in the lab, people started Tetris 10 minutes after the reminder and then played for '
         '12, so give the game 10–20 minutes. Pick a color, say blue, find every blue thing in the room, and connect them '
         'in your head with a line, going from left to right. Once you\'ve found them all, imagine the whole set rotating, '
         'or picture each one changing shape ("That blue chair is now a blue cube"). That\'s the part most like Tetris, '
         'which has you turning shapes around the whole time.')
FIXES.update({'COL3': [(COL1_OLD, COL3A), (COL2_OLD, COL3B)], 'COL4': [(COL1_OLD, COL2A), (COL2_OLD, COL3B)]})


# --- checks-1209ai: C3 (bd4ebb4b) lifts the untested line into a High window of 632; left: Medium 95 over the counting
# sentence and How to play's first sentence, Low 32 over "You won't miss the window by waiting, since ... so give the game
# 10-20 minutes." (two conclusions on one reason), Low 16 over the closing "That's the part most like Tetris ..." (a
# summing-up line at the end, way 6). C4 (7884f368, COL2's first paragraph) keeps the Medium 16: COL3A's tie is what
# lifted it. COL5, from COL3: the first sentence's reason said plainly (you can't concentrate with your heart racing);
# the window reason its own sentence, its one conclusion first; the minutes on the step they time; no closing line.
COL5B = ('How to play: It\'s tempting to start the moment the flashback ends, but calm your heart rate down first '
         '([Scenario A](https://ibogaqueen.substack.com/i/181671197/scenario-a-the-glutamate-storm)\'s Step 1), because '
         'the game takes concentration, and that\'s hard to come by with your heart racing. Waiting a few minutes won\'t '
         'make you miss the window, because in the lab, people didn\'t start Tetris until 10 minutes after the reminder, '
         'and it still cut their flashbacks. Pick a color, say blue, find every blue thing in the room, and connect them in '
         'your head with a line, going from left to right. Once you\'ve found them all, imagine the whole set rotating, or '
         'picture each one changing shape ("That blue chair is now a blue cube"), and keep at it for 10–20 minutes (in '
         'the lab, people played Tetris for 12).')
COL6B = COL5B.replace(' (in the lab, people played Tetris for 12).', '.')
FIXES.update({'COL5': [(COL1_OLD, COL3A), (COL2_OLD, COL5B)], 'COL6': [(COL1_OLD, COL3A), (COL2_OLD, COL6B)]})


# --- checks-1209aj: C5 (e1d74702) and C6 (094976a1) each one Human High window over the whole cut; COL5 goes in.
# The compare read beside his published post found that "part of much broader research" is his published point
# (master.md: "Calabrese, et al (2024) have shown in one study that's part of much broader research that ketones and
# reduced carbohydrate intake are highly effective for anxiety, depression, and other mental illnesses"), which STR1
# dropped. STR3 and STR4 keep his point and name the article's own example of that research (the PTSD case reports).
STR3_NEW = swap(STR1_OLD,
                'That\'s only three people, but it\'s part of much broader research.',
                'That\'s only three people, but it\'s part of much broader research on keto for mental illness, like the PTSD '
                'case reports in [the "Hardened" Circuit section]'
                '(https://ibogaqueen.substack.com/i/181671197/the-hardened-circuit-dynorphin-and-deltafosb).')
STR4_NEW = swap(STR1_OLD,
                'In [Calabrese, et al (2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11182043/), three adults on a '
                'ketogenic diet all went into full remission of depression and anxiety within a few months. That\'s only '
                'three people, but it\'s part of much broader research.',
                'In a [case series](https://pmc.ncbi.nlm.nih.gov/articles/PMC11182043/) (Calabrese, et al, 2024), three '
                'adults on a ketogenic diet all went into full remission of depression and anxiety within a few months, '
                'and that\'s part of much broader research on keto for mental illness, like the PTSD case reports in '
                '[the "Hardened" Circuit section]'
                '(https://ibogaqueen.substack.com/i/181671197/the-hardened-circuit-dynorphin-and-deltafosb).')
FIXES.update({'STR3': [(STR1_OLD, STR3_NEW), (STR2_OLD, STR2_NEW)], 'STR4': [(STR1_OLD, STR4_NEW), (STR2_OLD, STR2_NEW)]})


# --- Round 6 (checks-1209al), after COL5, STR4 and DSR1 went in (article 11c0d388): the other windows below High in my
# own text from x1209b's sweep. s04's opening (Medium 40, "The Problem: Glutamate is the brain's main excitatory
# neurotransmitter ...") sits on the part's start, so first across the s03/s04 boundary as it stands, and with the
# Problem said payoff first (what stress does to you, then what glutamate is; way 11). s08's "And don't take it with
# anything else that raises serotonin ..." (Medium 36) says a third time what the top warnings (with the full drug list)
# and his stop-signs paragraph in s09 (W-P69, his) both say (way 66): cut.
A2 = fixed(['COL5', 'STR4', 'DSR'])  # the article after x1209g's first changes (11c0d388)
P1_OLD = ("The Problem: Glutamate is the brain's main excitatory neurotransmitter, the signal that tells neurons to fire. "
          "Stress floods your brain with it, and your neurons fire too much, kind of like a voltage spike that makes a CPU "
          "overheat.")
P1_NEW = ("The Problem: Stress floods your brain with glutamate, the brain's main excitatory neurotransmitter (the signal "
          "that tells neurons to fire), and your neurons fire too much, kind of like a voltage spike that makes a CPU "
          "overheat.")
HTP_OLD = (" And don't take it with anything else that raises serotonin, like most antidepressants or MDMA, since together "
           "they can cause serotonin syndrome, a dangerous overload of serotonin (the warnings at the top list those drugs).")
FIXES.update({'P1': [(P1_OLD, P1_NEW)], 'HTP': [(HTP_OLD, '')]})
S04B = ('If you try to process trauma while', 'The Secondary Signal Dial')
S08P = ('The tool: Uridine monophosphate (UMP)', 'Start lower and do the trial')


def at2(bounds, keys):
    return plain(cut(*bounds, fixed(keys, A2)))


# --- checks-1209al: P0 (9c67f509) as it stands across s03/s04: AI Low 45 over the heading and Problem; P1 (d0bec976)
# Human Medium 43 there, the "Glutamate Storm" line now inside a High window. H1 (a651de9a): the "Who this is for"
# paragraph inside a High window of 417 with my line cut; HTP goes in. P2, from P1: the reader's own state first ("When
# you're under stress"), the plain verbs back ("gets flooded", "end up firing"); P3, P2 with the "Glutamate Storm" name
# joined on (way 18: a short line after the sentence it names).
P2_NEW = ("The Problem: When you're under stress, your brain gets flooded with glutamate, the signal that tells your "
          "neurons to fire (it's the brain's main excitatory neurotransmitter), and so your neurons end up firing too much, "
          "kind of like a voltage spike that makes a CPU overheat.")
P3_OLD = P1_OLD + ' In this protocol I call that a "Glutamate Storm".'
P3_NEW = P2_NEW[:-1] + ', which in this protocol I call a "Glutamate Storm".'
FIXES.update({'P2': [(P1_OLD, P2_NEW)], 'P3': [(P3_OLD, P3_NEW)]})


# --- checks-1209am: P2 (08b42821) and P3 (b11a2419) both put s04's Problem line inside a Human High window of 326; P2
# goes in (the "Glutamate Storm" name keeps its own sentence; P3's join made a 52-word sentence for no gain). HTP in too
# (article 11c0d388 -> a13f2d34; compare read read-1209ah, gate PASS). Round 8 (checks-1209an): the last two windows in
# my own text. s03's "You'll know you've crossed it by your heart rate." (Medium 11, P032, 9 of 10 tries spent; way 18:
# a short line before the sentence that explains it): joined, the heart rate the subject of the sentence that says when.
# s07's "Why 800mg?" (Medium 2, way 44: a question where a fact would do): the reason said as a fact.
A3 = fixed(['P2', 'HTP'], A2)  # the article after x1209g's second changes (a13f2d34)
RL_OLD = ("You'll know you've crossed it by your heart rate. You're past the line once it climbs above its usual resting "
          "rate, or once the time between its beats varies less")
RL_NEW = ("You'll know you've crossed it when your heart rate climbs above its usual resting rate, or when the time "
          "between its beats varies less")
RL_OLD2 = "(a smartwatch shows both), and you stay past it until you calm down."
RL_NEW2 = "(a smartwatch shows both), and you stay past the line until you calm down."
PS_OLD = "Dose: Take about 800mg of plain PS a day, earlier in the day. Why 800mg? Because that's the dose"
PS_NEW = "Dose: Take about 800mg of plain PS a day, earlier in the day. That's the dose"
FIXES.update({'RL': [(RL_OLD, RL_NEW), (RL_OLD2, RL_NEW2)], 'PSD': [(PS_OLD, PS_NEW)]})
S03P = ('## Psychology is the Software', '#### The "Overheating" CPU')
S07P = ('## Part 2: Reducing Anxiety', 'The tool: Uridine monophosphate (UMP)')


def at3(bounds, keys):
    return plain(cut(*bounds, fixed(keys, A3)))


# --- checks-1209an: R7 (c99115fc) s03 one High window of 906; D1 (0289f88e) the PS dose inside High 858 (a Medium 5 over
# ". The tool: Uridine monophosphate (UMP)", a fragment that reads inside High 315 in s08, a651de9a). RL and PSD in
# (a13f2d34 -> 465c4930; compare read read-1209ai, gate PASS). Every window below High left in the sweep is now in his
# words, but one: "What does all that feel like?" (Medium 6), my sentence in SC-37, which he approved (x1108a). Round 9
# (checks-1209ao): F1 joins it to the sentence that answers it (ways 18, 44); E0 checks his "For exact timing between
# them, see the Glutamate Shield section." (Medium 15, W-P35, his) across the s04/s05 boundary, since its window ran into
# the next heading at the part's end; U1 is my try at his UMP stop-signs lines (Medium 22, 17; his, published and in his
# answers) for a card: the reader's situation first (way 13), the list said as what to do (way 44).
A4 = fixed(['RL', 'PSD'], A3)  # the article after x1209g's third changes (465c4930)
FEEL_OLD = ("What does all that feel like? Although popular neuroscience doesn't communicate this well, neurotransmitters "
            "affect different brain regions differently.")
FEEL_NEW = ("What all that feels like depends on where in the brain it happens, because neurotransmitters affect different "
            "brain regions differently, although popular neuroscience doesn't communicate this well.")
UMP_OLD = ('Side effects / stop signs: In practice, the most common problem is the "choline headache", or a spaced-out kind '
           'of brain fog.')
UMP_NEW = ('Side effects / stop signs: If UMP leaves you with a headache or a spaced-out kind of brain fog, you\'ve hit the '
           'most common problem in practice, the "choline headache".')
UMP_OLD2 = ('Other stop signs include insomnia, jitteriness, racing thoughts, irritability, emotional flatness, nausea, '
            'stomach cramps, or loose stools.')
UMP_NEW2 = ('Stop taking it if you get insomnia, jitteriness, racing thoughts, irritability, emotional flatness, nausea, '
            'stomach cramps, or loose stools.')
FIXES.update({'FEEL': [(FEEL_OLD, FEEL_NEW)], 'UMP': [(UMP_OLD, UMP_NEW), (UMP_OLD2, UMP_NEW2)]})
S04E = ('The Lock (Zinc/Magnesium)', 'Why Standard Meds Failed You')


def at4(bounds, keys):
    return plain(cut(*bounds, fixed(keys, A4)))
