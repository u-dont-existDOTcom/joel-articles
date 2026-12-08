"""Round x1208b (2026-12-08, after his "ok continue until you need my help as usual" of 01:24 UTC): the model text that
still reads AI, written the way his fixes of 7 and 8 December show (lessons neuro-2026-12-07b and neuro-2026-12-08a, and
x1207g's finding): plain, literal words with the subject named, in the order the reader uses it, as advice with the
reason in it rather than orders, a label said as what it means, no detailed lists.
"""
import re

A = open(__file__.rsplit('/', 1)[0] + '/ARTICLE-BEFORE-X1208B.md', encoding='utf-8').read()  # the article as it stood before this round
GOV = 'https://ibogaqueen.substack.com/i/181671197/b-the-overheating-cpu-glutamate-excitotoxicity'
TL = 'https://ibogaqueen.substack.com/i/181671197/part-5-the-timeline-the-8-week-path'
KETO = 'http://ketoflu.u-dont-exist.com/'


def para(start):
    (p,) = [x for x in A.split('\n\n') if x.startswith(start)]
    return p


def plain(md):
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', md)
    t = re.sub(r'\*\*\*([^*]+)\*\*\*', r'\1', t)
    return re.sub(r'(?<!\w)\*([^*]+)\*(?!\w)', r'\1', t)


# ---- the Glutamate Shield's list lines
SULF_OLD = para('Sulforaphane from 1 cup of broccoli sprouts')
SULF = ('Sulforaphane: you can get it from about 1 cup of broccoli sprouts a day, which also have the myrosinase enzyme '
        'your body needs to make the sulforaphane from them.')
FUNC = para('Function: In a Glutamate Storm')
NAC_OLD = para('NAC: 1.8–2.4g (divided doses)')
NAC = ('NAC turns down how much glutamate gets released, and you can take 1.8–2.4g of it a day, split up into a few '
       'doses.')
AGM1 = para('Agmatine Sulfate (Optional Trial): Try agmatine')
MAG_OLD = para('Magnesium Glycinate: 400mg (Night).')
MAG = ('Magnesium glycinate, 400mg at night, is the "Plug" for the anxiety channel: it\'s the magnesium in The Lock that '
       'plugs the NMDA doors.')
ZINC_OLD = para('Zinc and L-Serine: the other two pieces')
ZINC = ('Zinc and L-Serine are the other two pieces of [The Lock and The Repair](%s), and you take them along with the '
        'magnesium (the [timeline](%s) says which zinc, how much of each, and the copper to take with the zinc).'
        % (GOV, TL))

# ---- the Shield's goal and Electrolytes
GOAL_OLD = para('Goal: Stabilize voltage')
GOAL = ('The Shield is there to keep your brain\'s voltage steady, so you don\'t get hit with the "Biological Crash" of '
        'headaches and panic.')
SA_OLD = '\n\n'.join([para('If on Crisis Mode, Strategy A'), para('Sodium: Standard intake.'), 'Potassium:'])
SA = ('If you\'re in Crisis Mode, on Strategy A (BHB salts and a low-sugar diet), keep your salt at a normal amount and '
      'don\'t add any extra, since more salt can raise your blood pressure. Potassium is what you\'ll want more of:')
SCI = para('The Science: When you\'re following Strategy A')
TARGET = para('The Target: Aim for 4,700mg')
SOURCE_OLD = para('The Source: Food.')
SOURCE = ('The Source: Food is the way to get it, because without a prescription, potassium pills in the US only go up to '
          '99mg, about 2% of the target. That\'s because the FDA has tied larger doses of potassium chloride to injuries '
          'of the small bowel.')
STRAT = para('The Strategy: Eat 2 medium potatoes')
SB_OLD = para('If on Resilience Mode, Strategy B')
SB = ('If you\'re in Resilience Mode, on Strategy B (the keto diet), your electrolytes work differently, and my '
      '[***Keto Adaptation Guide***](%s) covers them.' % KETO)

# ---- the Jammer's instructions, before his Scenario A
JAM_OLD = para('Instructions: When the symptom wave hits')
JAM = ('When a wave of symptoms hits, look for the scenario below that matches what you\'re going through, and use the '
       'fix it gives.')
SA_SYM = para('Symptoms: Anxiety, rage, an "itchy" brain')
SA_FIX = para('The Fix: Cool the signaling down first')

# ---- the Aftermath
AFT_OLD = '\n\n'.join([para('As the armor decays, you will experience'), para('As the dopamine armor fades')])
AFT = [
    'As the armor breaks down, you\'ll start to notice something that can be frightening at first, although it\'s '
    'beautiful: interoception, which Van der Kolk describes as the ability to "feel" your own body again. If you\'ve been '
    'numb for years, living in your head to avoid the pain in your chest, that can be a lot to take in.',
    'You\'ll feel your heart beating, your gut churning, and the wind on your skin. This new sensitivity can feel a lot '
    'like anxiety, but it\'s actually your body coming back to life, so try to welcome it.']

# ---- v2, after checks-1208d: magnesium and zinc (d2694484) and the strategy and Strategy B lines (15b620e6) Human High;
# the source line High then Medium over its second "because" (b4ac6f7a); NAC AI and took his agmatine paragraph with it
# (ef6fa855); the goal and salt lines AI with the potassium science (10aeb2bf), the salt line saying again what the
# science says (BHB salts bring their own sodium); the Aftermath AI after its first clause (e9d9bd2d). The Jammer's
# instruction (929a30b3, AI Medium and Low) goes: the scenarios after it say what to do, and nothing rests on it.
NAC2 = ('NAC (N-acetylcysteine) works on the glutamate side too, by turning down how much of it your neurons release, and '
        'you can take 1.8–2.4g a day, split up into a few doses.')
GOAL2 = 'This part is about keeping your brain\'s voltage steady, so you don\'t crash with headaches or panic.'
SA2 = ('If you\'re in Crisis Mode, on Strategy A (BHB salts and a low-sugar diet), you don\'t need to add extra salt, but '
       'you\'ll want more potassium:')
SOURCE2 = ('The Source: Food is the way to get it, since without a prescription, potassium pills in the US only go up to '
           '99mg, about 2% of the target. That limit comes from the FDA, which has tied larger doses of potassium chloride '
           'to injuries of the small bowel.')
AFT2 = [
    'As the armor breaks down, you\'ll start to notice something that can be frightening at first, although it\'s '
    'beautiful. Van der Kolk calls it interoception, the ability to "feel" your own body again, and if you\'ve been numb '
    'for years, living in your head to avoid the pain in your chest, it can come as a shock.',
    'You\'ll start to feel your heart beat, your gut churn, and the wind on your skin, and it\'s easy to mistake all that '
    'for anxiety. It\'s actually your body coming back to life, so try to welcome it when it happens.']
SHIELD_H = '2. The Glutamate Shield (Anxiety):'

# ---- v3, after checks-1208e: the Aftermath Human High (1bfba8bb). Still AI: NAC with his agmatine paragraph after it
# (54f069a0), the sulforaphane line after Strategy B's (3efdf57c). The salt line and the science went from AI 100% to
# 55% (8261ffe3), the goal line still AI Medium: it only restates the Part 3 heading ("Voltage Control"), so it goes.
# The source line read worse split (b652e90e); back to v1 (b4ac6f7a, High then Medium) as one sentence.
NAC3 = ('NAC (N-acetylcysteine) is the other supplement here that works on glutamate. Instead of tying it up, it turns down '
        'how much glutamate gets released, and the dose is 1.8–2.4g a day, split up into a few doses.')
SULF3 = ('Broccoli sprouts are the easy way to get sulforaphane, and about 1 cup a day is enough, since the sprouts also have '
         'the myrosinase enzyme your body needs to make it.')
SOURCE3 = ('The Source: Food is the way to get it, because without a prescription, potassium pills in the US only go up to '
           '99mg, about 2% of the target, after the FDA tied larger doses of potassium chloride to injuries of the small '
           'bowel.')

# ---- after the compare read read-1208b: the Aftermath puts back what the reader found lost: "likely" (F1.3), the
# dopamine armor and the instruction not to mistake the sensitivity for anxiety (F1.4), and that it isn't a sign of
# sickness (F1.5).
AFT3 = [
    'As the armor breaks down, you\'ll start to notice something that can be frightening at first, although it\'s '
    'beautiful. Van der Kolk calls it interoception, the ability to "feel" your own body again, and since you\'ve likely '
    'been numb for years, living in your head to avoid the pain in your chest, it can come as a shock.',
    'As the dopamine armor fades, you\'ll start to feel your heart beat, your gut churn, and the wind on your skin. Try not '
    'to mistake this sensitivity for anxiety, because it isn\'t a sign that something\'s wrong. It\'s your body coming '
    'back to life, so welcome it when it happens.']
