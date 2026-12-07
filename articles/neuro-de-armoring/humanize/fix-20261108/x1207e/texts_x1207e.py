"""Round x1207e (2026-12-07, his "don't stop until you need help" of 18:47 UTC): the Glutamate Shield's windows.

The agmatine paragraph is in as he approved it (81a) and reads AI alone. Lesson neuro-2026-12-07a: from the approved
text, edit only what is wrong for the reader, and check once it reads right (his way). Read for the reader, three
places say too little or hang two things on one verb:
- "if it clearly helps" says too little (his rule: the word for what a thing does is exact): what the 3 days look for
  is the hot, reactive state cooling down.
- "since it's a brake and can take you further down" hangs mood and blood pressure on one vague verb (lesson 3 of
  neuro-2026-12-07a: each thing its own accurate verb): a brake leaves you flatter, and it lowers blood pressure.
- "unmistakably helping with storms" says too little again: calming them.
Every other word stays.

NAC: "1.8g – 2.4g" has a spaced en dash (his rule: no spaced dashes; the timeline already says "NAC 1.8–2.4g").
"""
import pathlib, re
H = pathlib.Path(__file__).resolve().parents[2]
plain = lambda s: re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)
ART = (pathlib.Path(__file__).resolve().parent / 'ARTICLE-BEFORE-X1207E.md').read_text(encoding='utf-8')  # the article as this round found it (f5482935)
NOW = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
AGM_NOW = [p for p in ART.split('\n\n') if p.startswith('Agmatine Sulfate (Optional Trial)')][0]
EDITS = [("and if it clearly helps and your mood doesn't go flat,",
          "and if it clearly cools that hot, reactive feeling down and your mood doesn't go flat,"),
         ("since it's a brake and can take you further down.",
          "since it's a brake that can leave you flatter, and it lowers blood pressure too."),
         ("unless it's unmistakably helping with storms and", "unless it's unmistakably calming your storms and")]
AGM3 = AGM_NOW
for a, b in EDITS:
    assert AGM3.count(a) == 1, a
    AGM3 = AGM3.replace(a, b)
NAC_NOW = 'NAC: 1.8g – 2.4g (divided doses). *Turns down glutamate release.*'
NAC = 'NAC: 1.8–2.4g (divided doses). *Turns down glutamate release.*'
assert ART.count(NAC_NOW) == 1


# checks-1207e1: ag8 AI 100% High (02c623a0): edit-only works from a near miss; the approved text reads AI itself.
# The agmatine paragraph waits for his help at the end of the turn.
#
# "+1" after the jamming game's paragraph (P46, Human Low over that one token, 852102b3): stray text from the published
# post, a "<p>+1</p>" inside the list item of the editor HTML (source/substack-editor-20260928.html). An obvious
# correction: it goes.
PLUS1_OLD = 'the "saving" described just above.\n+1'
PLUS1_NEW = 'the "saving" described just above.'
assert ART.count(PLUS1_OLD) == 1
SECS = ART.split('\n\n')
def para(pref):
    return [p for p in SECS if p.startswith(pref)][0]
FN16 = para('Function: In a Glutamate Storm, sulforaphane')
MAG = para('Magnesium Glycinate: 400mg (Night).')
ZINC = para('Zinc and L-Serine:')
P83 = para('DMSO (99.9%): Smell it')
ADDON = para('First-Line Void Add-Ons:')


# checks-1207e2: his DMSO paragraph as it stands, Human High (fa3549f5); the jamming game without "+1", Human High
# (5342d3a0), in; the Scenario C add-ons line, AI 100% (c4cb43b8); the sulforaphane Function paragraph with the NAC line
# after it, AI 80% (a60f535c), though the Function paragraph reads High by itself (02fb1733).
#
# Scenario A (Part 4), every line AI High in larger checks (dfbf2205, ad577c4d). Read for the reader first:
# - "Anatomy overrides intellect." is a slogan; the reason it stands for is in the Metabolic Red Line (Part 1, A), which
#   the article already links from the top ("a racing heart means your reasoning brain is offline").
# - "Therapeutic Sighing" is said nowhere else in the article: what it is goes with it.
# - "your cerebral cortex is receptive" doesn't say to what: to the jammer of Step 3.
# - The PS note in Step 2 says what PS is not; the reader acting in the moment needs only that it isn't for now.
# - "Color-Path Connect" is explained in Part 1, E, which the line can link to.
# The jamming-game paragraph that reads High (P46) does steps in order with an example and the why after; Scenario A
# keeps its Step labels (P46 points to "Scenario A's Steps 1 and 2") and says each step that way.
E_ = 'https://ibogaqueen.substack.com/i/181671197/e-the-save-button-memory-reconsolidation'
RED = 'https://ibogaqueen.substack.com/i/181671197/a-the-metabolic-red-line'
SA_OLD = [para('Symptoms: Anxiety, Rage'), para('Mechanism: The brain is firing too hot.'),
          para('The Perry-Sequence (Rhythmic First, Visual Second)'), para('Anatomy overrides intellect.'),
          para('Step 1: Rhythmic Regulation'), para('Step 2: Check Your Baseline'), para('Step 3: Apply the Jammer')]
SA = ['Symptoms: Anxiety, rage, an "itchy" brain, racing thoughts, flashbacks.',
      'Mechanism: Your brain is firing too hot, so you need to cool it down first, and then jam the reconsolidation '
      'before the memory gets saved again (see [section E](' + E_ + ')).',
      'The Perry-Sequence (Rhythmic First, Visual Second)',
      'While your heart rate is up, or your heart-rate variability (HRV) is way down, your "Reasoning Brain" is offline '
      '(see [the Metabolic Red Line](' + RED + ')), so the rhythm has to come before anything you would think through.',
      'Step 1: Rhythmic Regulation (Brainstem): For 5 minutes, do something rhythmic and repetitive, like walking, '
      'drumming on your thighs, or "Therapeutic Sighing" (two breaths in through the nose, then a long sigh out).',
      'Step 2: Check Your Baseline: Once your heart rate is back down to your usual resting rate, and under 90 BPM, your '
      'cortex is back online and can take on the jammer. Phosphatidylserine (PS, see Part 2) won\'t help in the moment '
      'like this, since it\'s a daily baseline that makes these storms hit less often and less hard.',
      'Step 3: Apply the Jammer: Now play Tetris or the [Color-Path Connect game](' + E_ + ') to overwrite the visual '
      'memory.']


# checks-1207e3: Scenario A read for the reader, AI 100% High (adf38681).
#
# Obvious corrections (his rule: "no need to ask me for obvious corrections"): lines the published post had as a bold
# heading and a list item, run together when the post was flattened (source/substack-editor-20260928.html: "<strong>Weeks
# 1–2: The Glutamate Storm (Anxiety Phase)</strong></p><ul><li><p><strong>Protocol:</strong>"), and a link with a space
# inside it and none after it.
RUNON = [
    ('If on Crisis Mode, Strategy A (BHB Salts / Low-Sugar Diet):Sodium: Standard intake.',
     'If on Crisis Mode, Strategy A (BHB Salts / Low-Sugar Diet):\n\nSodium: Standard intake.'),
    ('Weeks 1–2: The Glutamate Storm (Anxiety Phase)Protocol:Self-care:',
     'Weeks 1–2: The Glutamate Storm (Anxiety Phase)\n\nProtocol:\n\nSelf-care:'),
    ('Weeks 3–7: The Void (Depression Phase)State:', 'Weeks 3–7: The Void (Depression Phase)\n\nState:'),
    ('Protocol:Reduce or stop phosphatidylserine here.', 'Protocol: Reduce or stop phosphatidylserine here.'),
    ('[music ](https://ibogaqueen.substack.com/p/some-of-my-favorite-music)+ Tetris',
     '[music](https://ibogaqueen.substack.com/p/some-of-my-favorite-music) + Tetris'),
]
for a, b in RUNON:
    assert ART.count(a) == 1, a


# Diagnostic for the protocol blocks (Scenario A, C, the timeline): are the label prefixes what reads AI, or my wording?
# sa2 is sa1 with the labels taken off and the order said in words. Not for the article as it is (P46 points to
# "Scenario A's Steps 1 and 2"); it decides whether the labels go to him as a question.
SA_NOLABEL = ['When a storm hits, you might feel anxiety, rage, an "itchy" brain, racing thoughts or flashbacks.',
              'Your brain is firing too hot, so you need to cool it down first, and then jam the reconsolidation before the '
              'memory gets saved again (see section E).',
              'While your heart rate is up, or your heart-rate variability (HRV) is way down, your "Reasoning Brain" is '
              'offline (see the Metabolic Red Line), so the rhythm has to come before anything you would think through.',
              'So first, for 5 minutes, do something rhythmic and repetitive, like walking, drumming on your thighs, or '
              '"Therapeutic Sighing" (two breaths in through the nose, then a long sigh out).',
              'Once your heart rate is back down to your usual resting rate, and under 90 BPM, your cortex is back online '
              'and can take on the jammer. Phosphatidylserine (PS, see Part 2) won\'t help in the moment like this, since '
              'it\'s a daily baseline that makes these storms hit less often and less hard.',
              'Now play Tetris or the Color-Path Connect game to overwrite the visual memory.']
