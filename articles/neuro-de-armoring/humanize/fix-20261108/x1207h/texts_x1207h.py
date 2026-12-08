"""His answers of 2026-12-08 00:52 UTC to the cards of x1207g (ANSWERS-X1207G-20261208-0052.json), as they go into the
article: his words exactly as he sent them (Pangram: SC 15c82597, W12 414e1b6d, W37 d92b65dd, each Human High in one
window), with the article's links put back on the words that carried them, and two obvious corrections: "your have" to
"you have", and his "The Fix: / Step 1: / While many people ..." laid out as the article's other steps are ("The Fix:" on
its own line, then "Step 1: While many people ...").
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'x1207g'))
import texts_x1207g as G  # noqa: E402

SEC_C, UMP, HTP, RED, IBOGA, NUKE, SHIELD = G.SEC_C, G.UMP, G.HTP, G.RED, G.IBOGA, G.NUKE, G.SHIELD
SRAMEK, NAUMANN, SYS, SEBA, MUSIC = G.SRAMEK, G.NAUMANN, G.SYS, G.SEBA, G.MUSIC
PART2 = 'https://ibogaqueen.substack.com/i/181671197/part-2-reducing-anxiety-and-depression'
plain = G.plain

# ---- Scenario C: the whole block after its heading, as it stands
SC_OLD = G.C_OLD
SC = [
    'Symptoms: If you feel numb, bored, or you have the urge to relapse, those can all be related to DeltaFosB still '
    'holding the armor in place (see [section C](%s)), which can leave you feeling "dead" inside.' % SEC_C,
    'The Fix:',
    'Step 1: While many people feeling like this will tend to reach for a stimulant (even a healthy one like cordyceps '
    'mushrooms), UMP is the add-on to try first, if your Void matches the dopamine receptor burnout (DAWS) pattern '
    'described in [the UMP section](%s), with weak dreams and visuals and a high tolerance to psychedelics. If your Void '
    'is more related to poor sleep and a low mood that lacks warmth, try 5-HTP at night instead (see [the 5-HTP '
    'section](%s)), although not at the same time as UMP.' % (UMP, HTP),
    'Step 2: Take a shower as hot as you can safely handle for 3 minutes, then turn it to max cold for 1 minute, and do '
    'that 3 times, always ending on cold. We know from a study where people sat in 14°C water for an hour that the cold '
    'raised their dopamine by 250% and their noradrenaline by 530% ([Šrámek, et al, 2000](' + SRAMEK + ')), and a minute '
    'of cold is a smaller dose of the same thing. Heat seems to lift a low mood too, since in a small trial, depressed '
    'people who took 40°C baths twice a week were less depressed within 2 weeks than people given a sham treatment '
    '([Naumann, et al, 2017](' + NAUMANN + ')).',
    'But if your heart rate is above your usual resting rate, or your HRV is down, skip the heat and stay with '
    'lukewarm-to-cold until your heart rate is back down to your usual resting rate, and under 90 BPM. Heat raises your '
    'heart rate the way exercise does, and that can reinforce the armor (see [the Metabolic Red Line](%s)).' % RED,
    'Step 3: If the showers aren\'t enough, you can microdose mushrooms or iboga (see [the Nuclear Option](%s) for which '
    'ones and how much). Mushrooms like the Hillbilly or Mazatapec strains have a balanced, happy, and spiritual effect, '
    'and the psilocybin in them stimulates your serotonin 5-HT2A receptors, so it doesn\'t depend so much on the dopamine '
    'receptors that have gone numb. If you\'re lacking discipline, try male iboga, which activates your "Inner Father" '
    '(the Animus). 1 spray of a male iboga nasal spray (about 150mg of bark) in the morning is enough for that, as it '
    'lasts 12 hours, but check all the dangerous iboga drug interactions in my full [iboga guide](%s) first.'
    % (NUKE, IBOGA)]

# ---- Weeks 1-2: the 87a line, the PS line and the fuel line, as they stand
W12_OLD = (G.ADDON_OLD + '\n\n' + G.T12_OLD.split('\n\nRescue:')[0])
W12 = [
    'Agmatine is an optional add-on in this phase, dosed as in [the Glutamate Shield](%s). If you add it, do it on a day '
    'when you\'re not starting any of the other suggestions, so you can tell what the agmatine itself is doing.' % SHIELD,
    'BHB salts (Strategy A) are for the brain fog at the beginning. If you\'re the high-cortisol type, start with the PS '
    'by itself, and add the salts once you know how the PS is affecting you. Otherwise, take PQQ along with the salts '
    'from the start.',
    'If PS leaves you feeling flat, or even more wired, that\'s a sign you\'re probably not mainly suffering from '
    'high-cortisol, or for whatever reason you just don\'t respond to PS, so drop it.']

# ---- Weeks 1-2's rescue line: his "let's change the fire to"
RESCUE_OLD = ('Rescue: "The Fire" + [Systema breathing](%s) + [Chantress Seba](%s) or other [music](%s) + Tetris/Color '
              'Path for acute attacks.' % (SYS, SEBA, MUSIC))
RESCUE_HIS = RESCUE_OLD.replace('"The Fire"', 'DMSO (or niacin if you can handle the heat flush)')

# ---- Weeks 3-7: the PS stop and the UMP and 5-HTP lines, as they stand
W37_OLD = G.T37_OLD.split('\n\nHot showers for the numbness')[0].split('State: The anxiety mostly stops, but the world turns gray/boring.\n\n')[-1]
W37 = [
    'If you\'re not wired anymore, you can reduce or stop the PS and the agmatine here, as they would only add to the '
    'numbness (see [Part 2](%s) and [the Glutamate Shield](%s)). You can still take either as needed for acute emotional '
    'storms.' % (PART2, SHIELD),
    'Start the UMP trial first in this Void phase if you have DAWS symptoms ([the UMP section](%s) says who it\'s for, and '
    'the dose). 3 to 7 days of UMP should be enough to tell whether it\'s helping. It needs choline and DHA/EPA to work, '
    'so supplement those while you\'re on it. Keep in mind that your old dose of psychedelics may hit a lot harder if UMP '
    'is what your receptors needed to work correctly, so be careful to start low at first.' % UMP,
    'On the other hand, if your Void phase looks more like a serotonin bottleneck, you can trial 5-HTP at this point (see '
    'who it\'s for in [the 5-HTP section](%s), along with the dose and the list of things you can\'t combine it with).'
    % HTP]

