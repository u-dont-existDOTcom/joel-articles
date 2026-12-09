"""Texts of round x1209d (2026-12-09, after his resume line of 01:57 UTC), pinned to ARTICLE-BEFORE-X1209D.md (578a3441).
His agmatine numbness paragraph (his, from x1123c) read AI Low 38 over "I wouldn't push through that signal ..." in the
boundary part (6e27e751); every try here is checked in that part, after what precedes it (lesson neuro-2026-12-09c)."""
import pathlib
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402,F401

A = (HERE / 'ARTICLE-BEFORE-X1209D.md').read_text(encoding='utf-8')
S1 = ("Agmatine can leave some folks flat and numb, according to reports online (although in the human studies we've only "
      "seen stomach problems), so stop it right away if you notice you're flatter or more depressed than before you started.")
S2 = ("I wouldn't push through that signal, because a few people say the numbness hung on for weeks after they quit, so it's "
      "not like one of those side effects that you'd only feel at first.")
S3 = ("Also stop if agmatine winds you up instead (more irritable, can't sleep), or you get dizziness, palpitations, nausea, "
      "loose stools or stronger cravings.")
NUMB = ' '.join([S1, S2, S3])
assert A.count(NUMB) == 1

# Way 62: name the reader's first urge (wait it out, since side effects often pass) and why it goes wrong here; his
# "I wouldn't push through" and his reason kept, his "not like one of those side effects you'd only feel at first" said
# as what the reader expects.
S2a = ("You might expect that to pass once your body gets used to agmatine, as a lot of side effects do, but I wouldn't push "
       "through it, because a few people say the numbness hung on for weeks after they quit.")
# The last sentence's "instead" said as what it is (the opposite reaction), and its two conditions each with "if".
S3a = ("Also stop if it does the opposite and winds you up (more irritable, can't sleep), or if you get dizziness, "
       "palpitations, nausea, loose stools or stronger cravings.")
# A causally different try: the urge and the order in one sentence, so the order isn't said twice (way 51), the
# condition's main clause answering it (way 65); S1's "so stop it right away" moves into that sentence.
S1b = ("Agmatine can leave some folks flat and numb, according to reports online (although in the human studies we've only "
       "seen stomach problems).")
S2b = ("If you notice you're flatter or more depressed than before you started, you might expect it to pass once your body "
       "gets used to agmatine, as a lot of side effects do, but I'd stop it right away instead of pushing through, because a "
       "few people say the numbness hung on for weeks after they quit.")
# From T1 (Human 0%, 03d901b9; the paragraph Medium 41, Low 41, Medium 24), what a reader could take two ways: "numb"
# (a body sensation, or feeling nothing) and "after they quit" (in an article on addiction, quitting a drug, or agmatine).
S1c = S1.replace("leave some folks flat and numb", "leave some folks emotionally flat and numb")
S2c = S2a.replace("after they quit.", "after they stopped taking it.")
# From T4 (Human 0%, 26bc9dff; S2 and S3 one Medium 67 window): "that" said as what it is, and "cravings" for what.
S2d = S2c.replace("You might expect that to pass", "You might expect the flatness to pass")
S3d = S3.replace("or stronger cravings.", "or stronger drug cravings.")
# From T5 (Human 0%, cb3691bf; only S2 below High, Medium 44): S2 named one thing two ways ("the flatness", "the
# numbness") and used "it" for two things ("push through it", the numbness; "stopped taking it", agmatine).
S2e = ("You might expect the numbness to pass once your body gets used to agmatine, as a lot of side effects do, but I "
       "wouldn't push through it, because a few people say it hung on for weeks after they stopped taking agmatine.")
# From T7 (Human 0%, 9dc46ece; S1 and S2 inside the High window, his S3 alone Medium 24): S3 is a list of reasons to stop
# with no tie to anything. T8 ties "winds you up" to the brake the paragraph before says agmatine is; T9 ties dizziness to
# blood pressure, his own reason elsewhere ("since it could lower that even more", question 86).
S3e = ("Also stop if agmatine does the opposite of the brake it's meant to be and winds you up (more irritable, can't sleep), "
       "or you get dizziness, palpitations, nausea, loose stools or stronger cravings.")
S3f = ("Also stop if agmatine winds you up instead (more irritable, can't sleep), or you get dizziness (it can lower your "
       "blood pressure), palpitations, nausea, loose stools or stronger cravings.")
TRIES = {
    'T1': ' '.join([S1, S2a, S3]),
    'T2': ' '.join([S1, S2a, S3a]),
    'T3': ' '.join([S1b, S2b, S3a]),
    'T4': ' '.join([S1c, S2c, S3]),
    'T4a': ' '.join([S1c, S2a, S3]),
    'T5': ' '.join([S1c, S2d, S3]),
    'T6': ' '.join([S1c, S2d, S3d]),
    'T7': ' '.join([S1c, S2e, S3]),
    'T8': ' '.join([S1c, S2e, S3e]),
    'T9': ' '.join([S1c, S2e, S3f]),
}


def article_with(p):
    return A.replace(NUMB, p)


def bound(t):
    ps = t.split('\n\n')
    i = [k for k, p in enumerate(ps) if p.startswith('My rule for now is to seek')][0]
    j = [k for k, p in enumerate(ps) if p.startswith('Uridine and 5-HTP are in this protocol')][0]
    return plain('\n\n'.join(ps[i:j]))


# s01 (x1209b's first part: the introduction and the disclaimers), read in be0abfbf: AI Low 30 over my DMSO "solvent ...
# straight through" sentence, Medium 23 over its ", since it can leach" sentence, Medium 37 and Low 22 over my potassium
# caution. Both paragraphs are mine (x1125a, x1126c).
DMSO_OLD = ("This protocol has you smell DMSO for anxiety and brain fog. It's a solvent that goes straight through your skin and "
            "lungs into your blood, and it can carry in whatever else is in the bottle or on your skin. So you should use 99.9% "
            "Pharmaceutical Grade DMSO, ideally in a glass bottle, since it can leach chemicals out of some plastics.")
# "straight through" is emphasis (his "straight into" tell); the purity follows from the carrying, so the tie is said
# ("That's why"); the ", since" tail made a "because" with DMSO named (the "it" could be the bottle).
DMSO_D1 = ("This protocol has you smell DMSO for anxiety and brain fog. DMSO is a solvent that soaks through your skin and the "
           "lining of your lungs into your blood, and it takes whatever else is in the bottle or on your skin along with it. "
           "That's why you want 99.9% Pharmaceutical Grade DMSO, in a glass bottle if you can get one, because DMSO can pull "
           "chemicals out of some plastics.")
K_OLD = ("than most people get, so consult a doctor first if you have kidney disease or heart conditions, or take a blood "
         "pressure drug that holds on to potassium. Those are the ACE inhibitors and ARBs, and with either kind, or with weak "
         "kidneys, potassium can build up in your blood.")
# The reason first, said as what happens (kidneys clear the extra; weak ones and these drugs don't), and why a heart
# condition is on the list (too much potassium throws off the heart's rhythm); then whom it's for and what to do.
K_K1 = ("than most people get. Healthy kidneys clear out the extra, but weak kidneys can't keep up, and blood pressure drugs "
        "that hold on to potassium (the ACE inhibitors and ARBs) slow that clearing down too, so potassium can build up in "
        "your blood and throw off your heart rhythm. If you have kidney disease or a heart condition, or take one of those "
        "drugs, check with a doctor first.")
assert A.count(DMSO_OLD) == 1 and A.count(K_OLD) == 1


def s01(t=None):
    t = t or A
    ps = t.split('\n\n')
    j = [k for k, p in enumerate(ps) if p.startswith("If you take lion's mane")][0]
    i = 1 if ps[0].strip() == '![image 1]' or plain(ps[0]).strip() == 'image 1' else 0
    return plain('\n\n'.join(ps[i:j]))


# Round x1209e (2026-12-09, after his "Réessayez avec le navigateur intégré" of 12:35 UTC): the next try at s01's two
# cautions, by his way 62 and his W-LMA-WHO note ("pangram likes it because it's engaging the reader, saying something
# depending on them"): what the carrying means for the reader's own bottle and hands, said before what to buy; the
# potassium caution modelled on his own Shield sentence (W-P73), with the reason the heart condition is on the list.
DMSO_E1 = ("This protocol has you smell DMSO for anxiety and brain fog. DMSO gets through your skin and lungs into your blood, "
           "and it brings along anything mixed into it or sitting on your skin, so if your bottle isn't pure, or you've got "
           "lotion on your hands or nose, that goes into your blood too. You'll want 99.9% Pharmaceutical Grade DMSO, then, "
           "ideally in a glass bottle, since DMSO can leach chemicals out of some plastics.")
K_K2 = ("than most people get, so if you have kidney disease or take a blood pressure drug that holds on to potassium, like an "
        "ACE inhibitor or an ARB, ask your doctor first, since in both cases potassium can build up in your blood. Ask too if "
        "you have a heart condition, since too much potassium in your blood can throw off your heart rhythm.")

# From E1 (beb4a2eb: "You'll want 99.9% ..." now inside High 111; AI Medium 46 left on "DMSO gets through ... brings along
# ... that goes into your blood too"): DMSO was the one doing things (his W-COG-SEC note: Pangram reads a thing doing what
# a person does like an abstract agent), "into your blood" was said twice, and "lotion on your hands" said again what the
# washing sentence says. The reader is the one who takes things in, and the lotion is left to the washing sentence.
DMSO_E2 = ("This protocol has you smell DMSO for anxiety and brain fog. When you smell it, you also take in whatever else is in "
           "the bottle or on your skin, because DMSO carries other things through your skin and lungs into your blood. You'll "
           "want 99.9% Pharmaceutical Grade DMSO, then, ideally in a glass bottle, since DMSO can leach chemicals out of some "
           "plastics.")
# From K2 (ec03e736: the potassium caution one Medium 73, no Low): two ", since" tails, and the heart condition in a
# sentence of its own; one sentence names all three cases and the one reason that covers them.
K_K3 = ("than most people get, so if you have kidney disease or a heart condition, or take a blood pressure drug that holds "
        "on to potassium, like an ACE inhibitor or an ARB, ask your doctor first, because potassium can build up in your blood "
        "and throw off your heart rhythm.")
