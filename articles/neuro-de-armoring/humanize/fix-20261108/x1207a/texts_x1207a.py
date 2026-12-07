"""Round x1207a (2026-12-07, after his "continue" of 00:47 UTC): the Strategy A menu and strategy lines, the last of the
potassium stretch (AI Low 59 over them in the stretch check 66454e45). Read for the reader first:

- The menu's potato, "~925mg", is a medium one (USDA: a medium potato baked with the skin, 173g, about 925mg; a large
  one, 299g, about 1,600mg), while the strategy said "2 large potatoes": the two lines disagreed. With medium potatoes
  the strategy's sum is what it claims, about 4,450mg (2 x 925 + 2 x 1,300), close to the 4,700mg target; with large
  ones it would be about 5,800mg, well past it. So the potatoes are medium in both lines, and the sum is said, since the
  reader is planning a day's food from it (R-explain-hidden-links).
- "2 cups of greens" says beet greens, the greens on the menu: a cup of cooked spinach has about 840mg, not 1,300mg.
- The salmon's "per filet" is half a fillet (USDA, about 150g cooked, about 1,000mg); the avocado is a whole one.
- The list stays a list (R-lists-only-when-needed): the reader picks foods by their numbers. Each item says its serving.
- "every single day" goes to "a day": the emphasis isn't needed once the sum says why two of each.
"""
MENU_OLD = ('The Menu (The "Shield" Foods):\n\nPotato (Baked with skin): ~925mg.\n\nBeet Greens (Cooked): ~1,300mg per cup.\n\n'
            'Salmon: ~1,000mg per filet.\n\nAvocado: ~700-900mg.\n\nCoconut Water: ~600mg per cup.\n\nThe Strategy: Eat 2 '
            'large potatoes and 2 cups of greens every single day. That gets you close to the target, and the rest comes '
            'from your other food.')
ITEMS = ['The Menu (The "Shield" Foods):',
         'Potato, baked with the skin: ~925mg in a medium one.',
         'Beet greens, cooked: ~1,300mg a cup.',
         'Salmon: ~1,000mg in half a fillet.',
         'Avocado: ~700-900mg in a whole one.',
         'Coconut water: ~600mg a cup.',
         "The Strategy: Eat 2 medium potatoes and 2 cups of cooked beet greens a day. That's about 4,450mg, which gets "
         "you close to the target, and the rest comes from your other food."]
MENU = '\n\n'.join(ITEMS)
SOURCE = ("The Source: Food. Without a prescription, potassium pills in the US only go up to 99mg, about 2% of the target, "
          "because the FDA has tied larger doses of potassium chloride to injuries of the small bowel.")


# checks-1207a1: as a list, each item with its serving ("~925mg in a medium one", "in a whole one"), AI 100% alone
# (4c268173) and with the source line before it, which it pulled to AI too (0c0611b1): five labels in the same mold.
# The reader needs the foods and their numbers, which a sentence or two carries as well (R-lists-only-when-needed:
# prose is the default), so the menu becomes two plain sentences and the strategy keeps its sum:
MENU2_P = ("The Menu (The \"Shield\" Foods): A medium potato baked with the skin on gives you about 925mg, and a cup of "
           "cooked beet greens about 1,300mg. Salmon has about 1,000mg in half a fillet, a whole avocado has 700-900mg, "
           "and a cup of coconut water has about 600mg.")
STRAT2 = ("The Strategy: Eat 2 medium potatoes and 2 cups of cooked beet greens a day, which adds up to about 4,450mg. That "
          "gets you close to the target, and the rest comes from your other food.")
MENU2 = MENU2_P + '\n\n' + STRAT2


# checks-1207a2: the same catalog in two sentences, AI 100% High (32866660): a flat list of food-and-number pairs reads as
# a model's whether it is a list or prose. His PS food paragraph, which read High, says how the items relate ("Atlantic
# mackerel has the most ... so about 170g of it gives you the 800mg dose ... Herring has ~360mg, and tuna less"), and
# lesson neuro-2026-12-06g says the relations in words. So the menu says which foods do the work and why, and the
# strategy says how the rest of the menu is used:
MENU3_P = ("The Menu (The \"Shield\" Foods): Cooked beet greens have the most, about 1,300mg a cup, and a medium potato "
           "baked with the skin on has about 925mg, so those two do most of the work. Salmon has about 1,000mg in half a "
           "fillet, a whole avocado has 700-900mg, and a cup of coconut water has about 600mg.")
STRAT3 = ("The Strategy: Eat 2 medium potatoes and 2 cups of cooked beet greens a day. That's about 4,450mg, which gets you "
          "close to the target, and the rest can come from your other food, like the salmon, avocado or coconut water "
          "above.")
MENU3 = MENU3_P + '\n\n' + STRAT3


# m5 (MENU3) voided before it was sent: read for the reader, "so those two do most of the work" isn't what its own numbers
# say (half a fillet of salmon has more than a potato), and it leaves the reader asking why the other three are listed.
# The relations a reader can use are to the target (4,700mg, said in The Target line) and between the foods: 2 cups of
# beet greens are 2,600mg, past half the target; salmon and avocado are about a potato's worth, which is why they're on
# the menu; and the strategy's sum is 250mg short, which other food covers.
MENU4_P = ("The Menu (The \"Shield\" Foods): Cooked beet greens have the most, about 1,300mg a cup, so 2 cups already get "
           "you past half the target. A medium potato baked with the skin on has about 925mg, about what you get from half "
           "a fillet of salmon (about 1,000mg) or a whole avocado (700-900mg), so either one can take a potato's place. A "
           "cup of coconut water has less, about 600mg.")
STRAT4 = ("The Strategy: Eat 2 medium potatoes and 2 cups of cooked beet greens a day. That's about 4,450mg, only about "
          "250mg short of the target, and the rest of what you eat will make that up.")
MENU4 = MENU4_P + '\n\n' + STRAT4


# checks-1207a4: m6, the relations said (beet greens against the target, salmon and avocado as a potato's worth, the 250mg
# left), AI 100% High (30b49a8d). Three of my wordings of the same content read AI 100%, list or prose, relations or not:
# the measured, even wording is the model's (lesson neuro-2026-12-06g, blind replays 0/4). His published menu, which read
# only AI Low in the stretch, has his own voice in it: the tilde numbers, a nickname ("The King of Potassium"), "every
# single day". So the relations stay and the voice is his: tildes, "every single day", and his nickname moved to the food
# that has the most per serving (the potato doesn't: beet greens have ~1,300mg a cup).
MENU5_P = ("The Menu (The \"Shield\" Foods): Beet greens are the real King of Potassium, with ~1,300mg in a cup cooked. A "
           "medium potato baked with the skin on has ~925mg, and you get about the same from a salmon filet (~1,000mg) or "
           "an avocado (~700-900mg). Coconut water has ~600mg a cup.")
STRAT5 = ("The Strategy: Eat 2 medium potatoes and 2 cups of cooked beet greens every single day. That's ~4,450mg, so "
          "you're only ~250mg short of the target, and whatever else you eat covers that.")
MENU5 = MENU5_P + '\n\n' + STRAT5
