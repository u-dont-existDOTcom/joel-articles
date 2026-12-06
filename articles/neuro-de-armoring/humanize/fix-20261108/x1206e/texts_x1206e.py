"""Round x1206e (2026-12-06, from 20:55 UTC): the potassium stretch of Strategy A redone for the reader first, after Joel
refused card W-P73 ("In a review..." where is that coming from? no introduction? why should i read?"; lesson
neuro-2026-12-06f). Written before any Pangram check (R-reads-well-first), clause by clause (clause_audit_brief.md):

- The reader has just read "Sodium: Standard intake. DO NOT load extra salt (Risk of High Blood Pressure)." and is
  setting up Strategy A's electrolytes. The question they bring to "Potassium:" is why, how much, and from what. So the
  science opens on why this reader eats more of it: the BHB salts bring their own sodium, and potassium offsets it
  (blood pressure, Aburto 2013; the mood trial, Torres 2008, more potassium with less salt). The post's own reason (the
  nerves' "brakes") was checked on 2026-11-08 and runs the wrong way (sci-p23/SCIENCE-P23.md), so it isn't brought back.
- Each study comes after the claim it shows: the mood claim, then the bridge (steroid drugs act like cortisol), then the
  16 children. No sentence opens on a study (tells_lint O83).
- The shortfall paragraph keeps k2b's first sentence (Human High alone, 3652f552); its "though" answers the line before
  it, "we don't know yet if extra helps when you already get enough", as it did in x1206c.
- After the taught reader's read (READ-K.md), each of its marks judged as a lead: the sodium-to-blood-pressure link said;
  mood said before its studies, the steroid bridge before the 16 children; the online reports tied to the studies; the
  hedges split from the memory finding; who needs more moved after the number it needs, with the kind of water pill and
  kidney condition named so it can't read as the top warning's opposite; the target's reason (still far below the Stone
  Age amount, his point); the 99mg cap's reason before the prescription.
- The doctor step is cut here: the warnings at the top of the article say it in full ("consult a doctor first if you
  have kidney disease or heart conditions, or take a blood pressure drug that holds on to potassium. Those are the ACE
  inhibitors and ARBs ...") and link to this section (his rule: the cautions in one place, not repeated).
- Units without a space (his answer of 20:55 UTC).
"""
import re

NIH = '[NIH, 2022](https://ods.od.nih.gov/factsheets/Potassium-HealthProfessional/)'
P1 = ("The Science: On Strategy A, the BHB salts bring their own sodium, which can push your blood pressure up, and eating "
      "more potassium brings it back down ([Aburto, et al, 2013](https://pubmed.ncbi.nlm."
      "nih.gov/23558164/)). Potassium seems to help with mood too. People in a diet trial who ate more of it and less "
      "salt ended up in a slightly better mood and less tired ([Torres, et al, 2008](https://pubmed.ncbi.nlm.nih.gov/"
      "18466657/)). It may help with the mood problems that high cortisol brings on, judging by steroid drugs, which "
      "act like cortisol. When they brought on mood and behavior problems in 16 children with leukemia, potassium "
      "supplements eased those problems in 13 of them ([Pariury, et al, 2019](https://pubmed.ncbi.nlm.nih.gov/31538841/"
      ")). Folks online report the same kind of thing, with some tying their [panic attacks to low potassium](https://www."
      "reddit.com/r/Anxietyhelp/comments/1d52hl6/low_potassium_an_issue_for_anyone/) and others saying potassium helped "
      "them [feel emotions again](https://www.reddit.com/r/POTS/comments/1go5xl1/did_anybody_notice_how_potassium_makes_"
      "you/). People who eat more of it also tend to keep their memory better as they age ([Na, et al, 2022](https://"
      "doaj.org/article/335f413ec4a5414d8abb24b26101837e)), although not every study agrees. And we don't know yet if "
      "extra helps when you already get enough.")
P2 = ("Most of us fall short, though--only about 3 in 10 Americans reach even the official Adequate Intake of "
      "2,600mg a day for women and 3,400mg for men ([Dietary Guidelines Advisory Committee, 2024](https://www."
      "dietaryguidelines.gov/sites/default/files/2024-12/Part%20D_Ch%201_%20Data%20Analysis_FINAL_508.pdf)). Stone Age "
      "diets are estimated to have had more than 4 times the potassium we eat now ([Sebastian, et al, 2006](https://"
      "pubmed.ncbi.nlm.nih.gov/17275582/)), so eating closer to a paleo diet probably gets you more potassium than "
      "adding a couple of potatoes would, but the potatoes and greens in the menu below are the easy way to start.")
P3 = ("The Target: Aim for 4,700mg of potassium a day. That's the older official recommendation, higher than the Adequate Intake "
      "above but still far less than Stone Age diets had. US food labels use it for their Daily Value, so a label's "
      "\"% DV\" for potassium tells you how much of the 4,700mg a food gives you. You'll need more than that if you're losing "
      "potassium, as with diarrhea, a water pill that flushes it out, or an inherited condition that makes your kidneys "
      "pass too much of it (" + NIH + "; [Cruz, et al, 2001](https://pubmed.ncbi.nlm.nih.gov/11168953/)).")
P4 = ("The Source: Food, because potassium pills sold without a prescription in the US hold at most 99mg, about 2% of "
      "the target. The FDA has tied larger doses of potassium chloride to injuries of the "
      "small bowel, so anything stronger needs a prescription.")
HEAD = ("If on Crisis Mode, Strategy A (BHB Salts / Low-Sugar Diet):Sodium: Standard intake. DO NOT load extra salt "
        "(Risk of High Blood Pressure).\n\nPotassium:")
MENU = ("The Menu (The \"Shield\" Foods):\n\nPotato (Baked with skin): ~925mg.\n\nBeet Greens (Cooked): ~1,300mg per "
        "cup.\n\nSalmon: ~1,000mg per filet.\n\nAvocado: ~700-900mg.\n\nCoconut Water: ~600mg per cup.\n\nThe Strategy: "
        "Eat 2 large potatoes and 2 cups of greens every single day. That gets you close to the target, and the rest "
        "comes from your other food.")
STRETCH = '\n\n'.join([HEAD, P1, P2, P3, P4, MENU])


def plain(t):
    return re.sub(r'\[([^\]]+)\]\(([^()]|\([^)]*\))+\)', lambda m: m.group(1), t)


# The Glutamate Shield's sulforaphane paragraph, redone the same way (card W-P76 refused with W-P73). The reader has just
# read "2. The Glutamate Shield (Anxiety):" and "Sulforaphane from 1 cup of broccoli sprouts". The question: what does it
# do for a Glutamate Storm, and does it do it in people? Both things the post says it does come first (tie up glutamate;
# clear the oxidative stress, the post's own point, which W-P76 had dropped); then how (Nrf2, glutathione built partly
# from glutamate); then each study after the claim it shows, none opening its sentence. "Guardian of the Proteasome ...
# the cleanup machinery you are working so hard to build" stays cut: nothing in the article builds cleanup machinery, so
# the reader can't place it or act on it (x1206d/RESULTS.md).
FN = ("Function: In a Glutamate Storm, sulforaphane may help tie up some of the extra glutamate and clear the oxidative "
      "stress that comes with it. It does both by switching on Nrf2, your cells' own antioxidant switch, which makes "
      "more glutathione, an antioxidant your brain builds partly out of glutamate. We've seen that in people too, since "
      "glutathione went up by about a third in the blood of 9 healthy volunteers who took broccoli sprout extract for a "
      "week, and it rose in parts of their brains as well ([Sedlak, et al, 2018](https://pmc.ncbi.nlm.nih.gov/articles/"
      "PMC5981770/)). And more glutathione may calm the brain down, since rat brain cells fired more slowly when they had "
      "more of it ([Johns Hopkins Medicine, 2019](https://www.hopkinsmedicine.org/news/newsroom/news-releases/2019/05/"
      "broccoli-sprout-compound-may-restore-brain-chemistry-imbalance-linked-to-schizophrenia)).")
SPROUTS = "Sulforaphane from 1 cup of broccoli sprouts (which also contain the myrosinase needed)."
NAC = "NAC: 1.8g – 2.4g (divided doses). *Turns down glutamate release.*"


# Batch checks-1206e2, after checks-1206e1 (k1f AI, last window AI High over the stacked hedges, 155d66c0; k2f and k3f
# Human High alone, 042c96c8, 38c893e9; the target with the source line AI Medium, bbfb01b9; fn3 AI, ff3987ce). None was a
# near miss, so each try is a causally different shape, the claims and sources the same:
# P1A: one claim, its evidence, then the bridge ("Those drugs act like cortisol, so ..."), the hedges in one sentence.
# P1B: his question-then-answer opening (lesson neuro-2026-12-02a), each mood claim with "since"/"because" before its study.
P1A = ("The Science: On Strategy A, the BHB salts bring their own sodium, which can push your blood pressure up, so you "
       "need more potassium to bring it back down (Aburto, et al, 2013). It seems to help with mood too. People in a diet "
       "trial who ate more of it and less salt ended up in a slightly better mood and less tired (Torres, et al, 2008), "
       "and potassium supplements eased the mood and behavior problems that steroid drugs had brought on in 13 of 16 "
       "children with leukemia (Pariury, et al, 2019). Those drugs act like cortisol, so potassium may help with the "
       "moods high cortisol brings on as well, and folks online say similar things, some tying their panic attacks to low "
       "potassium and others saying it helped them feel emotions again. People who eat more of it also tend to keep their "
       "memory better as they age (Na, et al, 2022), though not every study agrees, and we don't know yet if extra helps "
       "when you already get enough.")
P1B = ("The Science: Why eat more potassium on Strategy A? Because the BHB salts bring their own sodium, which can push "
       "your blood pressure up, and potassium brings it back down (Aburto, et al, 2013). It seems to help with mood too, "
       "since people in a diet trial who ate more of it and less salt ended up in a slightly better mood and less tired "
       "(Torres, et al, 2008). It may even help with the mood problems high cortisol brings on, because when steroid "
       "drugs, which act like cortisol, brought on mood and behavior problems in 16 children with leukemia, potassium "
       "supplements eased them in 13 (Pariury, et al, 2019). Folks online say similar things, with some tying their panic "
       "attacks to low potassium and others saying it helped them feel emotions again. People who eat more of it also "
       "tend to keep their memory better as they age (Na, et al, 2022), though not every study agrees, and we don't know "
       "yet if extra helps when you already get enough.")
# The source line: the cap and its reason in his plainer order (S1), or the cap, then the prescription with its reason (S2).
P4S1 = ("The Source: Food. Without a prescription, potassium pills in the US only go up to 99mg, about 2% of the target, "
        "because the FDA has tied larger doses of potassium chloride to injuries of the small bowel.")
P4S2 = ("The Source: Food only, since the potassium pills you can buy without a prescription in the US stop at 99mg, about "
        "2% of the target. Anything stronger needs a prescription, because the FDA has tied larger doses of potassium "
        "chloride to injuries of the small bowel.")
# Sulforaphane: the payoff as what it does for the storm ("may help calm a Glutamate Storm by ..."), "in people" as the
# tie before the study (FN4); or his question-then-answer opening (FN5).
FN4 = ("Function: Sulforaphane may help calm a Glutamate Storm by tying up some of the extra glutamate and clearing the "
       "oxidative stress that comes with it. It switches on Nrf2, the switch for your cells' own antioxidants, and one of "
       "those is glutathione, which your brain makes partly out of glutamate. In people, a week of broccoli sprout extract "
       "raised glutathione by about a third in the blood of 9 healthy volunteers, and in parts of their brains too "
       "(Sedlak, et al, 2018), which may calm things down, since rat brain cells fired more slowly when they had more of "
       "it (Johns Hopkins Medicine, 2019).")
FN5 = ("Function: Why sulforaphane in a Glutamate Storm? Because it may tie up some of the extra glutamate and clear the "
       "oxidative stress that comes with it, by switching on Nrf2, the switch for your cells' own antioxidants. One of "
       "those antioxidants is glutathione, which your brain makes partly out of glutamate, and in people, a week of "
       "broccoli sprout extract raised it by about a third in the blood of 9 healthy volunteers, and in parts of their "
       "brains too (Sedlak, et al, 2018). More glutathione may also calm the brain down, since rat brain cells fired more "
       "slowly when they had more of it (Johns Hopkins Medicine, 2019).")


# Batch checks-1206e3, after checks-1206e2 (k1g and k1h worse than k1f, de21d5f6 and eb2bbe1a; the source as one plain
# sentence, k34g, Human High with the target, 90e90681: P4S1 goes in; fn4 and fn5 AI, 2c4c8389, e1c561ea).
# P1C: the stacked-hedge ending, AI High in all three, goes: P1 ends on the online reports, the hedge opens the
# shortfall paragraph (P2C), where "but few of us do" answers it; "It seems to help your brain too" says the point
# for mood and memory together before their studies.
P1C = ("The Science: On Strategy A, the BHB salts bring their own sodium, which can push your blood pressure up, and "
       "eating more potassium brings it back down ([Aburto, et al, 2013](https://pubmed.ncbi.nlm.nih.gov/23558164/)). It "
       "seems to help your brain too. People in a diet trial who ate more potassium and less salt ended up in a slightly "
       "better mood and less tired ([Torres, et al, 2008](https://pubmed.ncbi.nlm.nih.gov/18466657/)), and people who "
       "eat more of it tend to keep their memory better as they age ([Na, et al, 2022](https://doaj.org/article/"
       "335f413ec4a5414d8abb24b26101837e)), though not every study agrees. Potassium supplements even eased the mood and "
       "behavior problems that steroid drugs, which act like cortisol, had brought on in 13 of 16 children with leukemia "
       "([Pariury, et al, 2019](https://pubmed.ncbi.nlm.nih.gov/31538841/)). And folks online say potassium helped them "
       "[feel emotions again](https://www.reddit.com/r/POTS/comments/1go5xl1/did_anybody_notice_how_potassium_makes_you/"
       "), or tie their [panic attacks to low potassium](https://www.reddit.com/r/Anxietyhelp/comments/1d52hl6/low_"
       "potassium_an_issue_for_anyone/).")
P2C = P2.replace("Most of us fall short, though--only", "We don't know yet if extra helps when you already get enough, but "
                 "few of us do--only")
# The sulforaphane line short, as the Shield's other lines are (NAC's is one phrase): both things it does, how, and the
# one study that shows the how in people; the rat cells and the numbers go (my additions of x1206d, never in his post).
FN6 = ("Function: In a Glutamate Storm, sulforaphane may help tie up some of the extra glutamate and clear the oxidative "
       "stress that comes with it. It switches on Nrf2, your cells' own antioxidant switch, which makes more glutathione, "
       "and your brain builds glutathione partly out of glutamate. A week of broccoli sprout extract was enough to raise "
       "it in people's blood and in parts of their brains ([Sedlak, et al, 2018](https://pmc.ncbi.nlm.nih.gov/articles/"
       "PMC5981770/)).")


# Batch checks-1206e4, after checks-1206e3 (k1i: the ending now AI-Assisted Low, the Torres-and-memory sentence AI High,
# 30ac710f; k2g, the hedge opening the shortfall paragraph, Human High, b98cc31e; fn6: Human Low over its first sentence,
# AI Medium over the rest, 988a3111). One change each:
# P1D: the memory study said by what it is (4,213 Chinese adults over 50, the science record's x1206c line), in place of
# the hedge "though not every study agrees", which scoping it to one study now says.
P1D = P1C.replace("and people who eat more of it tend to keep their memory better as they age ([Na, et al, 2022](https://doaj.org/"
                  "article/335f413ec4a5414d8abb24b26101837e)), though not every study agrees.",
                  "and in a study of 4,213 Chinese adults over 50, the ones who ate more of it tended to think and remember "
                  "better ([Na, et al, 2022](https://doaj.org/article/335f413ec4a5414d8abb24b26101837e)).")
assert P1D != P1C
# FN7: the how tied to the payoff ("It does both by raising glutathione"), Nrf2 after it as the means.
FN7 = ("Function: In a Glutamate Storm, sulforaphane may help tie up some of the extra glutamate and clear the oxidative "
       "stress that comes with it. It does both by raising glutathione, an antioxidant your brain makes partly out of "
       "glutamate, through Nrf2, which switches on your cells' own antioxidants. A week of broccoli sprout extract was "
       "enough to raise people's glutathione, in their blood and in parts of their brains ([Sedlak, et al, 2018](https://"
       "pmc.ncbi.nlm.nih.gov/articles/PMC5981770/)).")


# Batch checks-1206e5, after checks-1206e4 (fn7 Human Medium, Low, Medium, b7f11abd: a near miss; k1j AI-Assisted Medium,
# AI Low, AI-Assisted Low, 7a4d079b, the AI High gone). One change each from those:
# FN8: the Low window's "through Nrf2, which switches on your cells' own antioxidants" goes; the reader can't act on the
# name, and "an antioxidant" says what it does for them. FN9: the other way, Nrf2 kept, as what sulforaphane switches on.
FN8 = FN7.replace(", through Nrf2, which switches on your cells' own antioxidants.", ".")
FN9 = FN7.replace("It does both by raising glutathione, an antioxidant your brain makes partly out of glutamate, through Nrf2, "
                  "which switches on your cells' own antioxidants.",
                  "It does both by switching on Nrf2, which raises glutathione, an antioxidant your brain makes partly out "
                  "of glutamate.")
assert FN8 != FN7 and FN9 != FN7
# P1E: the AI Low window's two sentences, "It seems to help your brain too." and the two studies joined by "and", become
# the point with its first reason ("since"), then the memory study as its own sentence after "And".
P1E = P1D.replace("It seems to help your brain too. People in a diet trial who ate more potassium and less salt ended up in "
                  "a slightly better mood and less tired ([Torres, et al, 2008](https://pubmed.ncbi.nlm.nih.gov/18466657/)), "
                  "and in a study of 4,213",
                  "It seems to help your brain too, since people in a diet trial who ate more potassium and less salt ended "
                  "up in a slightly better mood and less tired ([Torres, et al, 2008](https://pubmed.ncbi.nlm.nih.gov/"
                  "18466657/)). And in a study of 4,213")
assert P1E != P1D


# After the compare read of fn8 (read-1206f/READER-1.md): F1.1, lost: the post's proteasome point, which x1206d cut as
# pointing at nothing; it does hold in a sourced form, and "the cleanup machinery you are working so hard to build" is
# the autophagy the keto weeks are for (Part 5: "Strategy B (Keto Diet) for long-term repair (Autophagy)"): in mice,
# sulforaphane raised the proteasome's activities in the brain and body and enhanced autophagy (Liu, et al, 2014,
# PMC3997618, its title and abstract read 2026-12-06). F1.2, unclear: how raising glutathione "ties up" glutamate is
# left to the reader; now said ("building more of it uses some of that glutamate up").
LIU = '[Liu, et al, 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC3997618/)'
FN10 = FN8.replace("an antioxidant your brain makes partly out of glutamate.",
                   "an antioxidant your brain makes partly out of glutamate, so building more of it uses some of that "
                   "glutamate up.") + (" Sulforaphane also seems to help your cells clear out worn-out proteins, the "
                   "repair the keto weeks of Strategy B are for, since in mice it boosted both the proteasome and "
                   "autophagy, the two systems that do that clearing (" + LIU + ").")
assert FN10.count("uses some of that glutamate up") == 1


# checks-1206e10: fn10 read Human Low, Low, Medium, Low (f8eed34a), its stretch High, Medium, High, Medium (a2a63f7a):
# two changes at once from fn8's High. Separated (one change per check, lesson bad-trips-2026-12-06h):
FN11 = FN8 + (" Sulforaphane also seems to help your cells clear out worn-out proteins, the repair the keto weeks of "
              "Strategy B are for, since in mice it boosted both the proteasome and autophagy, the two systems that do "
              "that clearing (" + LIU + ").")
FN12 = FN8.replace("an antioxidant your brain makes partly out of glutamate.",
                   "an antioxidant your brain makes partly out of glutamate, so building more of it uses some of that "
                   "glutamate up.")
assert FN12 != FN8


# checks-1206e11: fn11 (proteasome sentence) High, Medium, High, Medium (1883175e); fn12 ("uses some of that glutamate
# up") High, Medium, High (132e0d37). One change each, on their Medium sentences:
FN13 = FN11.replace("Sulforaphane also seems to help your cells clear out worn-out proteins, the repair the keto weeks of "
                    "Strategy B are for, since in mice it boosted both the proteasome and autophagy, the two systems that do "
                    "that clearing (",
                    "Sulforaphane may also help with the repair the keto weeks of Strategy B are for, where your cells break "
                    "down worn-out proteins, since in mice it boosted both systems that do that, the proteasome and "
                    "autophagy (")
FN14 = FN8.replace("an antioxidant your brain makes partly out of glutamate.",
                   "an antioxidant your brain makes partly out of glutamate, so making more of it uses up some of the "
                   "extra.")
assert FN13 != FN11 and FN14 != FN8


# checks-1206e12: fn13 (the proteasome sentence leading on the repair) Human High in one window (431ca512); fn14 ("so
# making more of it uses up some of the extra") Human High in one window (ae6b41b4). Both together:
FN15 = FN13.replace("an antioxidant your brain makes partly out of glutamate.",
                    "an antioxidant your brain makes partly out of glutamate, so making more of it uses up some of the "
                    "extra.")
assert FN15 != FN13


# The compare read of fn15 (read-1206g): F1.1 "making more of it uses up some of the extra" makes the reader sort out
# "it" and "the extra"; F1.2 the proteasome sentence stacks clauses ("the repair ... are for, where ..., since ... both
# systems that do that"); F1.3 protecting became boosting, kept on purpose (Liu 2014 shows boosting; nothing shows the
# post's "preventing the premature degradation"). FN16 names glutathione and glutamate, and splits the proteasome point:
# the claim and why it is here first, the mice after.
FN16 = FN15.replace("so making more of it uses up some of the extra.",
                    "so making more glutathione uses up some of the extra glutamate.").replace(
    "Sulforaphane may also help with the repair the keto weeks of Strategy B are for, where your cells break down worn-out "
    "proteins, since in mice it boosted both systems that do that, the proteasome and autophagy (",
    "Sulforaphane may also help your cells break down worn-out proteins, which is the repair the keto weeks of Strategy B "
    "are for. It boosted both of the systems that do that, the proteasome and autophagy, in mice (")
assert FN16.count("uses up some of the extra glutamate") == 1 and FN16.count("It boosted both of the systems") == 1
