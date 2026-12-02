"""Section B ("The "Overheating" CPU") of Part 1: the six paragraphs LEFT.md lists, as the article has them (OLD, read
from HUMANIZED-SO-FAR.md at 37412b93 and kept in OLD-X1201A.json so they don't move once one goes in) and my sense-pass
versions (NEW), with why each changed (WHY).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/texts_x1201a.py   (writes OLD-X1201A.json the first time)
"""
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
OLDF = HERE / 'OLD-X1201A.json'
STARTS = {'p27': 'The Problem: Glutamate is', 'p28': 'The Mechanism: When glutamate', 'p29': 'The Secondary Signal Dial',
          'p30': 'D-serine may help therapy', 'p31': 'The Fix: The Brake (NAC)', 'p32': 'The Lock (Zinc/Magnesium)',
          'p33': 'The Repair (L-Serine)', 'p34': 'The Governor (Agmatine)', 'p35': 'Important conflict: do not'}


def _old():
    if OLDF.exists():
        return json.loads(OLDF.read_text(encoding='utf-8'))
    blocks = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8').split('\n\n')
    out = {}
    for k, s in STARTS.items():
        hit = [b for b in blocks if b.startswith(s)]
        assert len(hit) == 1, k
        out[k] = hit[0]
    OLDF.write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    return out


OLD = _old()

L_WOL = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC23961'
L_MAT = 'https://jamanetwork.com/journals/jamapsychiatry/fullarticle/2599177'
L_SMI = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3747985'
L_MOR = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC1413952'
L_JAL = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6333211'
L_AMI = 'https://pubmed.ncbi.nlm.nih.gov/21504727/'
L_SHIELD = 'https://ibogaqueen.substack.com/i/181671197/2-the-glutamate-shield-anxiety'

V1 = {   # the drafts the three fresh reads read (v1/)
    'p27': ('The Problem: Glutamate is the brain\'s main excitatory neurotransmitter, the signal that tells neurons to '
            'fire. Stress floods your brain with it and pushes your neurons to fire too much, kind of like a voltage '
            'spike that makes a CPU overheat, and that\'s what this protocol means by a "Glutamate Storm".'),
    'p30': ('D-serine may also help therapy work, since the NMDA receptor has a spot that D-serine (or glycine) has to '
            'fill before it can open, and the learning a therapy session depends on runs through that receptor '
            '([Wolosker, et al, 1999](' + L_WOL + ')). But the drug tested alongside exposure '
            'therapy, where you face what you fear a little at a time, is a different one, D-cycloserine (DCS), which '
            'works on that same spot. Across 21 trials with over 1,000 patients, it gave the therapy a small boost '
            '([Mataix-Cols, et al, 2017](' + L_MAT + ')). What it boosts is whatever you learn in the session, good or '
            'bad. So if you end the session with the fear down and some sense of mastery, DCS (and maybe D-serine) helps '
            'that stick, but if you end it overwhelmed, it can lock in the fear instead ([Smits, et al, 2013](' + L_SMI
            + ')).'),
    'p31': ('The Fix: The Brake (NAC): NAC (N-acetylcysteine) gives your brain\'s support cells cystine, an amino acid '
            'they take in by trading glutamate out for it. It sounds backwards to push out more glutamate to calm a '
            'glutamate flood, but in rats that glutamate stays outside the synapse, where it switches on receptors that '
            'cut how much glutamate gets released into the synapse ([Moran, et al, 2005](' + L_MOR + ')).'),
    'p32': ('The Lock (Zinc/Magnesium): These two cut how much calcium gets in through the NMDA doors. Magnesium sits in '
            'the doorway and blocks it while the cell is at rest ([Jalali-Yazdi, et al, 2018](' + L_JAL + ')), and zinc '
            'mostly makes the door open less often ([Amico-Ruvio, et al, 2011](' + L_AMI + ')).'),
    'p34': ('The Governor (Agmatine): Agmatine is the optional "voltage governor", for when the NMDA doors themselves are '
            'overreacting, on top of the glutamate flooding in. That\'s the kind of Glutamate Storm that feels hot, itchy '
            'and reactive, often with pain or rumination in it. The tools above are daily basics, but agmatine is only for '
            'a stretch of storms like that, and then you stop.'),
    'p35': ('Important conflict: agmatine and D-serine (or DCS) work against each other. Those two are there to help '
            'the NMDA receptor do the learning that a session of exposure or EMDR work depends on, and agmatine partly '
            'brakes that same receptor. So use agmatine to calm a storm, and keep it away from a D-serine or DCS session, '
            'or any session where you\'re reopening a memory on purpose to change it ([its '
            'timing rule](' + L_SHIELD + ') says how far away).'),
}

L_DSS = 'https://ibogaqueen.substack.com/i/181671197/d-serine-sessions'
L_RED = 'https://ibogaqueen.substack.com/i/181671197/a-the-metabolic-red-line'

TRY1 = {   # after the three fresh reads (v1/*/READ.md) and the two comparison reads; checked 2026-12-02 (checks-1201a)
    'p27': ('The Problem: Glutamate is the brain\'s main excitatory neurotransmitter, the signal that tells neurons to '
            'fire. Stress floods your brain with it, and your neurons fire too much, kind of like a voltage spike that '
            'makes a CPU overheat. This protocol calls a flood like that a "Glutamate Storm".'),
    'p30': ('D-serine may also help therapy work, since the learning that therapy depends on needs the NMDA receptor, '
            'and that receptor can only open once D-serine (or glycine) fills a spot on it ([Wolosker, et al, 1999]('
            + L_WOL + ')). The drug that\'s been tested with therapy, though, is a different one, '
            'D-cycloserine (DCS), which works on that same spot. Added to exposure therapy, where you face what you fear a little at a time, DCS '
            'gave the therapy a small boost across 21 trials with over 1,000 patients ([Mataix-Cols, et al, 2017]('
            + L_MAT + ')). Since DCS seems to strengthen whatever you learn in a session, ending the session with the fear down and '
            'some sense of mastery lets it (and maybe D-serine) help that new learning stick, while a session that '
            'overwhelms you or ends badly can lock in the fear instead ([Smits, et al, 2013](' + L_SMI + ')). That\'s why the '
            '[D-Serine Sessions](' + L_DSS + ') below wait until you can stay under [the red line](' + L_RED + ') through '
            'a session.'),
    'p31': ('The Fix: The Brake (NAC): NAC (N-acetylcysteine) is meant to turn down how much glutamate gets released into '
            'the synapse, in a way that sounds backwards. It gives your brain\'s support cells cystine, an amino acid they '
            'take in by pushing glutamate out in exchange. In rats, that glutamate stays outside the synapse, where it '
            'switches on receptors that brake glutamate release ([Moran, et al, 2005](' + L_MOR + ')).'),
    'p32': ('The Lock (Zinc/Magnesium): These two cut how much calcium gets in through the NMDA doors. Magnesium sits in '
            'the doorway and blocks it until the cell gets excited enough to push the magnesium out ([Jalali-Yazdi, et '
            'al, 2018](' + L_JAL + ')), so it takes a harder push before calcium gets through. Zinc works differently, '
            'mostly by making the door open less often ([Amico-Ruvio, et al, 2011](' + L_AMI + ')).'),
    'p34': ('The Governor (Agmatine): Agmatine is the optional "voltage governor", since it partly brakes the NMDA doors '
            'themselves. It may help when the trouble is more than too much glutamate, with the doors '
            'overreacting to it. That\'s the kind of Glutamate Storm that feels hot, itchy and reactive, often with pain '
            'or rumination in it. NAC, zinc, magnesium and L-serine are your daily basics, while agmatine is for when '
            'you\'re going through storms like that, and [its cycle rule](' + L_SHIELD + ') in Part 3\'s Glutamate Shield '
            'says when to stop.'),
    'p35': ('Important conflict: agmatine and D-serine (or DCS) work against each other. D-serine and DCS are there to '
            'help the NMDA receptor do the learning that exposure or EMDR work depends on, and agmatine partly brakes that '
            'same receptor. So use agmatine to calm a storm, and keep it away from a D-serine or DCS session, or any '
            'session where you\'re reopening a memory on purpose to change it ([the Glutamate Shield\'s timing rule]('
            + L_SHIELD + ') says how far away).'),
}


NEW = dict(TRY1)   # the latest version of each; tries after the first replace their key below
NEW.update({   # try 2 (checks-1201b), from the windows of try 1 and the way his fixes in this article read
    'p27': ('The Problem: Glutamate is the brain\'s main excitatory neurotransmitter, the signal that tells neurons to '
            'fire. Stress floods your brain with it, and your neurons fire too much, kind of like a voltage spike that '
            'makes a CPU overheat. In this protocol I call that a "Glutamate Storm".'),
    'p30': ('D-serine may also help therapy work, since the learning that therapy depends on needs the NMDA receptor, '
            'and that receptor only opens once D-serine (or glycine) fills a spot on it ([Wolosker, et al, 1999]('
            + L_WOL + ')). The drug that\'s actually been tested with therapy is a different one, though, '
            'D-cycloserine (DCS), which works on that same spot. In 21 trials with over 1,000 patients, adding DCS to '
            'exposure therapy (where you face what you fear a little at a time) gave it a small boost ([Mataix-Cols, et '
            'al, 2017](' + L_MAT + ')). But DCS (and maybe D-serine) seems to make whatever you learn in a session '
            'stick, good or bad. If you end the session calmer and feeling like you got a handle on it, that\'s what '
            'sticks, and if you end it overwhelmed, the fear can get locked in instead ([Smits, et al, 2013](' + L_SMI
            + ')). That\'s why I have the [D-Serine Sessions](' + L_DSS + ') below wait until you can stay under [the '
            'red line](' + L_RED + ') through a whole session.'),
    'p31': ('The Fix: The Brake (NAC): NAC (N-acetylcysteine) is supposed to turn down how much glutamate gets released '
            'into the synapse, though how it does that sounds backwards at first. It gives your brain\'s support cells '
            'cystine, an amino acid they swap glutamate out for. But in rats, that glutamate ends up outside the '
            'synapse, where it switches on receptors that put the brakes on releasing more of it ([Moran, et al, 2005]('
            + L_MOR + ')).'),
    'p32': ('The Lock (Zinc/Magnesium): Both of these cut down on how much calcium gets in through the NMDA doors. '
            'Magnesium basically sits in the doorway and plugs it, and the cell has to get pretty excited before it can '
            'push the magnesium out ([Jalali-Yazdi, et al, 2018](' + L_JAL + ')), so calcium has a harder time getting '
            'through. Zinc does it another way, by making the door open less often ([Amico-Ruvio, et al, 2011](' + L_AMI
            + ')).'),
    'p34': ('The Governor (Agmatine): Agmatine is the optional "voltage governor", since it partly brakes the NMDA doors '
            'themselves. So it may help most when your storms feel hot, itchy and reactive, often with some pain or '
            'rumination mixed in, which can mean the doors are overreacting to the glutamate rather than just getting '
            'too much of it. I\'d treat NAC, zinc, magnesium and L-serine as your daily basics and agmatine as something '
            'for when you\'re going through storms like that, and [its cycle rule](' + L_SHIELD + ') in Part 3\'s '
            'Glutamate Shield says when to stop.'),
    'p35': ('Important conflict: agmatine and D-serine (or DCS) pull in opposite directions. D-serine and DCS help the '
            'NMDA receptor do the learning that exposure or EMDR work depends on, and agmatine partly brakes that same '
            'receptor, so taking them together kind of defeats the purpose. Use agmatine to calm a storm, but keep it '
            'away from a D-serine or DCS session, or any session where you\'re reopening a memory on purpose to change it '
            '([the Glutamate Shield\'s timing rule](' + L_SHIELD + ') says how far away).'),
})

NEW.update({   # try 3 (checks-1201c), short and plain like the two paragraphs of this section that read High (P29, P33)
    'p30': ('D-serine may also help therapy work, since the learning that therapy depends on needs the NMDA receptor, '
            'and that receptor only opens once D-serine (or glycine) fills a spot on it ([Wolosker, et al, 1999]('
            + L_WOL + ')). But what\'s actually been tested with therapy is D-cycloserine (DCS), a different drug that '
            'works on that same spot. Across 21 trials with over 1,000 patients it gave exposure therapy (facing what '
            'you fear a little at a time) a small boost ([Mataix-Cols, et al, 2017](' + L_MAT + ')). It seems to '
            'strengthen whatever you learn in a session, good or bad, so if a session ends with the fear down, that\'s '
            'what DCS (and maybe D-serine) helps lock in, but if it ends with you overwhelmed, the fear is what gets '
            'locked in ([Smits, et al, 2013](' + L_SMI + ')). That\'s why the [D-Serine Sessions](' + L_DSS + ') below '
            'wait until you can stay under [the red line](' + L_RED + ') through a whole session.'),
    'p31': ('The Fix: The Brake (NAC): NAC (N-acetylcysteine) is supposed to turn down how much glutamate gets released '
            'into the synapse, though how it does that sounds backwards at first. It gives your brain\'s support cells '
            'cystine, which they take in by pushing glutamate out. In rats that glutamate stays outside the synapse '
            'though, and out there it switches on receptors on the neuron that tell it to release less ([Moran, et al, '
            '2005](' + L_MOR + ')).'),
    'p32': ('The Lock (Zinc/Magnesium): Magnesium and zinc both lower how much calcium gets in through the NMDA doors. '
            'Magnesium plugs the doorway until the cell gets excited enough to push it out ([Jalali-Yazdi, et al, 2018]('
            + L_JAL + ')), so calcium can only get in when the cell is really firing. Zinc works on the door itself, '
            'making it open less often ([Amico-Ruvio, et al, 2011](' + L_AMI + ')).'),
    'p34': ('The Governor (Agmatine): Agmatine partly brakes the NMDA doors themselves, which is why I call it the '
            'optional "voltage governor". It may help most when your storms feel hot, itchy and reactive, often with '
            'pain or rumination in them, since that can mean the doors are overreacting to the glutamate rather than '
            'just getting too much of it. It isn\'t one of the daily basics like NAC, zinc, magnesium and L-serine '
            'though, so you\'d take it while you\'re having storms like that and stop when [its cycle rule](' + L_SHIELD
            + ') in Part 3\'s Glutamate Shield says to.'),
    'p35': ('Important conflict: keep agmatine away from D-serine or DCS sessions of exposure or EMDR work, and from any '
            'session where you\'re reopening a memory on purpose to change it ([the Glutamate Shield\'s timing rule]('
            + L_SHIELD + ') says how far away). D-serine and DCS help the NMDA receptor do the learning those sessions '
            'depend on, and agmatine partly brakes that same receptor, so it\'s better kept for calming storms.'),
})

NEW.update({   # from the fresh writer's versions (writer-1202/VARIANTS.json) that read Human High by themselves (checks-1202a)
    'p32': ('The Lock (Zinc/Magnesium): Magnesium and zinc are the two minerals here that lower how much calcium gets in '
            'through the NMDA doors. Zinc does it by working on the door itself, so that it opens less often '
            '([Amico-Ruvio, et al, 2011](' + L_AMI + ')), while magnesium plugs the doorway. The cell has to get excited '
            'enough to push that magnesium plug out ([Jalali-Yazdi, et al, 2018](' + L_JAL + ')), and so calcium can only '
            'get in when the cell is really firing.'),
})

NEW.update({   # the writer's second round (writer-1202b) and P32 C with the comparison read's fix, each Human High by itself (checks-1202b)
    'p31': ('The Fix: The Brake (NAC): If you want less glutamate released into the synapse, NAC (N-acetylcysteine) is '
            'supposed to do that, although the way it works sounds backwards when you first hear it. That\'s because NAC '
            'feeds cystine to the support cells in your brain, and those cells take that cystine in by trading it for '
            'glutamate which they push out. That pushed-out glutamate stays outside the synapse though (in rats, at '
            'least), and out there it switches on receptors on the neuron which tell it to release less ([Moran, et al, '
            '2005](' + L_MOR + ')).'),
    'p32': ('The Lock (Zinc/Magnesium): Magnesium and zinc are the two minerals here that lower how much calcium gets in '
            'through the NMDA doors. Zinc does it by working on the door itself, so that it opens less often '
            '([Amico-Ruvio, et al, 2011](' + L_AMI + ')), while magnesium plugs the doorway. The cell has to get excited '
            'enough to push that magnesium plug out ([Jalali-Yazdi, et al, 2018](' + L_JAL + ')), so it takes a lot of '
            'firing before any calcium gets in that way.'),
})

COMPARE = {   # read-1201a's findings on the first NEW (the comparison read beside the post) and their fates
    'F1.1': ('kept', 'severity 1: in the article "also" points back to the GluD paragraph right before it, which says D-serine opens those receptors; the read had only this pass\'s six paragraphs'),
    'F1.2': ('kept', 'severity 1: D-serine\'s GluD role is in the paragraph before (The Secondary Signal Dial), which reads High'),
    'F1.3': ('fixed', '"It strengthens" became "it seems to strengthen", the flat "helps" became "lets ... help"; "doesn\'t erase fear" stays out: "good or bad" and the locked-in fear say what it does'),
    'F1.4': ('fixed', 'the "it" that read as DCS is gone: "ending it with the fear down ... lets DCS (and maybe D-serine) help that stick, while an overwhelming session can leave the fear locked in instead"'),
    'F1.5': ('fixed', '"the red line" now links to section A, The Metabolic Red Line, just above'),
    'F1.6': ('kept', 'severity 1: the Mechanism paragraph two before says calcium floods in and injures the neurons'),
    'F1.7': ('fixed', 'the second "it" is "the magnesium"; the zinc clause is its own sentence ("Zinc works differently"); what the block does for the reader: "it takes a harder push before calcium gets through"'),
    'F1.8': ('fixed', 'the contrast is back: "That helps when the trouble is more than too much glutamate, because the doors are overreacting to it", with "reactive" as the post and the Shield have it; GluN2B stays out (jargon used nowhere else, listed as a cut)'),
    'F1.9': ('fixed', '"a stretch of storms" became "when you\'re going through storms like that"; L-serine is the paragraph just before (The Repair), so no gloss here'),
}

COMPARE_B = {   # read-1201b's findings on the three revised paragraphs and their fates
    'F1.1': ('fixed', 'the name comes right after "a different one", then what it does'),
    'F1.2': ('fixed', '"or ends badly" is back ("a session that overwhelms you or ends badly"), and DCS is what locks the fear in; "doesn\'t erase fear" stays out, as in read-1201a F1.3'),
    'F1.3': ('fixed', 'one "it", for DCS, after "DCS seems to strengthen"; "that new learning" named'),
    'F1.4': ('fixed', 'the contrast as the post has it, in two sentences: "It may help when the trouble is more than too much glutamate, with the doors themselves overreacting to it. That\'s the kind of Glutamate Storm that feels hot, itchy and reactive ..."'),
    'F1.5': ('fixed', '"It may help", the post\'s hedge'),
    'F1.6': ('fixed', '"in Part 3\'s Glutamate Shield", with the link'),
}

FATES = {   # each fresh-read mark on V1 and what I did (R-flags-are-leads)
    'p27': 'his-fixes S2 (way 10, "that\'s what this protocol means by" could point at three things; four ideas in one '
           'sentence): taken, the name in a sentence of its own naming "a flood like that"; needed read\'s "voltage for two '
           'things": left, the governor limits the same spike',
    'p30': 'needed S4 and his-fixes S4 (lead line said again): joined to S5; his-fixes S1 (two stacked reasons): one chain; '
           'S2 (the limit late, the name held to the end): the tested drug said first; S3 (numbers before the claim): the '
           'claim first; S5 (two "it"s): each named; fit S5 (can\'t tell before dosing how the session will end): a line '
           'pointing to the D-Serine Sessions, which wait until a session can stay under the red line (my added link, '
           'told to him); fit S2 (DCS read as what to take): left, S5 says "DCS (and maybe D-serine)" and the D-Serine '
           'Sessions section is the protocol\'s use',
    'p31': 'his-fixes S1 (mechanism before what NAC does for the reader): what it does first, "is meant to" since the '
           'finding is in rats; S2 (glutamate three times, "in rats" inside): "In rats" first, one "glutamate" fewer; '
           '"when to take NAC": left to P34\'s daily list and the timeline',
    'p32': 'fit S2 and his-fixes S2 ("at rest" reads as if magnesium stops working in a storm): the block said as the '
           'source review of 2026-11-07 has it (it lifts once the cell is excited enough), so the reader knows what it does',
    'p34': 'his-fixes S1 (a label, nothing on what agmatine does) and needed S1 ("on top of" read as agmatine): what it does '
           'said, the overreaction tied to the doors; fit S2 and his-fixes S2 ("reactive" is everyday, three of a kind): '
           '"reactive" cut, "pain or rumination" kept as the Shield\'s best-fit line has them; needed S3, fit S3, his-fixes '
           'S3 ("the tools above" takes in D-serine; no sign for stopping): the four daily tools named, the cycle rule '
           'linked',
    'p35': 'needed S2, fit S2, his-fixes S2 ("Those two" read as agmatine and D-serine): named; fit S3, his-fixes S3 (the '
           'timing rule with no place): it names the Glutamate Shield; his-fixes S1 (label and lead line): left, the needed '
           'read finds each sentence needed and the label is the warning\'s; EMDR gloss: left, the Psychology section opens '
           'on "CBT or EMDR"',
}

WHY = {
    'p27': 'three pictures for one thing (a voltage spike, an engine redlining, the heading\'s overheating CPU), and '
           '"redlining" beside section A\'s Metabolic Red Line, which is a heart-rate line, not this; "excitatory '
           'neurotransmitter" unexplained for his general readers (R-gauge-audience, R-gloss); "Glutamate Storm", the '
           'protocol\'s name for this state, is first used two paragraphs on (the Governor) with nothing saying what it is',
    'p30': '"switches on a spot ... that this kind of learning needs": which learning, and switching on isn\'t what D-serine '
           'does (the receptor needs it, or glycine, bound before it opens); "in small, safe doses" for exposure steps '
           'reads as drug doses beside DCS, and "safe" says nothing a reader can check (R-safe-word); "So what does it '
           'actually do?" has two possible "it"s; "It doesn\'t erase fear" corrects a belief the text never raised; '
           '"that spot" kept, since the L-Serine paragraph after it points back to "that spot on the NMDA receptor"',
    'p31': '"NAC" never spelled out; "The Fix: The Brake (NAC)" then a mechanism with no reason it helps: NAC trades '
           'glutamate OUT of the support cells, which a reader takes as the opposite of the fix until the brake is '
           'explained, so the paradox is said and then answered; "released into it", whose "it" is the synapse, three '
           'nouns back',
    'p32': 'the payoff (less calcium in) came last; "plugs the channel" beside the Mechanism paragraph\'s NMDA "doors" is '
           'a second picture, so it is the doorway; "physically" is emphasis the sentence doesn\'t need',
    'p34': '"not just X but Y" frame (R-overused-words); "NMDA/GluN2B over-reactivity" unexplained for a general reader, '
           'and GluN2B appears nowhere else in the article; a run of five adjectives; "It is not a daily foundation '
           'nutrient. It is a state-dependent brake." two short labels that say in jargon what the Shield\'s cycle rule '
           'says: take it for a stretch of storms, then stop',
    'p35': 'his warning (R-his-warnings-stay: the facts stay, the words may change): the rule came before its reason, '
           '"D-Serine/DCS-style exposure" is hard to parse, and "deliberate reconsolidation" is jargon; every fact '
           'stays: not in the same session as D-serine or DCS exposure or EMDR work, D-serine and DCS support the '
           'NMDA learning and agmatine partly brakes NMDA, agmatine for storm control, away from any memory-updating '
           'session, and the timing rule\'s link',
}

# Sections C and D (2026-12-02): OLD from OLD-CD.json, the article as it stood at e4f88b5b
OLD.update({k: v for k, v in json.loads((HERE / 'OLD-CD.json').read_text(encoding='utf-8')).items()
            if k in ('p39', 'p41')})
L_JEO = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6820768'
NEW.update({   # p41: version e of checks-1202h, Human High in one window with P42 after it
    'p41': ('The Problem: Part of "Brain Fog" may be a fuel problem. In brain scans of people with PTSD, some regions '
            'burn less glucose (sugar), and the less they burn, the worse their symptoms are ([Jeong, et al, 2019](' +
            L_JEO + ')).'),
})
WHY.update({
    'p41': 'his short first sentence read Human Medium by itself in every pair check (#427, a, c), and the second sentence '
           'ended on "the worse the symptoms", with no verb; "Part of" puts the hedge on the fog, not on the fuel, and '
           '"their symptoms are" finishes the sentence',
})
FATES.update({'p41': 'no fresh-read marks: a two-word change and a finished sentence; the comparison read is read-1202c'})

NEW.update({   # p34: the fresh writer's version A (writer-1202c), Human High by itself and with his P35 after it
    'p34': "The Governor (Agmatine): Why would you need another brake if NAC already lowers glutamate? Because sometimes the problem is more than just too much glutamate in the synapse, and the NMDA receptor itself is overreacting. That's the kind of Glutamate Storm that feels hot, itchy, reactive and painful, with a lot of ruminating. Agmatine may help with that kind, since it works as a brake on that receptor. It's optional though, and it isn't one of the daily foundation nutrients, so save it for when that state shows up.",
})
WHY.update({
    'p34': 'sixteen versions read AI High; with his two fixes of 2 December in its brief (question then answer, tied '
           'sentences), the fresh writer opened on the question the section\'s other brakes raise (why another brake, if NAC '
           'already lowers glutamate) and answered it; GluN2B, which the article never explains, is out, and so is the '
           'post\'s "voltage governor", since his intro now calls agmatine the "voltage regulator" (version C kept it, and '
           'its comparison read, read-1202d, found it dropped the "may" on whether agmatine helps)',
})
FATES.update({'p34': 'the comparison read is read-1202e'})

# Section E (2026-12-02): OLD from OLD-E.json, the article as it stood before this
OLD.update({k: v for k, v in json.loads((HERE / 'OLD-E.json').read_text(encoding='utf-8')).items() if k in ('p43', 'p45')})
NEW.update({   # the fresh writer's versions B (writer-1202e): p43 Human High with The Fix after it, p45 by itself
    'p43': 'The Problem: What\'s so bad about a flashback, besides how it feels? Every time you have one, your brain attempts to "save" the memory again, so each flashback often reinforces the emotional trauma loop.',
    'p45': 'Tetris needs a phone or an app, so when you don\'t have one, you can use the "Color-Path Connect" method instead. It hasn\'t been tested the way Tetris has, but it\'s built on the same idea, because it makes your brain map 3D space, which competes with the visual "saving" of a traumatic memory. Counting and word games are tempting since you can do them anywhere too, but skip those, because in the lab a verbal quiz game after a trauma film led to more flashbacks ([Holmes, et al, 2010](https://pubmed.ncbi.nlm.nih.gov/21085661/)).',
})
WHY.update({
    'p43': 'The Problem read AI with The Fix after it; the writer opened on the reader\'s question (what\'s so bad about a '
           'flashback, besides how it feels?) and answered it next, with "so" tying the resave to the loop',
    'p45': 'the paragraph read Human High, Low and Medium; the writer says first why the reader needs another way (no phone '
           'for Tetris), keeps the untested limit and the idea beside the name, and says why counting and word games tempt '
           'before the study that says skip them',
})
FATES.update({'p43': 'the comparison read is read-1202f', 'p45': 'the comparison read is read-1202f'})

# Section E's exercise (2026-12-02): its four short blocks (How to play, Trace a Path, Add Complexity, The Goal) as one
_E = json.loads((HERE / 'OLD-E.json').read_text(encoding='utf-8'))
OLD['p46ex'] = '\n\n'.join([_E['p45b'], _E['p46'], _E['p47'], _E['p48']])
NEW['p46ex'] = json.loads((HERE / 'NEW-E-EXERCISE.json').read_text(encoding='utf-8'))['p46']
WHY['p46ex'] = ('the four blocks read AI in every version that kept them apart; my one-paragraph S3 read High then Low, and the '
                'edit search found two single edits that together read Human High (checks-1202r, checks-1202s): "imagine '
                'them turning around" and the last clause tied to The Fix\'s "saving"')
FATES['p46ex'] = 'the comparison reads are read-1202g (E3+E8) and read-1202h (the version that went in)'


# Part 2 (2026-12-02, after his message of 21:07 UTC): the PS section's opening and food paragraphs, and P66 (the
# serotonin pattern's dosing line). OLD is frozen from the article as it stood (read-1202l/PAIRS.json).
_L = json.loads((HERE / 'read-1202l' / 'PAIRS.json').read_text(encoding='utf-8'))
OLD.update(_L['old'])
NEW.update(_L['new'])
WHY.update({
    'p47': 'the opening read AI with the section; the fresh writer\'s version A (writer-1202f) read Human High (cfcc34f3); '
           'its comparison read (read-1202k/a) marked the instruction made a preference ("I\'d deal with"), fixed back to '
           '"deal with" (ps-intro-a4, 71d4ed2c)',
    'p50': 'the paragraph read AI; the writer\'s version B read Human High with its last sentence Medium (db6c10fe); that '
           'sentence edited ("Just don\'t make tuna your daily source, because of the mercury.") read Human High (cd88f4f3)',
    'p66': 'the paragraph read Human High and Medium; the edit search\'s single edit C3, "converts 5-HTP to serotonin", read '
           'Human High in one window (27d18fce, checked again as y2-p66-c3-again)',
})
FATES.update({
    'p47': 'the comparison reads are read-1202k/a (version A) and read-1202l/p47 (the version that goes in); read-1202k/a\'s '
           'second mark, the HPA axis named, stays out: the article names it nowhere else and "your body\'s stress-hormone '
           'system" says what it is, while naming it back read Low or Medium (7c4755a5, ccb29266)',
    'p50': 'the comparison read is read-1202l/p50',
    'p66': 'the comparison read is read-1202l/p66',
})


# P60 (2026-12-02): my UMP paragraph, approved by him as Y-82 (2026-11-04); the edit search's round 2 (checks-1202y2).
_M = json.loads((HERE / 'read-1202m' / 'PAIRS.json').read_text(encoding='utf-8'))
OLD['p60'] = _M['old']['p60']
NEW['p60'] = _M['new']['p60']
WHY['p60'] = ('the paragraph read Human High with its old-rats sentence Medium or Low in every single edit (checks-1202y); '
              'that sentence said from the rats\' side ("old rats that got UMP in their food had neurons that ..."), with '
              'C1 ("No study shows that"), read Human High in one window (149e67f2)')
FATES['p60'] = 'the comparison read is read-1202m/p60'


# 2026-12-02, after his answers of 22:53 UTC: the PS section's rule of thumb (P55) from a fresh writer shown every try
# that had read AI (writer-1202g), and Strategy B (P72) from a fresh writer (writer-1202h).
_N = json.loads((HERE / 'read-1202n' / 'PAIRS.json').read_text(encoding='utf-8'))
OLD['p55'], NEW['p55'] = _N['old']['p55'], _N['new']['p55']
WHY['p55'] = ('the rule of thumb read AI with the section in seven tries; the writer, shown every one with its windows, '
              'led with "go by how you already feel" and built the two cases differently, and that read Human High in one '
              'window (d0d6d75b)')
FATES['p55'] = 'the comparison read is read-1202n/p55'
_O = json.loads((HERE / 'read-1202u' / 'PAIRS.json').read_text(encoding='utf-8'))
OLD['p72'], NEW['p72'] = _O['old']['p72'], _O['new']['p72']
WHY['p72'] = ('Strategy B read AI High and Low; the writer\'s version B (writer-1202h) opens on the repair weeks as the '
              'next stage after Strategy A and read Human High (1b50cce4); its comparison reads marked the fat step\'s tie '
              'lost, the protein line made a remark, an "it" to look back for, a "but don\'t" that reads as "they '
              'don\'t" and the diet said as background, each fixed and checked again: Human High in one window (53f0325c)')
FATES['p72'] = ('the comparison reads are read-1202o, read-1202r, read-1202s, read-1202t and read-1202u (the version that goes in), each '
                'mark fixed')


def plain(md):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', md).replace('*', '')


if __name__ == '__main__':
    for k, v in NEW.items():
        print(k, len(plain(OLD[k]).split()), '->', len(plain(v).split()))
