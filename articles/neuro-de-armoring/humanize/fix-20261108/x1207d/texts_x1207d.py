"""Round x1207d (2026-12-07, his answers of 17:24 UTC): 82a, 83 (his DMSO fix), 84a."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
LU = 'https://pubmed.ncbi.nlm.nih.gov/11421595/'
RL = 'https://doi.org/10.1111/j.1749-6632.1967.tb34937.x'
B_ = 'https://ibogaqueen.substack.com/i/181671197/b-the-overheating-cpu-glutamate-excitotoxicity'
T_ = 'https://ibogaqueen.substack.com/i/181671197/part-5-the-timeline-the-8-week-path'

P86_OLD = (HERE.parent / 'x1207c' / 'P86-AS-IT-STANDS.md').read_text(encoding='utf-8').strip()
# 83: his words, with the two citations linked as in the article
HIS_PLAIN = ("DMSO (99.9%): Smell it, as in the Fog table below. We know from rat studies that at a concentration of 0.5 to "
             "1.5%, DMSO quickly turned down the glutamate signaling coming through the NMDA and AMPA receptors, and reduced "
             "the amount of calcium they let in. Those brain cells ended up surviving the excess glutamate that would "
             "normally kill them (Lu & Mattson, 2001). DMSO also calms anxious people, as Ramírez & Luza found in 1967, "
             "when they injected it into the muscles of 42 psychiatric inpatients in Lima, nine of them with severe anxiety "
             "or obsessive-compulsive disorder. The anxious ones said they felt calm from the first doses, and the acute "
             "cases went home sooner than 16 patients with similar diagnoses who got the usual treatments of the time, such "
             "as electroshock, insulin comas and tranquilizers, although there was no placebo, and the patients they were "
             "compared with weren't picked at random.")
P86 = HIS_PLAIN.replace("(Lu & Mattson, 2001)", "([Lu & Mattson, 2001](" + LU + "))").replace(
    "as Ramírez & Luza found", "as [Ramírez & Luza](" + RL + ") found")

# 82a: the three Void Bridge lines out of the Glutamate Shield; cordyceps to Scenario C's add-ons line
VB_OLD = ["The Void Bridge (Apathy / DAWS-pattern Void):Cordyceps mushrooms: A gentle vitality tool for some people, "
          "especially when the Void is mostly fatigue and low respiratory/mitochondrial drive.",
          "Uridine Monophosphate: The more targeted option when the Void looks like dopamine-receptor burnout: low dreams, "
          "low visuals, high psychedelic tolerance, dopamine-agonist withdrawal history, or ketamine/LSD chasing. Use UMP "
          "as a 3–7 day morning trial with choline + DHA/EPA in place. Do not take it on the same day as a psychedelic "
          "trip.",
          "5-HTP: Not a dopamine tool. Use only when the parallel problem looks like low serotonin / poor sleep / TPH2 "
          "bottleneck. Do not combine with serotonergic medications, ayahuasca/harmalas, iboga, MDMA, DXM, or tramadol."]
ADDON_OLD = ("First-Line Void Add-Ons: If the Void has a DAWS / D2-D3 burnout flavor, trial UMP before chasing more "
             "stimulation. If the Void is mainly sleep + serotonin bottleneck, trial 5-HTP at night. Do not start both "
             "together, and do not use either to force stronger psychedelic effects.")
ADDON = ADDON_OLD + " If the Void is mostly fatigue and low stamina, cordyceps mushrooms give some people a gentle lift."

# 84a: zinc and L-serine after the magnesium line
MAG = 'Magnesium Glycinate: 400mg (Night). *The "Plug" for the anxiety channel.*'
ZINC = ("Zinc and L-Serine: the other two pieces of [The Lock and The Repair](" + B_ + "), taken with the magnesium. The "
        "[timeline](" + T_ + ") says which zinc, how much of each, and the copper to take with the zinc.")


# Minimal pairs on his fix (memory, his rule: when he puts his words in, run minimal pairs to learn what did what).
# Each puts back one piece of my d14 into his paragraph.
PAIRS = {
    'mp1': ('my claim line before the study, his "We know from rat studies that" out',
            "We know from rat studies that at a concentration of 0.5 to 1.5%, DMSO",
            "It quiets glutamate right at its receptors, at least in rat brain cells in a dish: at a concentration of 0.5 to 1.5%, DMSO"),
    'mp2': ('"at 0.5 to 1.5%" back for "at a concentration of 0.5 to 1.5%"',
            "at a concentration of 0.5 to 1.5%", "at 0.5 to 1.5%"),
    'mp3': ('"and the calcium they let in" back, hanging on "turned down"',
            "and reduced the amount of calcium they let in", "and the calcium they let in"),
    'mp4': ('"It also kept glutamate from killing the cells" back',
            "Those brain cells ended up surviving the excess glutamate that would normally kill them",
            "It also kept glutamate from killing the cells"),
    'mp5': ('"It\'s calmed anxious people too" back for "DMSO also calms anxious people"',
            "DMSO also calms anxious people", "It's calmed anxious people too"),
}
def pair(k):
    _, a, b = PAIRS[k]
    assert HIS_PLAIN.count(a) == 1
    return HIS_PLAIN.replace(a, b)


# checks-1207d1: all five pairs Human High in one window (57a627aa, 8e269bf9, 050eab49, e2afee6e, bd06d3df): no single
# change of his carries it, and none of mine put back pulls it down. From the other side, my d14 (bbcd03ac: Low over the
# rat sentence and the 1967 sentence, Medium between) with one piece of his put in:
import sys as _s
_s.path.insert(0, str(HERE.parent / 'x1207c'))
import texts_x1207c as C  # noqa: E402
D14 = C.d14()
def into_d14(k):
    if k == 'in1':   # his evidence frame for my claim line, the rest of the rat sentence as in d14
        return D14.replace("It quiets glutamate right at its receptors, at least in rat brain cells in a dish: at 0.5 to 1.5%, DMSO",
                           "We know from rat studies that at 0.5 to 1.5%, DMSO")
    if k == 'in4':   # his outcome sentence for mine
        return D14.replace("It also kept glutamate from killing the cells", "Those brain cells ended up surviving the excess glutamate that would normally kill them")
    if k == 'in14':  # his whole rat part (frame, concentration, signaling, calcium verb, outcome), my 1967 tie
        return HIS_PLAIN.replace("DMSO also calms anxious people", "It's calmed anxious people too")
    raise KeyError(k)
