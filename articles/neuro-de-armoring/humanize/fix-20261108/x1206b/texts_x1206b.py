"""Round x1206b (2026-12-06, from 15:27 UTC): the PS part after his answers to questions 76 and 77 and his dose pick.
76: "it can indicate high cortisol. other things can also cause it." 77: "i only know about PS with scott, i don't have
info about PS + PA and the dose response curve there looks hard to predict so i'm recommending PS itself"; dose for
plain PS, asked in the chat at 15:29: "800 mg/day". Version A of a Fable writer taught with his 16 fixed pairs in full
(BRIEF-PS.txt, OUT-PS.json), with two trims of mine: the ACTH gloss (the reader acts on cortisol) and "first-hand"
(Scott's PS is his friend's experience, not his own)."""
import re

U = 'https://ibogaqueen.substack.com/i/181671197/dopamine-receptor-burnout-daws-pattern-uridine-monophosphate'
DOSE = ("Dose: Take about 800 mg of plain PS a day, earlier in the day. Why 800 mg? Because that's the dose of plain PS "
        "that blunted the cortisol response to hard exercise when healthy men took it for 10 days ([Monteleone, et al, "
        "1992](https://pubmed.ncbi.nlm.nih.gov/1325348/)). A later study reports that 400 mg a day of plain PS didn't "
        "blunt it, although in that study's own test, 600 mg a day for 10 days did lower the cortisol peak after moderate "
        "exercise ([Starks, et al, 2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC2503954/)). You'll also see a \"PS "
        "complex\" for sale, which is PS mixed with another fat, phosphatidic acid (PA). I'm not recommending that mix, "
        "because its dose response looks hard to predict: it worked at 400 mg in the mental stress test studies, but its "
        "600 and 800 mg doses didn't ([Hellhammer, et al, 2004](https://edoc.unibas.ch/8375)). Plain PS is also the only "
        "kind I know about, from Scott. Just make sure the bottle says phosphatidylserine, because phosphatidylcholine "
        "(PC) has almost the same name, and it won't lower your cortisol. We use PC in this protocol for something else, "
        "as a source of choline (see [the uridine section below](" + U + ")).")
FOOD = ("Food instead of capsules: If you'd rather not take capsules, this is one of the few supplements you can get "
        "enough of from eating fish. Atlantic mackerel has the most (~480 mg/100g), so about 170g of it gives you the "
        "800 mg dose, though the studies tested capsules, not fish. Herring has ~360 mg, and tuna less (~194 mg), but "
        "tuna's not one to eat every day anyway, because of the mercury.")
CATCH = ("⚠️ The catch, again: what if your cortisol isn't actually high? Then PS probably won't do much for you. In the "
         "main trial, which used the PS-and-PA mix at 400 mg, the mix calmed the cortisol response to stress in "
         "chronically stressed men, but did nothing in men who weren't very stressed, and no group's cortisol went too "
         "low ([Hellhammer, et al, 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4237891/)). Still, the trials mostly "
         "didn't check for feeling flat, numb or losing your drive, so if PS does that to you, stop taking it rather than "
         "pushing through with a higher dose.")
FEEL_OLD_OPEN = ("How you feel can't tell you whether your cortisol is high, since being wired, tired or flat can come "
                 "with high or low cortisol alike. Only a lab test can tell the difference, like a 4-point salivary "
                 "cortisol test, which samples your saliva 4 times from morning to night. But adrenal disease does show "
                 "physical signs, and")
FEEL_NEW_OPEN = ("Being \"wired but tired\" can indicate high cortisol, but other things can also cause it, even low "
                 "cortisol, so how you feel can't tell you for sure. Only a lab test can tell the difference, like a "
                 "4-point salivary cortisol test, which samples your saliva 4 times from morning to night. Adrenal "
                 "disease does show physical signs though, and")
P5_OLD = "Phosphatidylserine about 400 mg earlier in the day only if you fit the high-cortisol profile"
P5_NEW = "Phosphatidylserine (plain PS) about 800 mg earlier in the day only if you fit the high-cortisol profile"


def plain(t):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)

# Round checks-1206h3, one change each (lesson bad-trips-2026-12-06a): in the section (025610ba) only the catch's hook
# read below High (Medium 11, Low 9: "what if your cortisol isn't actually high? Then PS probably won't do much for
# you."), and by itself the catch's last sentence read Medium 33 (8a7862e4).
HOOK_OLD = "what if your cortisol isn't actually high? Then PS probably won't do much for you."
HOOK_NEW = "if your cortisol isn't actually high, PS probably won't do much for you."
END_OLD = "stop taking it rather than pushing through with a higher dose."
END_NEW = "stop taking it instead of raising the dose."

# Round checks-1206h4: by itself the catch's last sentence read below High in all three versions (8a7862e4, a6e397d6,
# 6a250c9a) since the reason after "a higher dose" was cut; the version that read High had one. The reason that holds
# for his 800 mg: it's already the highest dose the cortisol studies of plain PS tested (Monteleone 1992 800 mg, Starks
# 2008 600 mg, 400 mg in both reports).
END_REASON = ("stop taking it rather than pushing through with a higher dose, since 800 mg is already the most the "
              "cortisol studies tested.")

# Round checks-1206h5: the reason clause turned the last sentence AI High (7724d523). What a reader trips on is the
# sentence's own logic: "the trials mostly didn't check for X, so if PS does that to you, stop" hides who does what.
# Said with its doers (R-doer): what the trials looked at, and the reader noticing it.
LAST_OLD = ("Still, the trials mostly didn't check for feeling flat, numb or losing your drive, so if PS does that to "
            "you, stop taking it rather than pushing through with a higher dose.")
LAST_NEW = ("But the trials mostly didn't look at whether PS can leave you feeling flat, numb or without drive, so if "
            "you notice that, stop taking it rather than upping the dose.")

# Round checks-1206h7: in the section the hook sentence alone stayed Medium (18 words, 2811d32a and 0ccda061). The
# reader's payoff, what PS won't do, comes after the condition; said point first, with "actually" gone.
HOOK_NEW2 = "PS probably won't do much for you if your cortisol isn't high."

# After read-1206d F1.6: "the only kind I know about, from Scott" read as contradicting the mix's studies just before it.
# What he said ("i only know about PS with scott") is about what he has seen work.
SCOTT_OLD = "Plain PS is also the only kind I know about, from Scott."
SCOTT_NEW = "Plain PS is also the only kind I've seen work, with Scott."
DOSE2 = DOSE.replace(SCOTT_OLD, SCOTT_NEW)
