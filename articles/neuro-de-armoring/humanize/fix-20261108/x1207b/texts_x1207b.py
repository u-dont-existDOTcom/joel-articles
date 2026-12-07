"""Round x1207b (2026-12-07, after his "continue" of 00:47 UTC): the agmatine block of the Glutamate Shield, P79-P83 (AI
High in the larger checks, LEFT.md). Read for the reader first:

- The five lines are labels ("Best fit:", "Poor fit:", "Cycle rule:", "Timing rule:") with no reasons, so the reader
  can't tell why a numb or low-blood-pressure person should skip it, or why it clashes with D-Serine. The article already
  has the reasons: The Governor (P89) says which storm agmatine is for and that it brakes the NMDA receptor; the
  Agmatine Warning (P33-P37) says it can leave folks flat and to be careful with low blood pressure; the D-Serine
  paragraphs (P81) say the session's learning needs that receptor open. So each rule says its reason, with a link back.
- Payoff first: who it's for comes before the dose.
- Five short lines become two paragraphs: what it's for and who should skip it; how long to stay on it and when not to.
- Before the first check, from the lint: the point first in the dose step (O65), no "without ...ing" (E186), the
  packed rule sentence split (B4), "a session" for "one" (O46). The dose steps it calls coach phrases are the content.
- Nothing taken out: every dose, cap, fit, stop rule and timing rule is kept. "D-Serine/DCS-style reconsolidation days"
  says the article's own name for them, D-Serine sessions, with DCS kept.
"""
GOV = 'https://ibogaqueen.substack.com/i/181671197/b-the-overheating-cpu-glutamate-excitotoxicity'
WARN = 'https://ibogaqueen.substack.com/i/181671197/a-complete-guide-to-bio-de-armoring'
DSER = 'https://ibogaqueen.substack.com/i/181671197/d-serine-sessions'
OLD = ["Agmatine Sulfate (Optional Trial): Start with 250–500mg in the morning or early afternoon for 3 days. If it clearly "
       "reduces the hot/itchy/reactive state without flattening mood, use 500mg once or twice daily. For this protocol, cap "
       "at 1g/day.",
       "Best fit: Glutamate Storm + rumination/compulsion + inflammatory or neuropathic \"pain-y\" body state.",
       "Poor fit: already numb, low-drive, depressed, dissociated, low blood pressure, sedated, or entering the Void.",
       "Cycle rule: use it as a 7–14 day anxiety-phase experiment, not a forever baseline, unless it is unmistakably "
       "helping acute glutamate storms without worsening flatness. Stop at any of the stop signs in [the Agmatine Warning "
       "at the top](" + WARN + ").",
       "Timing rule: avoid agmatine on D-Serine/DCS-style reconsolidation days, or keep it at least 12–24 hours away from "
       "the session."]
A = ("Agmatine Sulfate (Optional Trial): This is for the hot, itchy, reactive kind of Glutamate Storm from [The "
     "Governor](" + GOV + "), especially if you're also ruminating or stuck on compulsions, or your body feels inflamed or "
     "has that nerve-pain feeling. Start with 250–500mg in the morning or early afternoon for 3 days. You can go up to 500mg "
     "once or twice a day if it clearly cools that state down and your mood doesn't go flat, but don't go over 1g a day "
     "on this protocol. Skip it if you're already numb, low on drive, depressed, dissociated, sedated or heading into the "
     "Void, or if your blood pressure runs low. Agmatine is a brake, so in those states it pushes you further the way "
     "you're already going, and it can lower your blood pressure too.")
B = ("Give it 7–14 days during the anxiety phase and then stop, unless it's unmistakably helping with acute glutamate "
     "storms and you're no flatter than before. Stop it right away if you get any of the stop signs in [the Agmatine "
     "Warning at the top](" + WARN + "). Don't take it on the days you do a [D-Serine session](" + DSER + ") (DCS counts "
     "too), or keep it at least 12–24 hours away from the session. The session needs the NMDA "
     "receptor open so the learning can lock in, and agmatine brakes that same receptor.")


def plain(s):
    import re
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)


# checks-1207b2: ag3 AI 100% High (9627bd91), ag4 AI 100% High (3a9fe58a). Both say again what the article already said:
# ag3 the Governor's storm and the Warning's reasons, ag4 the "opposite ways on the NMDA receptor" reason his Important
# conflict line gives before pointing here "for exact timing". His fix of my agmatine conflict line (his way 38, "yours
# was way bloated") kept only what the reader acts on: what can't go together, the reason at the level they act on, and
# where the timing is; his way 40, a paragraph that keeps every detail. So the block says each thing once, leaning on
# the Governor and the Warning for the why, and the D-Serine line says only the timing his conflict line points to (he
# dropped DCS there himself). One paragraph:
LEAN = ("Agmatine Sulfate (Optional Trial): Try it when it's the hot, itchy, reactive kind of storm from [The "
        "Governor](" + GOV + "). Start with 250–500mg in the morning or early afternoon for 3 days, and if it clearly "
        "helps and your mood doesn't go flat, go up to 500mg once or twice a day, but not over 1g a day. Don't use it if "
        "you're already numb, low-drive, depressed, dissociated or sedated, heading into the Void, or your blood pressure "
        "runs low, since it's a brake and can take you further down. Give it 7–14 days during the anxiety phase and then "
        "stop, unless it's unmistakably helping with storms and you're no flatter than before, and stop right away at any "
        "of the stop signs in [the Agmatine Warning at the top](" + WARN + "). On a D-Serine session day, skip it, or keep "
        "it at least 12–24 hours away from the session.")


# checks-1207b3: LEAN AI 100% High (31a3bcf7). Control, checks-1207b4: his P84 as it stands read Human High (a47d60ed), so
# the detector hasn't moved; seven texts of mine today read AI 100% High. What his High instruction texts have and mine
# don't is a person in them: P84 ("I can't say", "I wouldn't use it unless a trip gets too stormy"), his uridine and
# 5-HTP steps ("like Scott did", "whichever works best for you"); mine are instructions with nobody giving them (his way
# 33, his own experience told without him in it). So the recommendations are his, said as his: "I'd", "I wouldn't".
# Nothing about his life is added; these are the protocol's own doses and rules, which are his recommendations.
VOICE = ("Agmatine Sulfate (Optional Trial): I'd only try it for the hot, itchy, reactive kind of storm from [The "
         "Governor](" + GOV + "). Start with 250–500mg in the morning or early afternoon for 3 days, and if it clearly "
         "helps and your mood doesn't go flat, you can go up to 500mg once or twice a day, but I wouldn't go over 1g a "
         "day. If you're already numb, low-drive, depressed, dissociated or sedated, heading into the Void, or your blood "
         "pressure runs low, I'd leave it out, since it's a brake and can take you further down. I'd also stop after 7–14 "
         "days of the anxiety phase, unless it's unmistakably helping with storms and you're no flatter than before, and "
         "right away at any of the stop signs in [the Agmatine Warning at the top](" + WARN + "). On a D-Serine session "
         "day, skip it, or keep it at least 12–24 hours away from the session.")


# checks-1207b5: VOICE AI 100% High (0d373ab3). Eight texts of mine today read AI 100% High (four menu, four agmatine),
# with his P84 reading Human High in the same session: the regression case neuro-potassium-evidence-20261206 holds here
# too (my wording of his moves reads AI). So the content goes to him as question 81 (card C04: a content change he
# approves goes in, its humanizing stays mine). PROPOSED is LEAN with the fit details his post has and the Governor
# doesn't (compulsions, an inflamed or nerve-pain body), so nothing in the block is lost:
PROPOSED = ("Agmatine Sulfate (Optional Trial): Try it when it's the hot, itchy, reactive kind of storm from [The "
            "Governor](" + GOV + "), especially with ruminating or compulsions, or if your body feels inflamed or has "
            "nerve pain. Start with 250–500mg in the morning or early afternoon for 3 days, and if it clearly helps and "
            "your mood doesn't go flat, go up to 500mg once or twice a day, but not over 1g a day. Don't use it if you're "
            "already numb, low-drive, depressed, dissociated or sedated, heading into the Void, or your blood pressure "
            "runs low, since it's a brake and can take you further down. Give it 7–14 days during the anxiety phase and "
            "then stop, unless it's unmistakably helping with storms and you're no flatter than before, and stop right "
            "away at any of the stop signs in [the Agmatine Warning at the top](" + WARN + "). On a D-Serine session day, "
            "skip it, or keep it at least 12–24 hours away from the session.")
