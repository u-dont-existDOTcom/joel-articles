# The cards of round 68, read by build_r68.py (which defines P, PALL, T, whole, span_of, cut_block, cut_words,
# replace_words, card and BLOB). Turn 112: his round-67 answers (export of 2026-12-07 20:21 local;
# ../../humanize/h91-20261201/HIS-MESSAGE-20261207-2021.md). No string here is %-formatted.

BUILT = '2026-12-07'
H = 'https://www.pangram.com/history/'
R112 = BLOB + 'articles/bad-trips/humanize/h91-20261201/RESULTS-H112.md'
ASKED = ('he asked: Joel, 2026-11-08 17:22 UTC: "give me your best tries and what would teach you the best and i\'ll do '
         'that"; 2026-11-14 22:08 UTC: "didn\'t understand why you gave me no cards and quit working tho"')

INTRO = [
    'Round 68 (2026-12-07). "My Brain Feels Damaged" is in the new order, and the remedies from its first paragraph are '
    'merged into the steps as you asked, so DMSO is explained once (card 1). The section reads Human with every step '
    'High, alone ([check](' + H + '093e63b4-0789-42da-9f10-3f62782f431d)) and in place ([check](' + H +
    'ad80c828-661c-4a26-a0c5-22178fe4b700)).',
    'Your note on which remedies work with which substances is in, word for word, as the first paragraph of "Too '
    'Intense? Stabilizers" (card 2): [Human, High 115](' + H + '6332011b-a3e6-4f1a-90a8-a7ba1586e194).',
    '"Alone at 3 a.m." reads AI 100% in six wordings of mine, so it comes to you with my best try (card 3). [Every '
    'check of this turn](' + R112 + ').',
]

card(id='BRAIN-MERGE', type='answer', advice='ask',
     title='1. "My Brain Feels Damaged": the first paragraph\'s remedies, merged into the steps',
     whose='his own: his sentences, moved from the opening into the steps as he asked on round 67; the joins are mine',
     question=('Merged as you asked ("merging the info on the remedies from fist para into the steps"). What went where:\n'
               '- The opening keeps its first sentence, "Don\'t dismiss someone ...".\n'
               '- "I usually know within about a minute whether it is helping." now ends step 1, the DMSO step.\n'
               '- Step 2 is "While the DMSO is working, ask them what they\'re actually feeling", moved up to follow '
               'the DMSO step.\n'
               '- Step 3 is the things to smell. It has the opening\'s words on humic acid ("It can help a lot, in my '
               'experience, but I\'m still collecting data from others") and one sentence from your new note: "I find '
               'these work much better with ayahuasca, loveyhuasca, DMT and 5-MeO-DMT than with shrooms, iboga, or '
               'LSD, where they can still be somewhat helpful, but not nearly as amazing." That replaces "although I '
               'find it works best with ayahuasca, loveyhuasca, DMT and 5-MeO-DMT", which was about the sniffer only.\n'
               '- Step 4 is "I give electrolytes to drink also ...", word for word.\n'
               '- Gone: "DMSO is my first immediate remedy while I ask what the symptoms actually are", because steps '
               '1 and 2 say it.\n'
               'Anything to change? (a) fine as it is.'),
     why='Your comment on round 67: "don\'t you think it\'s kinda weird how i\'m explaining dmso twice right there? can we make this more organized like merging the info on the remedies from fist para into the steps".',
     stays=('It is in the guide, seven steps. Every step reads High alone ([check](' + H +
            '093e63b4-0789-42da-9f10-3f62782f431d)) and with the heading, the opening and the checks ([High 39, 63, 26, '
            '102, 36, 27, 17, 142](' + H + 'ad80c828-661c-4a26-a0c5-22178fe4b700)). The numerals come back at Medium, '
            'which you said to ignore.'),
     advice_note='(a). One thing to look at: step 4 says "I give", where the steps around it say "have them" and "use". It is your sentence as you wrote it; say if you want it as "Give them electrolytes to drink also".',
     spans=[whole(P('B103'))])

card(id='REMEDY-NOTE', type='answer', advice='ask',
     title='2. Which remedies work with which substances: your note, written in here',
     whose='his own: his note on round 67, word for word; capitals, spacing and the links are mine',
     question=('This paragraph is your note from round 67, word for word, with each remedy linked to its section. I put '
               'it here, at the top of the Stabilizers, because every remedy it names lives in this chapter (beach '
               'morning glory is just after, under "Need to Stop the Trip?").\n'
               'Anything to change? (a) fine as it is.\n'
               'Two things to look at. "on the others" means shrooms, iboga and LSD, as I read it. And the Metta '
               'Sniffer section further down already says it helps "even when they are sober and just anxious" and '
               'does more on ayahuasca or loveyhuasca; your last sentence here says the same and adds DMT and '
               '5-MeO-DMT. I left both. If you want it said once, tell me which place.'),
     why='Your note on round 67: "btw i find that a number of my remedies, like smelling creatine, b-12, humic/fulvic acid, work much better with ayahuasca/loveyhuasca/dmt/5-meo-dmt than with shrooms, iboga, or lsd ... Other remedies like DMSO, ocean water, beach morning glory, CBD isolate, are more universal."',
     stays=('It is in the guide. It reads [Human, High 115 in one window](' + H + '6332011b-a3e6-4f1a-90a8-a7ba1586e194) '
            'alone, and [High 276 in one window](' + H + 'f25759db-444b-48f0-97ed-a439d7ae3a76) with the heading and '
            'the CBD isolate paragraphs after it.'),
     advice_note='(a).',
     spans=[whole(P('T112-STAB'))])

BEST = ('The triage app has the stripped-down plan for when this happens at 3 a.m. and nobody\'s around, and it\'s '
        'mostly about not doing anything you can\'t undo before morning. So turn a lamp on, put the keys away, and '
        'stick "No big actions until morning" somewhere you\'ll see it. Then use the phone only to reach a calm person '
        'or a support service, and send them the human-anchor script.')
card(id='ALONE-TEACH', type='teach', advice='edit', whose=ASKED, keep_label='skip this one',
     title='3. Alone at 3 a.m.: the plan reads AI in every wording I tried',
     reading=('The section as the guide has it: [AI 100%](' + H + 'd2953f70-14e2-404c-9ff9-fafb35e1b0b5), every window AI.'),
     tested=('My best try, for sense: "' + BEST + '" With your line after it, it reads [AI 100%](' + H +
             'd70f8c6d-6aa9-441e-b238-261016993648), every window AI High.'),
     sense=('No fresh reader read it: this session starts no agents unless you ask. Reading it myself for sense, three '
            'things are unclear in the lines as they stand. "The stripped-down 3 a.m. plan" doesn\'t say what the plan '
            'is for; my try says "for when this happens at 3 a.m. and nobody\'s around". "Is visible" doesn\'t say '
            'where or how; my try says "stick ... somewhere you\'ll see it". And "the human-anchor script" is the '
            'script in the section just above, which neither the guide nor my try says.'),
     why=('This paragraph and "Send the human-anchor script." are mine to fix, and six wordings in four shapes all '
          'read AI 100%: joined plainly ([check](' + H + 'dd6421ee-5409-4276-80db-b688b14892be)), in a talking voice '
          '([check](' + H + '21784380-39ce-4600-aa4e-1cb43c5b3c41)), with a reason on each thing ([check](' + H +
          '2b4ce122-7bae-4bd5-b251-db47d535ff98)), and the talking-voice paragraph with no line of yours after it '
          '([check](' + H + 'dd5db376-780c-4824-8429-5f0c58758dbb)), so it is my paragraph and not your line that '
          'fails. It is a short list of safety actions (lamp, keys, note, phone), and I say such a list the way a '
          'model does, whatever voice I put on it. How you would tell someone what to do alone at 3 a.m. teaches me '
          'that shape, which the guide has in other places too (No Rash Actions, What to Do and Say).'),
     advice_note=('Edit it: these two lines in your words. I can\'t find any more AI tells here, and I see some human '
                  'tells, like "and nobody\'s around", "stick ... somewhere you\'ll see it" and "not doing anything you '
                  'can\'t undo before morning" ... can you help show me the tells I\'m missing? Your line after it '
                  '("While you wait, put one hand on your heart ...") stays as it is, and a Systema breathing mention '
                  'goes after it once the section reads Human.'),
     spans=[whole(P('B272'))])
