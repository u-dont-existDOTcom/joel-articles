"""Round x1206c (2026-12-06, from 17:10 UTC, his "continue, don't stop until you need help"): the potassium stretch of
Strategy A, written as one piece (lesson bad-trips-2026-12-06a) with the lessons of the day: a real thing grounds by its
detail at its first mention (12-06e), the payoff first, a doer for every act, no line that fits any situation (12-06b).
The details come from the science record (sci-p23/SCIENCE-P23.md): Pariury 2019 was a review of 16 children with
leukemia on corticosteroids, 13 helped by potassium chloride with no adverse effects; Torres 2008 a diet trial, mood a
little better on lower sodium and more potassium, more potassium with less fatigue; Na 2022 4,213 Chinese adults over
50. The US label's % Daily Value for potassium is a share of 4,700 mg; 99 mg is about 2% of it."""
import re

NIH = '[NIH, 2022](https://ods.od.nih.gov/factsheets/Potassium-HealthProfessional/)'
P1 = ("The Science: Potassium may help with the mood side of high cortisol. Children with leukemia are given steroid "
      "drugs, which act like cortisol, and those drugs often bring mood and behavior problems; in a review of 16 such "
      "kids, potassium supplements helped 13 of them, with no side effects ([Pariury, et al, 2019](https://pubmed.ncbi."
      "nlm.nih.gov/31538841/)). Adults in a diet trial also had slightly better mood and less fatigue when they ate more "
      "potassium and less salt ([Torres, et al, 2008](https://pubmed.ncbi.nlm.nih.gov/18466657/)), and some folks online "
      "say potassium helped them [feel emotions again](https://www.reddit.com/r/POTS/comments/1go5xl1/did_anybody_notice_"
      "how_potassium_makes_you/), or tie their [panic attacks to low potassium](https://www.reddit.com/r/Anxietyhelp/"
      "comments/1d52hl6/low_potassium_an_issue_for_anyone/). Your nerves need potassium to fire and reset (" + NIH + "), "
      "and people who eat more of it keep sharper thinking and memory as they get older ([Na, et al, 2022](https://doaj."
      "org/article/335f413ec4a5414d8abb24b26101837e)), though not every study agrees, and we don't know yet if extra "
      "helps when you already get enough.")
P2 = ("Most of us don't get enough, though--only about 3 in 10 Americans reach even the official Adequate Intake of "
      "2,600 mg a day for women and 3,400 mg for men ([Dietary Guidelines Advisory Committee, 2024](https://www."
      "dietaryguidelines.gov/sites/default/files/2024-12/Part%20D_Ch%201_%20Data%20Analysis_FINAL_508.pdf)), while "
      "Stone Age diets are estimated to have had more than 4 times the potassium we eat now ([Sebastian, et al, 2006]"
      "(https://pubmed.ncbi.nlm.nih.gov/17275582/)). So eating closer to a paleo diet probably does more than adding a "
      "couple of potatoes, but the potatoes and greens below are the easy way to start. You'll need even more than most "
      "people if you're losing potassium through diarrhea, diuretics or certain inherited kidney conditions (" + NIH +
      "; [Cruz, et al, 2001](https://pubmed.ncbi.nlm.nih.gov/11168953/)). Potassium also brings high blood pressure "
      "down ([Aburto, et al, 2013](https://pubmed.ncbi.nlm.nih.gov/23558164/)), which helps on Strategy A, since the BHB "
      "salts bring their own sodium.")
P3 = ("The Target: 4,700 mg of potassium a day. That's the Daily Value US food labels use, so a label's \"% DV\" for "
      "potassium is a share of 4,700 mg, and it was the official recommendation before 2019, which is why it's higher "
      "than the Adequate Intake above. If you have kidney disease or take an ACE inhibitor or an ARB (blood pressure "
      "drugs that hold on to potassium), check with your doctor before eating this much, since potassium can build up "
      "in your blood (" + NIH + ").")
P4 = ("The Source: Food, because pills can't get you there. Potassium pills sold without a prescription in the US hold "
      "at most 99 mg, about 2% of the target, since the FDA has tied bigger potassium chloride pills to injuries of the "
      "small bowel, so bigger doses are by prescription.")
HEAD = ("If on Crisis Mode, Strategy A (BHB Salts / Low-Sugar Diet):\n\nSodium: Standard intake. DO NOT load extra salt "
        "(Risk of High Blood Pressure).\n\nPotassium:")
MENU = ("The Menu (The \"Shield\" Foods):\n\nPotato (Baked with skin): ~925 mg.\n\nBeet Greens (Cooked): ~1,300 mg per "
        "cup.\n\nSalmon: ~1,000 mg per filet.\n\nAvocado: ~700-900 mg.\n\nCoconut Water: ~600 mg per cup.\n\nThe Strategy: "
        "Eat 2 large potatoes and 2 cups of greens every single day. That gets you close to the target, and the rest "
        "comes from your other food.")
STRETCH = '\n\n'.join([HEAD, P1, P2, P3, P4, MENU])


def plain(t):
    return re.sub(r'\[([^\]]+)\]\(([^()]|\([^)]*\))+\)', lambda m: m.group(1), t)

# Round checks-1206c2: a causally different try, the cut (his P61 and P69 fixes cut a third to half): the evidence
# without the mechanism line and the second hedge; the target as the older recommendation still on food labels.
P1_CUT = ("The Science: Potassium may help with the mood side of high cortisol. In a review of 16 children with leukemia "
          "whose steroid drugs, which act like cortisol, had brought on mood and behavior problems, potassium supplements "
          "helped 13 ([Pariury, et al, 2019](https://pubmed.ncbi.nlm.nih.gov/31538841/)). Adults in a diet trial were in a "
          "slightly better mood and less tired when they ate more potassium and less salt ([Torres, et al, 2008](https://"
          "pubmed.ncbi.nlm.nih.gov/18466657/)), and online some folks say it helped them [feel emotions again](https://www."
          "reddit.com/r/POTS/comments/1go5xl1/did_anybody_notice_how_potassium_makes_you/) or tie their [panic attacks to "
          "low potassium](https://www.reddit.com/r/Anxietyhelp/comments/1d52hl6/low_potassium_an_issue_for_anyone/). People "
          "who eat more of it also tend to keep their memory better as they age ([Na, et al, 2022](https://doaj.org/article/"
          "335f413ec4a5414d8abb24b26101837e)), though not every study agrees.")
P34_CUT = ("The Target: 4,700 mg of potassium a day, the older official recommendation, still used as the Daily Value on "
           "US food labels, so a label's \"% DV\" for potassium tells you how much of it a food covers. Check with your "
           "doctor first if you have kidney disease or take an ACE inhibitor or an ARB, blood pressure drugs that hold on "
           "to potassium, since it can build up in your blood (" + NIH + ").\n\nThe Source: Food. Pills sold without a "
           "prescription in the US hold at most 99 mg of potassium, about 2% of the target, and bigger doses need a "
           "prescription because the FDA has tied bigger potassium chloride pills to injuries of the small bowel.")
