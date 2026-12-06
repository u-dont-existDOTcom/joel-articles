"""Texts of round x1206a (2026-12-06): the PS dose line, the "Agmatine vs PS vs Phosphatidylcholine" section and the
catch's last clause. OLD is the article at 5db72ded; NEW is what would replace it. Versions come from the taught
writer (BRIEF-DOSE.txt, BRIEF-TOOLS.txt: his 16 fixed pairs in full, then the PS part as it stands) and its answers
(OUT-DOSE.json, OUT-TOOLS.json)."""
import re

U = 'https://ibogaqueen.substack.com/i/181671197/dopamine-receptor-burnout-daws-pattern-uridine-monophosphate'
H04 = '[Hellhammer, et al, 2004](https://edoc.unibas.ch/8375)'
H14 = '[Hellhammer, et al, 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4237891/)'

OLD = {
    'dose': "Dose: about 400 mg/day, taken earlier in the day. In the stress studies, which used a PS complex, 400 mg "
            "blunted the cortisol response, while 200 mg did nothing and 600 or 800 mg didn't either.",
    'tools': "### Agmatine vs PS vs Phosphatidylcholine\n\nDo not confuse these three tools:\n\nPhosphatidylserine (PS) is "
             "the cortisol-floor tool. Use it only for the high-cortisol \"wired and tired\" profile.\n\n"
             "Phosphatidylcholine (PC) is a membrane/choline nutrient. It may support general cell-membrane and "
             "acetylcholine biology, but it is not a targeted cortisol-lowering or glutamate-braking intervention.\n\n"
             "Agmatine is different from both. It is an optional glutamate/NO/imidazoline \"voltage governor.\" It "
             "belongs in the Shield section, not as a replacement for PS or PC. Like PS, it can overcorrect the system: "
             "PS can push low-cortisol people into flatness; agmatine can push already-numb people into more emotional "
             "blunting.\n\n",
    'catch_end': "stop taking it rather than pushing through with a higher dose, since the higher doses didn't work in "
                 "the trial.",
}

DOSE_A = ("Dose: Take about 400 mg a day, earlier in the day. Why 400 mg? Because that's the only dose that blunted the "
          "cortisol response in the stress studies, which used a PS complex rather than plain PS. More wasn't better, "
          "since 600 and 800 mg didn't blunt it (" + H04 + "), and 200 mg did nothing either (" + H14 + ").")
PC_A = (" When you buy PS, check the label, because phosphatidylcholine (PC) has nearly the same name and it's easy to "
        "pick up the wrong bottle. PC is in this protocol too, but as a source of choline (see [the uridine section "
        "below](" + U + ")), so it isn't what we're using to lower cortisol.")
TOOLS_B = ("Don't mix up PS with phosphatidylcholine (PC) when you're buying supplements, since the names are nearly the "
           "same. PS is the one for high cortisol, while PC is one of the protocol's safer nutrients that we use as a "
           "source of choline (see [the uridine section below](" + U + ")). Agmatine is a different tool again, a brake "
           "on NMDA/glutamate signaling, which is why it's kept for [the Glutamate Shield section](https://ibogaqueen."
           "substack.com/i/181671197/2-the-glutamate-shield-anxiety) and isn't a replacement for either of these.")

NEW = {
    'dose': DOSE_A,
    'dose_pc': DOSE_A + PC_A,
    'tools_cut': '',
    'tools_b': TOOLS_B + '\n\n',
    'catch_end': "stop taking it rather than pushing through with a higher dose, since the higher doses didn't work in "
                 "the earlier study.",
}

FOOD = ("Food instead of capsules: If you'd rather not take capsules, this is one of the few supplements you can get "
        "enough of from eating fish. Atlantic mackerel has the most (~480 mg/100g), then herring (~360 mg), with tuna "
        "lower (~194 mg). That means a 200g mackerel fillet has roughly 960 mg of PS in it, more than the 400 mg that "
        "worked, although it's harder to compare when the PS comes in food and isn't isolated. (Just don't make tuna "
        "your daily source, because of the mercury.)")


def plain(t):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t).replace('### ', '')

# Round checks-1206b: one change each from the windows of checks-1206a.
PC_2 = (" Just make sure the bottle says phosphatidylserine, because phosphatidylcholine (PC) has almost the same name, "
        "and it won't lower your cortisol. We use PC in this protocol for something else, as a source of choline (see "
        "[the uridine section below](" + U + ")).")
PC_3 = (" Phosphatidylcholine (PC) is easy to grab by mistake, since the name is almost the same, but it won't lower your "
        "cortisol. It's in this protocol as a source of choline instead (see [the uridine section below](" + U + ")).")
NEW['dose_pc2'] = DOSE_A + PC_2
NEW['dose_pc3'] = DOSE_A + PC_3
CATCH_END_2 = ("stop taking it rather than pushing through with a higher dose, since the higher doses didn't work in the "
               "2004 study.")
CATCH_END_3 = ("stop taking it rather than pushing through with a higher dose, since the higher doses didn't work in the "
               "first study.")
CATCH_END_3 = ("stop taking it rather than pushing through with a higher dose, since the higher doses didn't work in the "
               "studies.")

# Round checks-1206c: the food paragraph beside the dose line with PC note 2; the potassium stretch (taught writer A,
# its first sentence's "because" taken out: the sources don't say nerve firing is why potassium helps mood).
import json as _json, pathlib as _pl
_out = _json.loads((_pl.Path(__file__).parent / 'OUT-POTASSIUM.json').read_text(encoding='utf-8'))
K_A = _out['versions'][0]['text'].replace(
    "The Science: Potassium seems to help mood and thinking, because your nerves need it to fire and reset",
    "The Science: Potassium seems to help mood and thinking, and your nerves need it to fire and reset")
FOOD_3 = FOOD.replace("then herring (~360 mg), with tuna lower (~194 mg).",
                      "then herring (~360 mg). Tuna has less (~194 mg), and it's not one to eat every day anyway, because "
                      "of the mercury.").replace(" (Just don't make tuna your daily source, because of the mercury.)", "")
NEW['food_3'] = FOOD_3

# Round checks-1206d: the food paragraph's last sentence said what "harder to compare" meant; the shortfall's opener
# joined to the sentence that proves it.
FOOD_5 = FOOD_3.replace(
    "That means a 200g mackerel fillet has roughly 960 mg of PS in it, more than the 400 mg that worked, although it's "
    "harder to compare when the PS comes in food and isn't isolated.",
    "A 200g mackerel fillet has roughly 960 mg of PS, more than the 400 mg that worked, although the studies used "
    "capsules, so we don't know for sure that PS from fish works the same way.")
NEW['food_5'] = FOOD_5
K2B_OLD = "Most of us don't get enough, though. Only about 3 in 10 Americans reach"
K2B_NEW = "Most of us don't get enough, though--only about 3 in 10 Americans reach"

# Round checks-1206e: the taught reader's named tells in the two stuck potassium pieces (OUT-POTASSIUM-2.json), fixed
# in its versions 1a and 2a. My edits to them: 1a's "so it makes sense that" (the sources don't tie eating more potassium
# to nerve firing; GPT's check of 2026-11-08) made "and"; "which is why that study matters for this protocol" said as
# what it suggests for this protocol; 2a's "something like" taken off the target (lesson neuro-2026-11-27u: never on a
# dose) and "Potassium" kept lower case as the writer had it.
P1A = ("The Science: Your nerves need potassium to fire and reset ([NIH, 2022](https://ods.od.nih.gov/factsheets/"
       "Potassium-HealthProfessional/)), and getting more of it seems to help both mood and thinking. For mood, we have "
       "a diet trial where people who took in more potassium and less salt had better mood and less fatigue ([Torres, "
       "et al, 2008](https://pubmed.ncbi.nlm.nih.gov/18466657/)). Potassium supplements also eased mood and behavior "
       "problems in 13 of 16 children who were taking steroid drugs ([Pariury, et al, 2019](https://pubmed.ncbi.nlm.nih."
       "gov/31538841/)), and since those drugs mimic cortisol, the stress hormone, potassium may help with the mood side "
       "of high cortisol too. Reports online line up with those studies, since some folks say potassium helped them "
       "[feel emotions again](https://www.reddit.com/r/POTS/comments/1go5xl1/did_anybody_notice_how_potassium_makes_you/"
       "), and others tie their [panic attacks to low potassium](https://www.reddit.com/r/Anxietyhelp/comments/1d52hl6/"
       "low_potassium_an_issue_for_anyone/). As for thinking, people who eat more potassium tend to think and remember "
       "better as they get older ([Na, et al, 2022](https://doaj.org/article/335f413ec4a5414d8abb24b26101837e)), although "
       "the studies don't all agree. What we don't know yet is if extra potassium helps people who already get enough.")
P2A = ("The Target: Aim for 4,700 mg of potassium a day. That's higher than the Adequate Intake I mentioned above, but "
       "it's still an official number, since it's the Daily Value on US food labels, and it was the official "
       "recommendation before 2019.\n\nAsk your doctor before eating that much potassium if you have kidney disease or "
       "take a blood pressure drug that holds on to potassium, like an ACE inhibitor or an ARB, since in both cases "
       "potassium can build up in your blood ([NIH, 2022](https://ods.od.nih.gov/factsheets/Potassium-HealthProfessional/"
       ")).\n\nThe Source: Food only, because potassium supplements sold without a prescription in the US hold at most "
       "99 mg a serving, which won't get you anywhere near 4,700 mg. They're kept that small since the FDA has linked "
       "larger potassium chloride pills to injuries of the small bowel, so bigger doses are by prescription only.")

# Round checks-1206f: in its section the catch read AI (095b3081). Its last clause, "since the higher doses didn't work
# in the ... study", says again what the dose paragraph two paragraphs up now says ("More wasn't better, since 600 and
# 800 mg didn't blunt it"), so it goes (R-cut-repeats); that also ends the question of which study it meant. The food
# paragraph's last sentence says what "harder to compare" meant, in fewer words than food 5.
CATCH_END_4 = "stop taking it rather than pushing through with a higher dose."
FOOD_7 = FOOD_3.replace(
    "That means a 200g mackerel fillet has roughly 960 mg of PS in it, more than the 400 mg that worked, although it's "
    "harder to compare when the PS comes in food and isn't isolated.",
    "That means a 200g mackerel fillet has roughly 960 mg of PS in it, more than twice the 400 mg dose, though the "
    "stress studies tested capsules, not fish.")
NEW['food_7'] = FOOD_7

# Round checks-1206h, after the comparison read read-1206a: F1.6 (what a "PS complex" is), F1.7 ("That means" now
# followed the tuna sentence, and "more than twice the 400 mg dose" beside "more wasn't better" left the reader unsure
# whether a fillet is too much).
DOSE_B = DOSE_A.replace("which used a PS complex rather than plain PS",
                        "which used PS mixed with another fat, phosphatidic acid (PA), rather than plain PS")
NEW['dose_pc2b'] = DOSE_B + PC_2
FOOD_8 = ("Food instead of capsules: If you'd rather not take capsules, this is one of the few supplements you can get "
          "enough of from eating fish. Atlantic mackerel has the most (~480 mg/100g), so about 100g of it gives you the "
          "400 mg dose, though the stress studies tested capsules, not fish. Herring has ~360 mg, and tuna less "
          "(~194 mg), but tuna's not one to eat every day anyway, because of the mercury.")
