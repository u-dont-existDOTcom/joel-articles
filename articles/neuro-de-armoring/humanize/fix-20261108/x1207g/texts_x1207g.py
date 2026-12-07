"""Round x1207g (2026-12-07, after his "keep going until you need my help" of 22:38 UTC): Scenario C and the timeline,
done the way his Scenario A (ef829e3e) and agmatine (cc8635db) fixes show: take out what doesn't belong, merge, write
each instruction out to the reader with its reason, and cut instructions said twice (lesson neuro-2026-12-07b).

The shower step's reasons are changed to what holds (E348): "repair proteins (HSPs/PI31)" and "transport motors (p38
MAPK)" were checked on 2026-11-08 (SC-53: PI31 was raised by gene therapy in mice, nothing tests showers, heat-shock
studies keep people in hot water 40 to 60 minutes); in their place, cold water's measured dopamine and noradrenaline rise
(Sramek 2000) and hot baths' effect on depression (Naumann 2017). That goes to him on a card.
"""
import re

SEC_C = 'https://ibogaqueen.substack.com/i/181671197/c-the-hardened-circuit-dynorphin-and-deltafosb'
RED = 'https://ibogaqueen.substack.com/i/181671197/a-the-metabolic-red-line'
IBOGA = 'http://iboga.u-dont-exist.com/'
UMP = 'https://ibogaqueen.substack.com/i/181671197/dopamine-receptor-burnout-daws-pattern-uridine-monophosphate'
HTP = 'https://ibogaqueen.substack.com/i/181671197/serotonin-bottleneck-pattern-5-htp-low-dose-p5p'
SCEN_C = 'https://ibogaqueen.substack.com/i/181671197/scenario-c-the-void'
SRAMEK = 'https://pubmed.ncbi.nlm.nih.gov/10751106/'
NAUMANN = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5371197'
SYS = 'https://systema.innerself.love/'
SEBA = 'https://www.youtube.com/channel/UCM9H6pHyg-J2eEZdX6wU_Dw'
MUSIC = 'https://ibogaqueen.substack.com/p/some-of-my-favorite-music'

# ---- Scenario C, as it stands (the block after its heading, up to "### D-Serine Sessions")
C_OLD = '''Symptoms: Numbness, Boredom, "I want to Relapse."

Mechanism: DeltaFosB is still holding the armor (see [section C](%s)). You feel "dead." You need to force a spark. We will utilize the science of hot and cold showers as a vascular pump, and plant medicine as needed:

First-Line Void Add-Ons: If the Void has a DAWS / D2-D3 burnout flavor, trial UMP before chasing more stimulation. If the Void is mainly sleep + serotonin bottleneck, trial 5-HTP at night. Do not start both together, and do not use either to force stronger psychedelic effects. If the Void is mostly fatigue and low stamina, cordyceps mushrooms give some people a gentle lift.

Hot (3 Minutes): As hot as you can safely handle. This relaxes muscles and induces mild hyperthermia, signaling the body to start producing repair proteins (HSPs/PI31).

The Metabolic Red Line: If your resting heart rate is elevated or HRV reduced, do NOT use high heat yet. Heat mimics exercise and will raise your heart rate further, which can re-enforce your "armor". Stick to lukewarm-to-cold until your heart rate is back down to your usual resting rate, and under 90 BPM.

Cold (1 Minute): Turn it to max cold. This provides the acute stress spike needed to activate the transport motors (p38 MAPK).

Repeat: Do this 3 times. Always end on cold.

Fun with fungi: If the showers aren't enough, you can microdose Hillbilly or Mazatapec (balanced, happy, spiritual) shroom strains (100-300mg daily). This stimulates 5-HT2A receptors to bypass the "numb" receptors.

Activate the "Inner Father": If you are lacking discipline, try a male iboga nasal spray micro-dose. 1 spray (equal to about 150mg of bark) in the morning, as it lasts 12 hours. Make sure to check all the dangerous iboga drug interactions. Full [iboga guide here](%s).''' % (SEC_C, IBOGA)

C1 = 'Symptoms: Numbness, boredom, or the "I want to relapse" feeling. DeltaFosB is still holding the armor in place (see [section C](%s)), so you feel "dead," and you need something to force a spark.' % SEC_C
C2 = 'The Fix: Wake your system up with hot and cold showers, along with the add-on that fits your kind of Void, and use plant medicine if the showers aren\'t enough.'
C3 = ('If your Void looks like dopamine receptor burnout (DAWS), with weak dreams and visuals and a high psychedelic '
      'tolerance, try UMP before chasing more stimulation. If it\'s more about poor sleep and a low mood at night, try '
      '5-HTP at night. Don\'t start both together, and don\'t use either one to make a psychedelic hit harder (the doses and '
      'stop signs are in [the UMP section](%s) and [the 5-HTP section](%s)). If the Void is mostly fatigue and low stamina, '
      'cordyceps mushrooms give some people a gentle lift.' % (UMP, HTP))
C4 = ('Step 1: Take a shower as hot as you can safely handle for 3 minutes, then turn it to max cold for 1 minute, and do '
      'that 3 times, always ending on cold. Cold water gives your dopamine a kick. We know from a study where people sat '
      'in 14°C water for an hour that their dopamine went up by 250%% and their noradrenaline by 530%% '
      '([Šrámek, et al, 2000](%s)), and a minute of cold is a smaller dose of the same thing. Heat seems to lift a low mood '
      'too, since in a small trial, depressed people who took 40°C baths twice a week were less depressed within 2 weeks than people given '
      'a sham treatment ([Naumann, et al, 2017](%s)).' % (SRAMEK, NAUMANN))
C5 = ('But if your heart rate is above your usual resting rate, or your HRV is down, skip the heat and stay with '
      'lukewarm-to-cold until your heart rate is back down to your usual resting rate, and under 90 BPM. Heat raises your '
      'heart rate the way exercise does, and that can reinforce the armor (see [the Metabolic Red Line](%s)).' % RED)
C6 = ('Step 2: If the showers aren\'t enough, you can microdose the Hillbilly or Mazatapec shroom strains, which feel '
      'balanced, happy, and spiritual, at 100-300mg a day. They act on your 5-HT2A receptors, which gets around the '
      'receptors that have gone numb.')
C7 = ('Step 3: If you\'re lacking discipline, a male iboga nasal spray microdose can activate your "Inner Father." Take 1 '
      'spray (equal to about 150mg of bark) in the morning, since it lasts 12 hours, and check all the dangerous iboga drug '
      'interactions first, in my full [iboga guide](%s).' % IBOGA)
C_NEW = '\n\n'.join([C1, C2, C3, C4, C5, C6, C7])

# ---- Timeline, Weeks 1-2, from the PS line to the rescue line
T12_OLD = '''If PS leaves you flat OR more wired, you're not a high-cortisol responder--drop it. If agmatine gives you any of its stop signs ([the Agmatine Warning at the top](https://ibogaqueen.substack.com/i/181671197/a-complete-guide-to-bio-de-armoring))--drop it.

Fuel: BHB Salts (Strategy A) manage the initial fog. If you're the high-cortisol type, start PS first and add the salts once you know how PS sits; if not, take PQQ with the salts from the start.

Rescue: "The Fire" + [Systema breathing](%s) + [Chantress Seba](%s) or other [music](%s) + Tetris/Color Path for acute attacks.''' % (SYS, SEBA, MUSIC)
T12_NEW = '\n\n'.join([
    'If PS leaves you flat or even more wired, you\'re probably not a high-cortisol responder, so drop it.',
    'For fuel, BHB salts (Strategy A) help with the fog you\'ll have at the start. If you\'re the high-cortisol type, start '
    'PS first and add the salts once you know how PS sits with you, and if not, take PQQ with the salts from the start.',
    'When an acute attack hits, use "The Fire", [Systema breathing](%s), [Chantress Seba](%s) or other [music](%s), and '
    'Tetris or the Color-Path game.' % (SYS, SEBA, MUSIC)])

# ---- Timeline, Weeks 3-7 after his paragraph, to the end of Week 8+
T37_OLD = '''Protocol: Reduce or stop phosphatidylserine here. This phase is low-drive and gray by design--you do *not* want to keep blunting cortisol in an already-flattened system, or you'll deepen the numbness. PS was for the anxiety phase; the Void phase needs the opposite. (If you never felt the wired/high-cortisol state in Weeks 1–2, you probably shouldn't have been on PS at all.)

Also stop agmatine here unless it is unmistakably helping acute glutamate storms without worsening flatness. The Void phase is already low-drive and gray; agmatine can over-brake the system in the same direction.

UMP trial if the Void looks like DAWS: 150–300mg UMP in the morning with food for 3–7 days, with choline + DHA/EPA in place. Best fit: low dreams, weak visuals, high psychedelic tolerance, dopamine-agonist withdrawal history, ketamine/LSD craving, or dopamine-hit chasing. Do not take UMP on the same day as a psychedelic trip, and assume old psychedelic doses may become too strong if sensitivity returns.

5-HTP trial if the bottleneck looks serotonergic: 50mg at night for 2–3 nights, then 100mg if that clearly helped without side effects, for as long as it benefits you, with optional P5P 10–20mg in the morning. Best fit: poor sleep, low mood warmth, nighttime rumination, or TPH2-style serotonin synthesis bottleneck. Do not use with serotonergic medications/supplements, ayahuasca/harmalas, iboga, MDMA, DXM, or tramadol.

Hot showers for the numbness, with [Scenario C](%s)'s hot and cold routine as the stronger option. *No hot showers if heart rate elevated or heart-rate-variability reduced*. Micro-dose Tabernanthe elliptica or Male Iboga (if heart is ok: an ECG is how to know).

Transition: Consider moving to Strategy B (Keto Diet) for long-term repair (Autophagy) now that the worst of the storm has passed.

Rescue:

*If Foggy:* Inhale DMSO + Drink BHB.

*If Numb:* Micro-dose Tabernanthe elliptica or Female Iboga, and/or Hillybilly/Mazatapec shrooms.

Week 8+: The BaselineState: DeltaFosB degraded, if the animal timelines carry over.

Maintenance: Cycle off NAC. Maintain metabolic flexibility (Low Carb/Seasonally Keto).''' % SCEN_C
T37 = [
    'Reduce or stop the PS here, and stop the agmatine too, unless it\'s still clearly calming your storms without making '
    'you any flatter. This phase is already low-drive and gray, so if you keep blunting your cortisol with PS, or braking '
    'your system with agmatine, you\'ll only deepen the numbness. (If you never felt wired or high-cortisol in Weeks 1–2, '
    'you probably shouldn\'t have been on PS at all.)',
    'Start with the UMP trial if the Void looks like DAWS, dosed as in [the UMP section](%s), with your choline and '
    'DHA/EPA covered, and within 3–7 days you should know whether it helps.' % UMP,
    'Then, if it looks more like a serotonin bottleneck, try 5-HTP, dosed as in [the 5-HTP section](%s), which also lists '
    'everything you can\'t take it with.' % HTP,
    'Hot showers can help with the numbness, and [Scenario C](%s)\'s hot and cold routine is the stronger option, as long '
    'as your heart rate and HRV are where they should be (see the red line there). You can also microdose Tabernanthe '
    'elliptica or male iboga, if your heart is OK, which an ECG can tell you.' % SCEN_C,
    'Now that the worst of the storm has passed, consider moving to Strategy B, the keto diet, for long-term repair '
    'through autophagy.',
    'If you get foggy in this phase, inhale DMSO and drink BHB, and if you go numb, microdose Tabernanthe elliptica or '
    'female iboga, or Hillbilly or Mazatapec shrooms, or both.',
    'Week 8+: The Baseline State',
    'By now DeltaFosB should have degraded, if the animal timelines carry over, so you can cycle off NAC, and keep your '
    'metabolism flexible by eating low carb, and keto for part of the year.',
]
T37_NEW = '\n\n'.join(T37)


def plain(md):
    """The text as a reader sees it: links as their words, emphasis marks off."""
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', md)
    return re.sub(r'(?<!\w)\*([^*]+)\*(?!\w)', r'\1', t)

# ---- v2, after checks-1207g1 (Scenario C AI 100%, eea7bd7a; its add-ons alone AI 100%, 8b0effa4; the showers step and
# its red line Human, High-Medium-High, 93e3a846; Weeks 1-2 AI 100%, 6574bbae; Weeks 3-7 AI High over the PS, UMP and
# 5-HTP lines, 51e686da). What still reads as a manual: rules in a row ("If X, try A. If Y, try B. Don't ...") with no
# reason the reader can follow, and steps that are only an instruction. Each now says why, to the reader, the way his
# agmatine fix does ("you can get more benefit by going up to 500mg ...", "since it could lower that even more").
C1b = ('Symptoms: Numbness, boredom, or the urge to relapse. All this comes from DeltaFosB still holding the armor in '
       'place (see [section C](%s)), which leaves you feeling "dead," so you need something to force a spark.' % SEC_C)
C2b = ('The Fix: Wake your system up with hot and cold showers, along with the add-on that fits your kind of Void, and if '
       'that still isn\'t enough, plant medicine can get around the numbness from a different direction.')
C3b = ('Which add-on helps depends on what\'s behind your Void. If it looks like the burned-out dopamine pattern from '
       '[the UMP section](%s), where your dreams and visuals have gone weak and you need huge doses to feel anything, try '
       'UMP before you go chasing more stimulation, since more stimulation won\'t help receptors that are already burned '
       'out. But if it\'s more that you can\'t sleep well and your mood has no warmth to it, 5-HTP at night is the better '
       'bet (see [the 5-HTP section](%s)). Start just one of them at a time, so you\'ll know which one is doing what, and '
       'don\'t use either one to make a psychedelic hit harder, since UMP alone can already make trips a lot stronger. And '
       'if the Void is mostly fatigue and low stamina, cordyceps mushrooms give some people a gentle lift.' % (UMP, HTP))
C6b = ('Step 2: If the showers aren\'t enough, you can microdose shrooms, and the Hillbilly and Mazatapec strains are good '
       'for this, since they feel balanced, happy, and spiritual. Take 100-300mg a day. Psilocybin works on your 5-HT2A '
       'receptors, so it gets around the receptors that have gone numb.')
C7b = ('Step 3: And if it\'s discipline you\'re lacking, a male iboga microdose can activate your "Inner Father," the part '
       'of you that keeps you on track. Use 1 spray of a male iboga nasal spray (equal to about 150mg of bark) in the '
       'morning, since it lasts 12 hours, and check all the dangerous iboga drug interactions first, in my full '
       '[iboga guide](%s).' % IBOGA)

T12b = [
    'PS should only calm you down if you\'re the high-cortisol type, so if it leaves you flat, or even more wired, '
    'you\'re probably not, and it\'s better to drop it.',
    'For the fog you\'ll have at the start, take BHB salts (Strategy A), since the fog is often a brain running low on '
    'fuel (see Scenario B). If you\'re the high-cortisol type, though, start PS first and add the salts once you know how '
    'PS sits with you, so you can tell which one is doing what. If you\'re not, you can take PQQ with the salts from the '
    'start.',
    'And when an acute attack hits, use "The Fire", [Systema breathing](%s), [Chantress Seba](%s) or other [music](%s), '
    'and Tetris or the Color-Path game to bring yourself back down.' % (SYS, SEBA, MUSIC)]

T37b = [
    'This is the phase to reduce or stop the PS, since it blunts your cortisol, and this phase is already low-drive and '
    'gray, so you\'d only be deepening the numbness. If you never felt wired or high-cortisol in Weeks 1–2, you probably '
    'shouldn\'t have been on PS at all. Agmatine brakes your system in the same direction, so stop it here too, unless '
    'it\'s still clearly calming your storms without making you any flatter.',
    'Start with the UMP trial if the Void looks like DAWS, dosed as in [the UMP section](%s) with your choline and '
    'DHA/EPA covered, and within 3–7 days you should know whether it\'s helping.' % UMP,
    'If it looks more like a serotonin bottleneck, try 5-HTP next, but first check everything you can\'t take it with, '
    'in [the 5-HTP section](%s), which also has the dose.' % HTP]

# ---- v3, after checks-1207g2 (all AI but Step 2's first sentence, Human Low, 8d1a7ee7). The reasons I added came as
# ", since ..." tails and figures of speech ("force a spark", "the better bet", "from a different direction", "bring
# yourself back down"), a model's idea of casual. His fixes are plain and literal: "This supplement may be especially
# helpful for alleviating ...", "It's also contraindicated if ...", "is related to ...". So: plain words for what each
# thing does, the subject named, no idioms, and the reason as its own clause only where the reader needs it.
C1c = ('Symptoms: Numbness, boredom, or the urge to relapse. All this is related to DeltaFosB still holding the armor in '
       'place (see [section C](%s)), which can leave you feeling "dead" inside.' % SEC_C)
C2c = ('The Fix: Use hot and cold showers to stimulate your dopamine and noradrenaline, and if that isn\'t enough, '
       'microdose mushrooms or iboga.')
C3c = ('UMP is the add-on to try before you start chasing more stimulation, if your Void matches the dopamine receptor '
       'burnout (DAWS) pattern described in [the UMP section](%s), with weak dreams and visuals and a high tolerance to '
       'psychedelics. If your Void is more related to poor sleep and a low mood that lacks warmth, try 5-HTP at night '
       'instead (see [the 5-HTP section](%s)). Avoid starting both at the same time, so that you can tell which one is '
       'helping, and don\'t use either of them to intensify a psychedelic trip. If the Void is mostly fatigue and low '
       'stamina, cordyceps mushrooms give some people a gentle lift.' % (UMP, HTP))
C6c = ('Step 2: If the showers aren\'t enough, you can microdose Hillbilly or Mazatapec mushrooms, which are strains known '
       'for a balanced, happy, and spiritual effect, at 100-300mg a day. The psilocybin stimulates your 5-HT2A receptors, '
       'which bypasses the "numb" receptors.')
C7c = ('Step 3: If you\'re lacking discipline, try microdosing male iboga to activate your "Inner Father." 1 spray of a '
       'male iboga nasal spray (equal to about 150mg of bark) in the morning is enough, as it lasts 12 hours. Make sure to '
       'check all the dangerous iboga drug interactions in my full [iboga guide](%s) first.' % IBOGA)

T12c = [
    'If PS leaves you feeling flat, or even more wired, that\'s a sign you\'re probably not a high-cortisol responder, '
    'so drop it.',
    'BHB salts (Strategy A) are for the brain fog at the beginning. If you\'re the high-cortisol type, start with the PS '
    'by itself, and add the salts once you know how the PS is affecting you. Otherwise, take PQQ along with the salts '
    'from the start.']

T37c = [
    'Reduce or stop taking PS here. PS blunts your cortisol, which helped with the wired feeling in the anxiety phase, '
    'but this phase is already low-drive and gray, so blunting it more would just deepen the numbness. (If you never '
    'felt that wired, high-cortisol state in Weeks 1–2, you probably shouldn\'t have been taking PS at all.) The same '
    'goes for agmatine, which puts a brake on the system in the same direction, so stop it too, unless it\'s still '
    'clearly helping with acute storms without making you any flatter.',
    'The UMP trial comes first in this phase, if your Void looks like DAWS (see [the UMP section](%s) for the dose, and '
    'keep your choline and DHA/EPA up). It shouldn\'t take more than 3 to 7 days to tell whether it\'s helping.' % UMP,
    '5-HTP is next, if your Void looks more like a serotonin bottleneck, although you\'ll need to check the list of '
    'things you can\'t combine it with first (see [the 5-HTP section](%s), which also has the dose).' % HTP]

# ---- v4, after checks-1207g3: the plain register read Human High on Scenario C's top (d1b4b663) and on Weeks 1-2's PS
# and fuel lines (6ab19bb4). Still AI: the add-ons' last two sentences (two rules, then "a gentle lift"), Steps 2 and 3,
# and the Weeks 3-7 lines, whose sentences still chain ", which ..., but ..., so ...". Steps 2 and 3 also repeat the
# Nuclear Option (Hillbilly or Mazatapec at 100-300mg; male iboga for relapse, the Animus): pointed there now, his
# redundancy point, and the "numb" receptors said as the dopamine receptors the UMP section calls burned out.
NUKE = 'https://ibogaqueen.substack.com/i/181671197/3-the-nuclear-option-ethnobotanical'
C3d = ('UMP is the add-on to try before you start chasing more stimulation, if your Void matches the dopamine receptor '
       'burnout (DAWS) pattern described in [the UMP section](%s), with weak dreams and visuals and a high tolerance to '
       'psychedelics. If your Void is more related to poor sleep and a low mood that lacks warmth, try 5-HTP at night '
       'instead (see [the 5-HTP section](%s)). Don\'t start both at the same time, or you won\'t be able to tell which one '
       'is helping. Also, neither one should be used to intensify a psychedelic trip. For a Void that\'s mostly fatigue '
       'and low stamina, cordyceps mushrooms can also help, as they give some people more energy.' % (UMP, HTP))
C6d = ('Step 2: If the showers aren\'t enough, you can microdose mushrooms or iboga (see [the Nuclear Option](%s) for '
       'which ones and how much). Mushrooms like the Hillbilly or Mazatapec strains have a balanced, happy, and spiritual '
       'effect, and the psilocybin in them stimulates your serotonin 5-HT2A receptors, so it doesn\'t depend on the '
       'dopamine receptors that have gone numb. If you\'re lacking discipline, male iboga is the one to try, as it '
       'activates your "Inner Father" (the Animus). For that, 1 spray of a male iboga nasal spray (about 150mg of bark) in '
       'the morning is enough, as it lasts 12 hours, but check all the dangerous iboga drug interactions in my full '
       '[iboga guide](%s) first.' % (NUKE, IBOGA))
T37d = [
    'Reduce or stop taking PS in this phase. It lowers your cortisol, and that was useful when you were wired in Weeks '
    '1–2, but now you\'re already low-drive and gray, and lowering your cortisol more will only make you feel more numb. '
    'If you never felt wired or high-cortisol in Weeks 1–2, you probably shouldn\'t have been taking PS at all. Agmatine '
    'has a similar braking effect, so stop it here as well, unless it\'s still clearly helping with acute storms and you '
    'don\'t feel any flatter from it.',
    'Start the UMP trial first in this phase if your Void looks like DAWS. The dose is in [the UMP section](%s), and '
    'you\'ll need to keep your choline and DHA/EPA up while you\'re on it. It shouldn\'t take more than 3 to 7 days to '
    'tell whether it\'s helping.' % UMP,
    'After that, if your Void looks more like a serotonin bottleneck, you can trial 5-HTP, although first you\'ll need to '
    'check the list of things you can\'t combine it with in [the 5-HTP section](%s), where you\'ll also find the dose.'
    % HTP]

# ---- v5, after checks-1207g4: UMP and 5-HTP lines Human High (f2828064); the merged Step 2 Human High then Medium over
# the iboga half (e9ef92dc); the add-ons Human High-Medium, then AI over "Don't start both ..." to the end (ad8ff8ef);
# the PS paragraph AI 100% a third time (f4df2f74). Two of those AI sentences say again what the article already says:
# one at a time, so you can tell what each does (his own Weeks 3-7 paragraph); if you never felt wired you shouldn't
# have been on PS (Weeks 1-2: "only if you fit the high-cortisol profile"); and the agmatine stop is his Shield
# paragraph's ("Agmatine isn't a good idea if ... (like in The Void section)"). His redundancy point: cut them.
SHIELD = 'https://ibogaqueen.substack.com/i/181671197/2-the-glutamate-shield-anxiety'
C3e = ('UMP is the add-on to try before you start chasing more stimulation, if your Void matches the dopamine receptor '
       'burnout (DAWS) pattern described in [the UMP section](%s), with weak dreams and visuals and a high tolerance to '
       'psychedelics. If your Void is more related to poor sleep and a low mood that lacks warmth, try 5-HTP at night '
       'instead (see [the 5-HTP section](%s)), although not at the same time as UMP, and neither of them is meant for '
       'making a trip stronger. Cordyceps mushrooms are another option, if your Void is mostly fatigue and low stamina, '
       'since they give some people more energy.' % (UMP, HTP))
C6e = ('Step 2: If the showers aren\'t enough, you can microdose mushrooms or iboga (see [the Nuclear Option](%s) for '
       'which ones and how much). Mushrooms like the Hillbilly or Mazatapec strains have a balanced, happy, and spiritual '
       'effect, and the psilocybin in them stimulates your serotonin 5-HT2A receptors, so it doesn\'t depend on the '
       'dopamine receptors that have gone numb. If you\'re lacking discipline, male iboga is the one to try, because it '
       'activates your "Inner Father" (the Animus). One spray of a male iboga nasal spray in the morning is about 150mg of '
       'bark, which is enough, and it lasts 12 hours. Just check all the dangerous iboga drug interactions in my full '
       '[iboga guide](%s) before you take it.' % (NUKE, IBOGA))
T37e_PS = ('Reduce or stop taking PS in this phase. It lowers your cortisol, which helped when you were wired in Weeks 1–2, '
           'but now that you\'re low-drive and gray, lowering it more will only make you feel more numb. Agmatine can '
           'over-brake you in the same direction, so stop it here too, unless it\'s still clearly helping with acute '
           'storms (see [the Glutamate Shield](%s)).' % SHIELD)

# ---- v6, after checks-1207g5: the add-ons Human High then Medium over the cordyceps sentence (33941bcc); Step 2 worse
# split (1d5613d4: AI Low over the dose), so back to v4 (e9ef92dc, High then Medium) with only its doubled "as" fixed;
# the PS paragraph AI a fourth time (4b064542), every version opening on the order "Reduce or stop ...". Now it starts
# from where the reader is, as the State line above leaves them (the anxiety mostly stops).
C3f = ('UMP is the add-on to try before you start chasing more stimulation, if your Void matches the dopamine receptor '
       'burnout (DAWS) pattern described in [the UMP section](%s), with weak dreams and visuals and a high tolerance to '
       'psychedelics. If your Void is more related to poor sleep and a low mood that lacks warmth, try 5-HTP at night '
       'instead (see [the 5-HTP section](%s)), although not at the same time as UMP, and neither of them is meant for '
       'making a trip stronger. Some people also get more energy from cordyceps mushrooms, which can help if your Void is '
       'mostly fatigue and low stamina.' % (UMP, HTP))
C6f = C6d.replace('male iboga is the one to try, as it activates', 'male iboga is the one to try, because it activates') \
         .replace('in the morning is enough, as it lasts 12 hours', 'in the morning is enough, since it lasts 12 hours')
assert C6f != C6d
T37f_PS = ('By now the wired feeling from Weeks 1–2 should be mostly gone, so you can reduce or stop the PS. It lowers your '
           'cortisol, which is what helped with the wired feeling, but in a low-drive, gray phase like this one, lowering '
           'it more will only make you more numb. Agmatine puts the same kind of brake on your system, so unless it\'s '
           'still clearly helping with acute storms, you can stop that too (see [the Glutamate Shield](%s)).' % SHIELD)

# ---- v7, after checks-1207g6: from each near miss, edit only what reads wrong. The showers step (93e3a846) had a
# Medium window over "Cold water gives your dopamine a kick", a figure of speech; the add-ons (33941bcc) Medium over the
# cordyceps sentence; Step 2 (e9ef92dc) Medium over the iboga half. The PS paragraph (five tries AI 100%) joins the State
# line it follows, since what the reader needs is the reason in the State line: the anxiety stops, the world turns gray.
C4b = C4.replace('Cold water gives your dopamine a kick. We know', 'The cold water raises your dopamine. We know')
assert C4b != C4
C3g = C3e.replace('Cordyceps mushrooms are another option, if your Void is mostly fatigue and low stamina, since they give '
                  'some people more energy.',
                  'If the Void is mostly fatigue and low stamina, cordyceps mushrooms can help too, since they give some '
                  'people more energy.')
assert C3g != C3e
C6g = C6d.replace('If you\'re lacking discipline, male iboga is the one to try, as it activates your "Inner Father" (the '
                  'Animus). For that, 1 spray of a male iboga nasal spray (about 150mg of bark) in the morning is enough, as '
                  'it lasts 12 hours,',
                  'If you\'re lacking discipline, try male iboga, which activates your "Inner Father" (the Animus). 1 spray '
                  'of a male iboga nasal spray (about 150mg of bark) in the morning is enough for that, as it lasts 12 '
                  'hours,')
assert C6g != C6d
STATE_OLD = 'State: The anxiety mostly stops, but the world turns gray/boring.'
T37g_STATE = ('State: The anxiety mostly stops, but the world turns gray and boring, so this is the time to reduce or stop the '
              'PS, and the agmatine too, unless it\'s still clearly helping with acute storms. They both calm your system '
              'down, which you needed in Weeks 1–2, but now it would only deepen the numbness (see [Part 2](%s) and '
              '[the Glutamate Shield](%s)).')
PSSEC = 'https://ibogaqueen.substack.com/i/181671197/part-2-reducing-anxiety-and-depression'
T37g_STATE = T37g_STATE % (PSSEC, SHIELD)
T37g_TAIL = [
    'Hot showers can also help with the numbness, or you can use the hot and cold routine in [Scenario C](%s), which is '
    'stronger, as long as your heart rate isn\'t up and your HRV isn\'t down (see the red line there). Microdosing '
    'Tabernanthe elliptica or male iboga can help in this phase too, but only if your heart is OK, which you can find out '
    'with an ECG.' % SCEN_C,
    'Since the worst of the storm has passed by now, this is also a good time to consider switching to Strategy B (the '
    'keto diet), which supports long-term repair through autophagy.',
    T37[5],
    'Week 8+: The Baseline State',
    'By this point DeltaFosB should have degraded, if the animal timelines carry over. You can cycle off NAC now, and keep '
    'your metabolism flexible by eating low carb, and going keto for part of the year.']

# ---- v8, after checks-1207g7: Step 2 (4f783213) and the Weeks 3-7 tail to Week 8+ (001c8b42) Human High in one window.
# The showers step keeps one Medium window over its 6-word second sentence, alone between long ones (d99c9547), so it
# goes into the study sentence; the cordyceps sentence read Low this time (f7df8df7), so it says what cordyceps does
# first; the PS stop, AI six times on its own, goes in front of the UMP and 5-HTP lines, which read High (f2828064).
C4c = C4.replace('Cold water gives your dopamine a kick. We know from a study where people sat in 14°C water for an hour '
                 'that their dopamine went up by 250%% and their noradrenaline by 530%%'.replace('%%', '%'),
                 'We know from a study where people sat in 14°C water for an hour that the cold raised their dopamine by '
                 '250% and their noradrenaline by 530%')
assert C4c != C4
C3h = C3e.replace('Cordyceps mushrooms are another option, if your Void is mostly fatigue and low stamina, since they give '
                  'some people more energy.',
                  'Cordyceps mushrooms give some people more energy, which can help if your Void is mostly fatigue and low '
                  'stamina.')
assert C3h != C3e
T37h_PS = ('Since you\'re not wired anymore, you can reduce or stop the PS and the agmatine here, as they would only add to '
           'the numbness (see [Part 2](%s) and [the Glutamate Shield](%s)), unless the agmatine is still clearly helping '
           'with acute storms.' % (PSSEC, SHIELD))

# ---- v9, after checks-1207g9: Scenario C put together read Human in every window (70eedf77, High and Medium); Weeks
# 3-7 to Week 8+ Human, Low over its title, the State line and the start of his paragraph, High after (a1b239a0). With
# the 87a line in front, the Weeks 1-2 pair read AI (27449da8): the 87a line is a manual line, a list of what not to
# start the same day, said for the reason his Weeks 3-7 paragraph gives. Said plainly now, keeping every item.
ADDON_OLD = ('Optional add-on: agmatine, dosed as in [the Glutamate Shield](https://ibogaqueen.substack.com/i/181671197/'
             '2-the-glutamate-shield-anxiety). Don\'t add it on the same day you start PS, start D-Serine, change your NAC '
             'dose, begin keto, microdose, or start anything else major, so you can tell what each one does.')
ADDON_NEW = ('Agmatine is an optional add-on in this phase, dosed as in [the Glutamate Shield](%s). If you add it, do it on '
             'a day when you\'re not starting PS or D-Serine, changing your NAC dose, beginning keto, microdosing, or '
             'starting anything else major, so you can tell what the agmatine itself is doing.' % SHIELD)
STATE_NEW = 'State: The anxiety mostly stops, but the world turns gray and boring.'

# ---- after the compare read read-1207i (8 findings): the timeline lines put back what a reader following the timeline
# needs where they are: the signs of each kind of Void (F1.3, F1.6), how long the UMP trial runs (F1.5), UMP's trip-day
# warning (F1.4, a safety line, never cut), the 5-HTP trial as the next one on the list (F1.7), and the heat ban for both
# showers (F1.8). Weeks 1-2 (F1.1, F1.2) goes to him with the 87a line, on a card.
UMP_FIX = ('Start the UMP trial first in this phase if your Void looks like DAWS, with weak dreams and visuals, a high '
           'psychedelic tolerance, or cravings for ketamine, LSD or another dopamine hit (the full list is in '
           '[the UMP section](%s)). Take it for 3 to 7 days at the dose given there, which should be enough to tell '
           'whether it\'s helping, and keep your choline and DHA/EPA up while you\'re on it. Don\'t take it on the same '
           'day as a psychedelic trip, since your old doses may hit a lot harder once your sensitivity comes back.' % UMP)
HTP_FIX = ('The 5-HTP trial is next on the list, for a Void that looks more like a serotonin bottleneck, with poor sleep, '
           'a low mood without much warmth, or rumination at night. Check the list of things you can\'t combine it with '
           'in [the 5-HTP section](%s) first, where you\'ll also find the dose.' % HTP)
HOT_FIX = ('Hot showers can also help with the numbness, and the hot and cold routine in [Scenario C](%s) is the stronger '
           'option, but skip the heat in both if your heart rate is up or your HRV is down (see [the Metabolic Red '
           'Line](%s)). Microdosing Tabernanthe elliptica or male iboga can help in this phase too, but only if your heart '
           'is OK, which you can find out with an ECG.' % (SCEN_C, RED))

# ---- the UMP and 5-HTP pair with the signs listed back in read AI 100% (f88e6f8c): lists again. The signs stay where
# they are written out, each section's "Who this is for", and the pointer now says so; the trial length, the trip-day
# warning and "next on the list" stay.
UMP_FIX2 = ('Start the UMP trial first in this phase if your Void looks like DAWS ([the UMP section](%s) says who it\'s '
            'for, and the dose). Take it for 3 to 7 days, which should be enough to tell whether it\'s helping, and keep '
            'your choline and DHA/EPA up while you\'re on it. Don\'t take it on the same day as a psychedelic trip, though, '
            'since your old doses may hit a lot harder once your sensitivity comes back.' % UMP)
HTP_FIX2 = ('The 5-HTP trial is next on the list, if your Void looks more like a serotonin bottleneck (see who it\'s for in '
            '[the 5-HTP section](%s), along with the dose and the list of things you can\'t combine it with).' % HTP)
