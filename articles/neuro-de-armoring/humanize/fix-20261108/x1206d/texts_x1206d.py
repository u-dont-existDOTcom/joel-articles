"""Round x1206d (2026-12-06, after card W-P73): the Glutamate Shield's sulforaphane lines. Checked first: "a Guardian
of the Proteasome, preventing the premature degradation of the cleanup machinery you are working so hard to build"
refers to nothing in the article (no cleanup machinery is built anywhere in it). What holds and ties sulforaphane to
the section: it switches on Nrf2, which makes more glutathione, which the brain builds partly from glutamate; 100
micromoles a day of broccoli sprout extract for 7 days raised glutathione in 9 healthy people's blood by about a third,
and in parts of the brain (Sedlak 2018, PMC5981770); in rat brain cells, more glutathione slowed how fast they fired
(Johns Hopkins, 2019, on the PNAS paper). A changed point (E348): it goes to him on a card with its sources."""
import re

OLD_FN = ("Function: It acts as a \"Guardian of the Proteasome,\" preventing the premature degradation of the cleanup "
          "machinery you are working so hard to build. Sulforaphane is also a potent Nrf2 activator; if you are in a "
          "\"Glutamate Storm,\" it helps clear oxidative stress.")
NEW_FN = ("Function: Sulforaphane switches on Nrf2, your cells' own antioxidant switch, and one thing it makes more of "
          "is glutathione, which your brain builds partly out of glutamate. When 9 healthy people took broccoli sprout "
          "extract for a week, the glutathione in their blood went up by about a third, and it rose in parts of their "
          "brains too ([Sedlak, et al, 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5981770/)). In rat brain cells, "
          "more glutathione slowed how fast the cells fired ([Johns Hopkins Medicine, 2019](https://www.hopkinsmedicine."
          "org/news/newsroom/news-releases/2019/05/broccoli-sprout-compound-may-restore-brain-chemistry-imbalance-linked-"
          "to-schizophrenia)), so in a Glutamate Storm, sulforaphane may help tie up some of the extra glutamate, along "
          "with the oxidative stress that comes with it.")
SPROUTS = "Sulforaphane from 1 cup of broccoli sprouts (which also contain the myrosinase needed)."
NAC = "NAC: 1.8g – 2.4g (divided doses). *Turns down glutamate release.*"


def plain(t):
    return re.sub(r'\[([^\]]+)\]\(([^()]|\([^)]*\))+\)', lambda m: m.group(1), t).replace('*', '')

# Round checks-1206d2: the first try read AI-Assisted (a18d1e32); in its stretch the first sentence Human Low, the studies
# AI Low. The payoff for this section (what it may do in a Glutamate Storm) came last, with a tacked-on tail ("along
# with the oxidative stress that comes with it"); said first, the tail gone ("antioxidant switch" already says it).
NEW_FN2 = ("Function: In a Glutamate Storm, sulforaphane may help tie up some of the extra glutamate. It switches on Nrf2, "
           "your cells' own antioxidant switch, and one thing it makes more of is glutathione, which your brain builds "
           "partly out of glutamate. When 9 healthy people took broccoli sprout extract for a week, the glutathione in "
           "their blood went up by about a third, and it rose in parts of their brains too ([Sedlak, et al, 2018](https://"
           "pmc.ncbi.nlm.nih.gov/articles/PMC5981770/)). In rat brain cells, more glutathione slowed how fast the cells "
           "fired ([Johns Hopkins Medicine, 2019](https://www.hopkinsmedicine.org/news/newsroom/news-releases/2019/05/"
           "broccoli-sprout-compound-may-restore-brain-chemistry-imbalance-linked-to-schizophrenia)).")
