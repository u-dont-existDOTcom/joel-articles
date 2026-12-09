"""Texts of round x1209a (2026-12-09, after his "continue until you need me" of 00:31 UTC), pinned to
ARTICLE-BEFORE-X1209A.md (75654b13).

Part 1's opening (x1208e's s03, from "Psychology is the Software" to the Overheating CPU heading) reads AI 21% (07a5ba4b),
over the Red Line's first paragraph (mine: card 77's close and the earlier humanizing) and the middle of its second (his
catecholamine sentence from W-P033, moved by 79 a, and my IQ sentence from 79 a). My sentences first; his stays as it is.

What a reader trips on, and the ways of his fixes brief:
- P032 opens on the trigger the reader knows, then two glosses hang off the mechanism ("the Cortex, which handles logic
  and reasoning", "the Brainstem, the part that keeps you alive": ways 1, 47), and the name of the section's subject comes
  last, as a label (ways 21, 46). What the reader acts on, how to tell they're past the line, sits in the middle.
- The IQ sentence's study hangs off "since" with the citation trailing (way 47)."""
import pathlib
import re
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'x1208c'))
from texts_x1208c import plain  # noqa: E402

A = (HERE / 'ARTICLE-BEFORE-X1209A.md').read_text(encoding='utf-8')
PS = A.split('\n\n')


def para(start):
    (p,) = [x for x in PS if x.startswith(start)]
    return p


P032 = para("If you've tried to talk yourself out of a trigger")
P033 = para("If you try to process trauma while you're above")
IQ_OLD = ("Your functional IQ drops a lot above the line too, since the same chemicals weaken your prefrontal cortex, the "
          "front part of the Cortex that does your reasoning ([Arnsten, 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2907136/)).")
assert IQ_OLD in P033

# R1: the experience, then why, then the name for that point, then how to tell you're past it (what the reader acts on).
R1 = ("If you've tried to talk yourself out of a trigger and couldn't, that's because blood flow in your brain had already "
      "shifted away from the Cortex, where your logic and reasoning happen, and toward the Brainstem, which keeps you "
      "alive. This protocol calls the point where that shift happens the \"Metabolic Red Line\" for a traumatized brain, and "
      "Perry calls the state past it \"Fear\". You can tell you're past it when your heart rate is above its usual resting "
      "rate, or the time between its beats varies less, both of which a smartwatch shows, and you stay past it until you "
      "calm down.")
# R2: the post's order kept, the two glosses said as clauses of their own, the name tied to "that point".
R2 = ("If you've tried to talk yourself out of a trigger and couldn't, it's because blood flow in your brain had shifted away "
      "from your Cortex, where you reason things out, and toward your Brainstem, the part that keeps you alive. That shift "
      "happens once your heart rate climbs above its usual resting rate, or the time between its beats varies less (a "
      "smartwatch can show you both), and it lasts until you calm down. This protocol calls that point the \"Metabolic Red "
      "Line\" for a traumatized brain, and Perry calls the state past it \"Fear\".")
# Q1: the study said as the evidence, in his way ("as shown in the Na, et al, 2022 diet study"), with the tie to the cause.
IQ1 = ("Your functional IQ drops a lot above the line too, because those same chemicals weaken your prefrontal cortex, the "
       "front part of the Cortex where your reasoning happens, as [Arnsten laid out in a 2009 review]"
       "(https://pmc.ncbi.nlm.nih.gov/articles/PMC2907136/).")
P033_Q1 = P033.replace(IQ_OLD, IQ1)

PART_START = '## Psychology is the Software'
PART_END = 'The Problem: Glutamate is'


def part(p032=None, p033=None):
    t = A
    if p032:
        t = t.replace(P032, p032)
    if p033:
        t = t.replace(P033, p033)
    ps = t.split('\n\n')
    i = [k for k, p in enumerate(ps) if p.startswith(PART_START)][0]
    j = [k for k, p in enumerate(ps) if p.startswith(PART_END) and k > i][0]
    return plain('\n\n'.join(ps[i:j]))


TEXTS = {'r1': plain(R1), 'r2': plain(R2), 'q1': plain(P033_Q1),
         'partR1Q1': part(R1, P033_Q1), 'partR2Q1': part(R2, P033_Q1)}

if __name__ == '__main__':
    for k, v in TEXTS.items():
        print(k, len(v.split()))


# Results (checks-1209a): r1 High 68 + Low 40 (its heart-rate sentence), r2 High 43 + Medium 55, q1 one window High 112;
# in the part both read worse than as it stands (8d067edc 32.9%, b12b7297 28.4%, against 07a5ba4b 21.4%): AI from the
# headings through P033's middle, and his Anti-Breakthrough lines went AI Low with them.
# R3: the way his fixes go: the question the reader has answered first (why talking doesn't work), the inference said
# ("so there isn't much left to reason with"), and the heart-rate test said as what the reader gets (they can see the line).
R3 = ("Why can't you just talk yourself out of a trigger? Because once you're triggered, blood flow in your brain moves away "
      "from the Cortex, where you do your reasoning, and toward the Brainstem, which is busy keeping you alive, so there "
      "isn't much left to reason with. This protocol calls the point where that happens the \"Metabolic Red Line\" for a "
      "traumatized brain, and Perry calls the state past it \"Fear\". You can see the line on a smartwatch, because you're "
      "past it once your heart rate is above its usual resting rate, or once the time between its beats varies less, and you "
      "stay past it until you calm down.")


def section(start, end, p032=None, p033=None):
    t = A
    if p032:
        t = t.replace(P032, p032)
    if p033:
        t = t.replace(P033, p033)
    ps = t.split('\n\n')
    i = [k for k, p in enumerate(ps) if p.startswith(start)][0]
    j = [k for k, p in enumerate(ps) if p.startswith(end) and k > i][0]
    return plain('\n\n'.join(ps[i:j]))


TEXTS2 = {'r3': plain(R3),
          'secRL': section('### Part 1:', '#### The "Overheating"'),          # the Red Line section as it stands, alone
          'secPsy': section('## Psychology is the Software', '### Part 1:')}  # the Psychology section as it stands, alone
# checks-1209b: r3 one window High 115 (e8162d72); the Red Line section as it stands alone, one window High 275 (647ef77f);
# the Psychology section as it stands alone, one window High 597 (669a23e0). The part's AI is the two together.
TEXTS3 = {'partR3Q1': part(R3, P033_Q1), 'partR3': part(R3)}
# checks-1209c: R3 in the part, with and without Q1: AI 22.5% and 22.9% (0a707bc6, 8743fc00), the AI from the stacked
# headings on. Every part check's first AI window starts at "### Part 1: The Science / #### The Metabolic Red Line".
# Minimal pairs on the part as it stands (P032 and P033 untouched):
#   dNoP1: without the "### Part 1: The Science" line;
#   dH2: Part 1 as "## Part 1: The Science", the level of Parts 2 to 5 (as "###" it sits under the Psychology section);
#   dNoHash: the headings without their "#" marks, as a reader's page shows them (the extension reads the rendered post).
CUR = part()
P1H = '### Part 1: The Science'
assert CUR.count(P1H + '\n\n') == 1
D_TEXTS = {'dNoP1': CUR.replace(P1H + '\n\n', ''),
           'dH2': CUR.replace(P1H, '## Part 1: The Science'),
           'dNoHash': re.sub(r'(?m)^#+ ', '', CUR)}
# checks-1209d: none of the heading changes moves it (19e46c56 21.1%, 02fec974 21.4%, 70c152f5 21.3%). The Red Line text
# reads AI after his Psychology section and High alone; nothing ties it to what the reader just read (way 12, his "also
# need to connect the ideas as i keep saying" on W-P033). R5 opens Part 1 on that tie: the few seconds at a time of the
# Anti-Breakthrough just before are about staying under the line.
R5 = ("Part of why a few seconds works better than an hour is what this protocol calls the \"Metabolic Red Line\" for a "
      "traumatized brain. If you've tried to talk yourself out of a trigger and couldn't, it's because you were past that "
      "line, and blood flow in your brain had shifted away from the Cortex, where you do your reasoning, toward the "
      "Brainstem, the part that keeps you alive (Perry calls the state past the line \"Fear\"). You can see the line on a "
      "smartwatch, since you're past it once your heart rate climbs above its usual resting rate, or once the time between "
      "its beats varies less, and you stay past it until you calm down.")
TEXTS5 = {'r5': plain(R5), 'partR5': part(R5), 'dNoP032': CUR.replace(plain(P032) + '\n\n', '')}
assert TEXTS5['dNoP032'] != CUR
# checks-1209e: r5 one window High 121 (a1e31a69); the part with R5 Human 0% AI (dc380823): High 726 from the Psychology
# section through R5, Medium 56 over his first two P033 sentences, High 115, Medium 5 (the B heading). Without P032 the
# part reads 12% AI (6d2d502f): the tie is what lifts it.
# Q4, his two Medium sentences (his W-P033 fix, K12 kept word for word): the chain said in the order it happens, ending on
# the armor his first sentence named, so the "because" closes the loop it opened.
CAT_OLD = ("That's because above it, stress chemicals called catecholamines flood the Nucleus Accumbens, a reward center deep "
           "in the brain, where they build up DeltaFosB, the protein that is implicated in armoring.")
CAT4 = ("That's because the stress chemicals that flood your brain above it, called catecholamines, build up DeltaFosB in the "
        "Nucleus Accumbens, a reward center deep in the brain, and DeltaFosB is the protein that is implicated in armoring.")
assert P033.count(CAT_OLD) == 1
P033_Q4 = P033.replace(CAT_OLD, CAT4)
TEXTS6 = {'q4': plain(P033_Q4), 'partR5Q4': part(R5, P033_Q4)}
# checks-1209f: q4 one window High alone (164fe2f9); in the part with R5 still Medium 62 over his two sentences (d7b013d7).
# Q5: his first sentence tied to R5's last ("you stay past it until you calm down") with "So ... before you've calmed down";
# his catecholamine sentence as he wrote it.
FIRST_OLD = "If you try to process trauma while you're above this red line, you're adding to the armor instead of taking it off."
FIRST5 = ("So if you try to process trauma before you've calmed down, while you're still above this red line, you're adding to "
          "the armor instead of taking it off.")
assert P033.count(FIRST_OLD) == 1
P033_Q5 = P033.replace(FIRST_OLD, FIRST5)
TEXTS7 = {'q5': plain(P033_Q5), 'partR5Q5': part(R5, P033_Q5)}
# The fresh reader's read of R5 (read-1209a): F1.1 the opening never says how the line explains the few seconds; F1.2 "and"
# breaks the tie between the line and the blood-flow shift (PUBLISHED: the line is where the shift happens); F1.3 "see the
# line on a smartwatch" reads as if the watch shows the line. R6 fixes the three.
R6 = ("Part of why a few seconds works better than an hour is that a longer session tends to push you past what this "
      "protocol calls the \"Metabolic Red Line\" for a traumatized brain. If you've tried to talk yourself out of a trigger "
      "and couldn't, it's because you were past that line, the point where blood flow in your brain shifts away from the "
      "Cortex, where you do your reasoning, toward the Brainstem, the part that keeps you alive (Perry calls the state past "
      "the line \"Fear\"). You'll know you've crossed it by your heart rate. You're past the line once it climbs above its "
      "usual resting rate, or once the time between its beats varies less (a smartwatch shows both), and you stay past it "
      "until you calm down.")
TEXTS8 = {'r6': plain(R6), 'partR6': part(R6), 'partR6Q5': part(R6, P033_Q5)}
# checks-1209h: r6 one window High 136 (1e07640b); the part with R6, his P033 as it stands: High 695, Medium 11 over my
# "You'll know you've crossed it by your heart rate." (a short line standing alone, way 18), High 211, his two sentences
# inside it (5d67f1f5); Q5 isn't needed (06f41a78 the same). R7 joins the short line to the test it introduces.
R7 = R6.replace("You'll know you've crossed it by your heart rate. You're past the line once it climbs above its usual resting "
                "rate, or once the time between its beats varies less (a smartwatch shows both), and you stay past it until you "
                "calm down.",
                "You'll know when you've crossed it by your heartbeat, because once you're past the line, your heart rate climbs "
                "above its usual resting rate, or the time between beats varies less (a smartwatch shows both), and you stay "
                "past it until you calm down.")
assert R7 != R6
TEXTS9 = {'r7': plain(R7), 'partR7': part(R7)}
# checks-1209i: r7 one window High 137 (ffee6d07); in the part, Medium 71 over my joined sentence and his first P033 sentence
# (50d9e4bf): the long joined sentence pulls his into its window. R8 keeps two sentences and gives the first its own content
# (the smartwatch) instead of joining it.
R8 = R6.replace("You'll know you've crossed it by your heart rate. You're past the line once it climbs above its usual resting "
                "rate, or once the time between its beats varies less (a smartwatch shows both), and you stay past it until you "
                "calm down.",
                "You'll know you've crossed it from your heart, which a smartwatch can track for you. You're past the line once "
                "your heart rate climbs above its usual resting rate, or once the time between its beats varies less, and you "
                "stay past it until you calm down.")
assert R8 != R6
TEXTS10 = {'r8': plain(R8), 'partR8': part(R8)}
# checks-1209j: r8 one window High 140 (d45f6671); in the part, Medium 57 over the test sentence and his first (2783ea10).
# R9: the short line as the question a reader asks at that point, the test right after it as in R6.
R9 = R6.replace("You'll know you've crossed it by your heart rate. You're past the line once it climbs",
                "So how do you know when you've crossed it? You're past the line once your heart rate climbs")
assert R9 != R6
TEXTS11 = {'r9': plain(R9), 'partR9': part(R9)}
# The fresh read of R6 (read-1209b): F1.1 the opening leans on the section before (it sets up the few seconds: kept);
# F1.2 "where" twice in the main sentence; F1.3 "it" right after "the line" has to mean the heart rate. R6b fixes F1.2, F1.3.
R6B = (R6.replace("shifts away from the Cortex, where you do your reasoning, toward the Brainstem",
                  "shifts away from the Cortex, the part you reason with, toward the Brainstem")
         .replace("You're past the line once it climbs above its usual resting rate",
                  "You're past the line once your heart rate climbs above its usual resting rate"))
assert R6B.count('where') == 1 and 'once your heart rate climbs' in R6B
TEXTS12 = {'r6b': plain(R6B), 'partR6b': part(R6B)}
# checks-1209l: r6b one window High 138 (bd9da55c); in the part Medium 62, 57, 93 and Low 11 (b6bfed33): "the part you reason
# with ... the part that keeps you alive" is two asides built the same way (way 2), and "heart rate" twice in a row.
# R6c: R6 with only F1.3 fixed, "it" as "your pulse" (no second "heart rate"); F1.2's two "where"s kept (severity 1).
R6C = R6.replace("You're past the line once it climbs above its usual resting rate",
                 "You're past the line once your pulse climbs above its usual resting rate")
assert R6C != R6
TEXTS13 = {'r6c': plain(R6C), 'partR6c': part(R6C)}
