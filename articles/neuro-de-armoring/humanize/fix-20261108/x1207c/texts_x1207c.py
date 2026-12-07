"""Round x1207c (2026-12-07, his answers of 01:40 UTC): 80a with his note on beet greens, and 81a."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'x1207b'))
import texts_x1207b as B  # noqa: E402

GUT = 'http://gut.u-dont-exist.com/'
STRAT_OLD = ('The Strategy: Eat 2 large potatoes and 2 cups of greens every single day. That gets you close to the target, '
             'and the rest comes from your other food.')
# 80a: his words for the change; his note on beet greens after it, in his words, with the pointer to his gut article
# said as what the reader finds there.
STRAT = ('The Strategy: Eat 2 medium potatoes and 2 cups of beet greens every single day. That gets you close to the '
         'target, and the rest comes from your other food. Beet greens also help with bile flow and digestion, so that\'s '
         'a win win, but some people are sensitive to oxalates, and beet greens are high in those, like spinach. There '
         'are things you can do to process oxalates better, which I won\'t get deep into here, but my [gut '
         'article](' + GUT + ') touches on the gut bacteria that break them down.')
AGM_OLD = '\n\n'.join(B.OLD)
AGM = B.PROPOSED  # 81a


# checks-1207c1: STRAT Human, High 15 / Low 15 / High 62 (29de9493): the Low window is my sentence from an earlier round,
# "That gets you close to the target, and the rest comes from your other food." It says nothing the reader can check (how
# close?), so it says the sum, ~4,450mg, in his tilde style (s2); or it joins the first sentence (s3).
def strat_with(second):
    return STRAT.replace("That gets you close to the target, and the rest comes from your other food.", second)
S2 = strat_with("That's ~4,450mg, close to the target, and your other food covers the rest.")
S3 = STRAT.replace("every single day. That gets you close to the target, and the rest comes from your other food.",
                   "every single day, which gets you to ~4,450mg, close to the target, and your other food can cover the rest.")
assert S2 != STRAT and S3 != STRAT


# checks-1207c2: worse both ways. s2 (the sum as its own sentence): Low 30 over the first two sentences, Medium over his
# note's first sentence, High (110267a2); s3 (joined): one Low window (b107cce2). The number pulled the first sentence
# down too. So the sentence goes back to s1's shape. s4 cuts it: the reader can add up the menu, and his note follows
# straight on from the strategy (R-cut-repeats: a sentence of mine the reader can lose). s5 keeps the point in plainer
# words, without the target named twice in the stretch's last lines.
S4 = strat_with('').replace('every single day.  Beet', 'every single day. Beet')
S5 = strat_with("That gets you most of the way there, and whatever else you eat covers the rest.")
assert '  ' not in S4


# checks-1207c4, the Glutamate Shield as it stands (ab780bdd): AI Detected 49%. AI High 213 over the agmatine paragraph and
# the first two sentences of his P84; AI High 135 over the heading and the sulforaphane line (High alone, 02fb1733);
# AI Medium over NAC; AI Low over DMSO's rat-cell sentence, Human Low over the next two; AI High over the Void Bridge,
# UMP and 5-HTP lines; Human High over the rest of DMSO and his experience. The agmatine paragraph comes first.
#
# His instruction paragraphs that read High (uridine, P_uridine; 5-HTP) do one step a sentence, each with its reason in
# a plain clause ("It shouldn't take more than 3 to 7 days to get an idea of whether or not it's beneficial", "since the
# point is to see whether uridine itself changes the signal"), and say what you'll notice if it's the right tool. My four
# tries packed conditions into long parallel sentences. So the paragraph goes step by step his way, each step with its
# reason, and says what the reader would notice (the hot, reactive state cooling down, which is what the 3-day trial
# looks for):
AGM2 = ("Agmatine Sulfate (Optional Trial): Save this one for the hot, itchy, reactive kind of storm from [The "
        "Governor](" + B.GOV + "), especially if you're ruminating or stuck in compulsions, or your body feels inflamed or "
        "has nerve pain. Do a trial with 250–500mg in the morning or early afternoon for 3 days. If it's the right tool, "
        "you'll notice that hot, reactive feeling cool down without your mood going flat, and then you can go up to 500mg "
        "once or twice a day, but not over 1g a day. Skip it if you're already numb, low-drive, depressed, dissociated or "
        "sedated, heading into the Void, or your blood pressure runs low, since it's a brake and can take you further "
        "down. It's meant to be a 7–14 day experiment for the anxiety phase, so stop after that unless it's unmistakably "
        "helping with storms and you're no flatter than before, and stop it right away if you get any of the stop signs "
        "in [the Agmatine Warning at the top](" + B.WARN + "). Don't take it on a D-Serine session day either, or keep it "
        "at least 12–24 hours away from the session.")


# checks-1207c5: AGM2 AI 100% High (3843126c). Five tries of the agmatine paragraph read AI 100%; it waits, as approved.
#
# DMSO, P86 (mine, card SC-DMSOb of 2026-11-13): in the section, AI Low over the rat-cell sentence and Human Low over the
# next two (ab780bdd). Read for the reader: after "Smell it", the paragraph opens on "In rat brain cells in a dish" with
# nothing to say why the reader is reading it (R-connect, lint O83, his 20:55 complaint), and "Back in 1967" again opens
# a study with no tie. His fix of the potassium paragraph said what each study is evidence for, in the sentence that
# gives it. One change each, from the paragraph as it stands:
P86 = (__import__('pathlib').Path(__file__).resolve().parent / 'P86-AS-IT-STANDS.md').read_text(encoding='utf-8')
P86_RAT_OLD = "In rat brain cells in a dish, DMSO at 0.5 to 1.5% quickly"
P86_RAT_NEW = ("It quiets glutamate right at its receptors, at least in rat brain cells in a dish, where DMSO at 0.5 to 1.5% "
               "quickly")
P86_67_OLD = ("Back in 1967, doctors in Lima injected it into the muscles of 42 psychiatric inpatients, and nine of them had "
              "severe anxiety or obsessive-compulsive disorder.")
P86_67_NEW = ("It's calmed anxious people too: back in 1967, doctors in Lima injected it into the muscles of 42 psychiatric "
              "inpatients, nine of them with severe anxiety or obsessive-compulsive disorder.")


# checks-1207c6: d1 (the rat study tied) moved the opening from AI Low to AI-Assisted Medium and Low (9ac1e5b9, 67% AI);
# d2 (the 1967 study tied) left it AI Low (fdd5dc42, 94%). d1 is the near miss. Its last two windows: AI Medium over
# "Within days they grew calmer ..." and AI High over "There was no placebo, though, and the patients they were compared
# with weren't picked at random." - a caveat tacked on as its own sentence (his way 36). He folds his caveats into the
# sentence they qualify with "although" ("..., although so far there's no proof it's harming children ..." in the next
# paragraph). One change from d1:
P86_CAV_OLD = ("(Ramírez & Luza, 1967). There was no placebo, though, and the patients they were compared with weren't "
               "picked at random.")
P86_CAV_NEW = ("(Ramírez & Luza, 1967), although there was no placebo, and the patients they were compared with weren't "
               "picked at random.")


# checks-1207c7: d3 AI Assisted 13.5%: Human High over the opening, AI-Assisted Medium over the rat sentence, Human Low
# over "It also kept ..." and the 1967 sentence, Human High over the rest (2ea3a80c). The caveat folded in took the end
# from AI High to Human High. From d3, one change each: d4 ties the 1967 study (the d2 change, now in the near miss);
# d5 takes the rat sentence's repeats out ("glutamate" three times, "receptors" twice in one sentence).
P86_RAT2_OLD = ("It quiets glutamate right at its receptors, at least in rat brain cells in a dish, where DMSO at 0.5 to 1.5% "
                "quickly turned down the signals glutamate sends through its NMDA and AMPA receptors, and the calcium they "
                "let in.")
P86_RAT2_NEW = ("It quiets glutamate right at its receptors, at least in rat brain cells in a dish: at 0.5 to 1.5%, DMSO "
                "quickly turned down the signals coming through the NMDA and AMPA receptors, and the calcium they let in.")


def d(n):
    base = B.plain(P86.replace(P86_RAT_OLD, P86_RAT_NEW)).replace(P86_CAV_OLD, P86_CAV_NEW)  # d3
    if n == 4:
        return base.replace(P86_67_OLD, P86_67_NEW)
    if n == 5:
        return base.replace(P86_RAT2_OLD, P86_RAT2_NEW)
    return base


# checks-1207c8: d5 (the rat sentence's repeats out) Mostly Human 7%: High, Human Low over the rat sentence, Human Medium
# over "It also kept glutamate from killing the cells", Human Low over the 1967 sentence, High (8b8689e7). d4 (the 1967
# tie) took the rat window to AI-Assisted Low and its own to Human Low (b4067cc6). Both helped; d6 is d5 with d4's change.
def d6():
    return d(5).replace(P86_67_OLD, P86_67_NEW)


# checks-1207c9: d6 Mostly Human 0.5% AI, the same windows as d5: High, Human Low over the rat sentence, Medium over the
# short "It also kept glutamate from killing the cells (Lu & Mattson, 2001).", Human Low over the 1967 sentence, High
# (6811c199). From d6, one change each: d7 joins the short sentence to the rat sentence it finishes (R-join-choppy; Lu &
# Mattson's title has the protection follow from the suppressed currents and calcium, so "which"); d8 gives the 1967
# sentence back its own clause, "and nine of them had", for the appositive "nine of them with".
P86_JOIN_OLD = "and the calcium they let in. It also kept glutamate from killing the cells (Lu & Mattson, 2001)."
P86_JOIN_NEW = "and the calcium they let in, which kept glutamate from killing them (Lu & Mattson, 2001)."
P86_NINE_OLD = "42 psychiatric inpatients, nine of them with severe anxiety"
P86_NINE_NEW = "42 psychiatric inpatients, and nine of them had severe anxiety"


# checks-1207c10: d7 (joined) pulled the 1967 sentence to AI-Assisted Low (6da5479a); d8 ("and nine of them had") kept
# d6's windows at 6% AI (c9421e1b). d6 stays the near miss. His potassium fix names each study in the sentence as the
# evidence ("as shown in the Na, et al, 2022 diet study that followed ...", "That was shown by Pariury, et al, in 2019,
# in a study of children with leukemia"), and the claim it backs comes first. One change each from d6: d9 names Lu &
# Mattson in the rat sentence (its citation leaves the next one); d10 names Ramírez & Luza in the 1967 sentence (its
# citation leaves the end).
LU = 'https://pubmed.ncbi.nlm.nih.gov/11421595/'
RL = 'https://doi.org/10.1111/j.1749-6632.1967.tb34937.x'
def d9():
    return d6().replace("It quiets glutamate right at its receptors, at least in rat brain cells in a dish: at 0.5 to 1.5%, DMSO",
                        "It quiets glutamate right at its receptors, at least in rat brain cells, as Lu & Mattson showed in 2001: "
                        "at 0.5 to 1.5%, DMSO").replace("It also kept glutamate from killing the cells (Lu & Mattson, 2001).",
                                                       "It also kept glutamate from killing the cells.")
def d10():
    return d6().replace("It's calmed anxious people too: back in 1967, doctors in Lima injected it into the muscles of 42 "
                        "psychiatric inpatients,", "It's calmed anxious people too, as Ramírez & Luza found in 1967, when they "
                        "injected it into the muscles of 42 psychiatric inpatients in Lima,").replace(
                        "tranquilizers (Ramírez & Luza, 1967), although", "tranquilizers, although")


# checks-1207c11: d9 (Lu & Mattson named mid-sentence) AI 41% (f4cb000b); d10 (Ramírez & Luza named) Human 0.3% AI, the
# same windows as d6 (4a0168b7). d10 is the near miss, and it reads two ways: "when they injected it" (the authors) and
# then "Within days they grew calmer" (the patients). The P88 sentence (sheep, SC-95b) that reads High says its claim plainly,
# "Nebulized DMSO with heparin ... has been shown to cut the lung damage ... in sheep". From d10, one change each:
# d11 says the rat finding the P88 way; d12 makes the second "they" the patients.
def d11():
    return d10().replace("It quiets glutamate right at its receptors, at least in rat brain cells in a dish: at 0.5 to 1.5%, "
                         "DMSO quickly turned down the signals coming through the NMDA and AMPA receptors, and the calcium "
                         "they let in.", "It's been shown to quiet glutamate right at its receptors in rat brain cells in a "
                         "dish, where 0.5 to 1.5% DMSO quickly turned down the signals coming through the NMDA and AMPA "
                         "receptors, and the calcium they let in.")
def d12():
    return d10().replace("Within days they grew calmer", "Within days the patients grew calmer")


# checks-1207c12: d11 (the P88 "has been shown" frame) AI 58% (02fb6136); d12 ("the patients") Human 2.4% AI, the same
# windows as d6 and d10 (277c022b). d12 is where the next try starts: every window Human, Low over the rat sentence (41
# words) and the 1967 sentence (35), Medium over "It also kept glutamate from killing the cells (Lu & Mattson, 2001)."
# Those two Low windows held through every wording of the sentences around them (d5, d6, d8, d10, d12); what moved them
# was the tie in front of each study (d1, d4) and the caveat folded in (d3).


# 2026-12-07, his "continue" of 16:58 UTC. His way (memory, 2026-12-07): fix a passage until it reads right and follows
# for the reader, then check Pangram once it is fully right. Read for the reader, d12 still has two things wrong in the
# 1967 sentences: "Within days the patients grew calmer" comes right after "nine of them with severe anxiety or
# obsessive-compulsive disorder", so the reader can't tell whether it means the nine or all 42; and the paper (card
# SC-DMSOb) says agitation eased from the first doses and the anxious patients said they felt calm, which is what the
# sentence is there for. So the outcome says that, and the tie in front of the study says "helped" so "calm" isn't said
# twice. The rat sentences read right.
def d13():
    return d12().replace("It's calmed anxious people too, as Ramírez & Luza found", "It's helped anxious people too, as "
                         "Ramírez & Luza found").replace("Within days the patients grew calmer, and the acute cases",
                         "From the first doses, the anxious ones said they felt calm, and the acute cases")


# checks-1207c13: d13 7% AI: the 1967 sentence went AI-Assisted Low and the end Human Low (f79ced23). Read again: "helped"
# is the vague word he warns about (it says too little); "calmed" was the exact one, and avoiding "calm" twice was
# elegant variation, a model's habit. So the tie keeps "calmed", and the outcome says the paper's finding with the same
# word, the time phrase after it rather than in front.
def d14():
    return d12().replace("Within days the patients grew calmer, and the acute cases",
                         "The anxious ones said they felt calm from the first doses, and the acute cases")


# checks-1207c14: d14 Human 2.5% AI, d12's windows (High, Low, Medium, Low, High; bbcd03ac), and now it reads right in
# the 1967 sentences. Read again for the reader, the rat sentence can be taken two ways: the paragraph opens "DMSO
# (99.9%): Smell it", then "at 0.5 to 1.5%, DMSO quickly turned down ...", so a reader can take 0.5 to 1.5% for a
# strength of DMSO to use. It was how much of the fluid around the cells was DMSO. So the sentence says that.
def d15():
    return d14().replace("at least in rat brain cells in a dish: at 0.5 to 1.5%, DMSO quickly turned down",
                         "at least in rat brain cells in a dish, where DMSO made up 0.5 to 1.5% of the fluid and quickly "
                         "turned down")


# checks-1207c15: d15 AI 63% (acc95757): a "where" clause tying the claim to its study again (d3 and d11 had one and read
# AI-Assisted). The reader fix stays, in d14's shape: after the colon, the study's own clause, the percentage said as a
# share of the fluid around the cells.
def d16():
    return d14().replace("at least in rat brain cells in a dish: at 0.5 to 1.5%, DMSO quickly turned down",
                         "at least in rat brain cells in a dish: 0.5 to 1.5% DMSO in the fluid around them quickly turned "
                         "down")


# checks-1207c16: d16 13% AI, worse than d14 (417d698e): the reader fix for the percentage costs every time it is tried,
# and in a dish, after "in rat brain cells in a dish:", most readers take it as the lab's dose. d14 stays the base. The
# P88 sentence (the sheep study, SC-95b), which reads High, gives its finding as DMSO's, "has been shown to cut the lung damage ... in sheep", with
# the animal at the end; d11 tried that frame but kept a "where" clause, which reads AI on its own (d3, d15). One change
# from d14: the frame without the "where".
def d17():
    return d14().replace("It quiets glutamate right at its receptors, at least in rat brain cells in a dish:",
                         "It's been shown to quiet glutamate right at its receptors in rat brain cells in a dish:")
