# The cards of round 69, read by build_r69.py (which defines P, PALL, T, whole, span_of, cut_block, cut_words,
# replace_words, card and BLOB). Turn 113: his round-68 answers (export of 2026-12-07 22:31 local;
# ../../humanize/h91-20261201/HIS-MESSAGE-20261207-2231.md). No string here is %-formatted.

BUILT = '2026-12-07'
H = 'https://www.pangram.com/history/'
R113 = BLOB + 'articles/bad-trips/humanize/h91-20261201/RESULTS-H113.md'
LESSON = BLOB + 'docs/lessons/2026-12-07-2231-bad-trips.md'
ASKED = ('he asked: Joel, 2026-11-08 17:22 UTC: "give me your best tries and what would teach you the best and i\'ll do '
         'that"; 2026-11-14 22:08 UTC: "didn\'t understand why you gave me no cards and quit working tho"')

INTRO = [
    'Round 69 (2026-12-07). Your "Alone at 3 in the Morning" is the section now, word for word: [Human, High 184 in one '
    'window](' + H + '8b0857ba-eb22-48bb-9859-1876015410bc), the same as your own check. Mine on it: the links, the '
    'bold on the note, and the capital on "Morning", which your title-case rule for headings asks for and which reads '
    '[the same](' + H + 'c1b88eb9-8079-4c7c-a192-800d0f395b46). Step 4 of "My Brain Feels Damaged" says "I\'d give"; the '
    'steps still read High, alone ([check](' + H + '012d3ace-43c6-46d0-af13-cbf50b7fc483)) and in place ([check](' + H +
    '58077cfb-a5c7-4a0c-8bf6-40d7fafb1a2d)).',
    'What I took from your fix: my six wordings changed how the list was said, and yours asked of each piece of advice '
    'whether it works on that night (the lamp\'s shadows, the friend who is asleep). It is in the rules now, with your '
    'words ([the lesson](' + LESSON + ')).',
    'Two cards. Card 1 is the Stabilizers in the order you asked for, shown whole before anything moves. Card 2 is "Get '
    'One Human Anchor", the section just above yours, where I tried your move: it now reads Human with your section '
    'after it and still AI by itself. [Every check of this turn](' + R113 + ').',
]

LEAD = ('The following remedies work best with ayahuasca, DMT, 5-MeO-DMT, loveyhuasca, although the Metta Sniffer '
        'definitely has many reports of working well even sober for anxiety. I still have to do more experiments to be '
        'sure, as I have not yet tried the humic, creatine, B-12 during an actual bad trip on shrooms, iboga, or LSD.')
GROUP2 = list(range(P('B181'), P('R30-OILS2') + 1))
card(id='STAB-ORDER', type='structure', advice='approve', approve_label='this order',
     title='1. "Too Intense? Stabilizers": the remedies that work with most substances first, then one lead-in',
     whose='his own: every section is his, word for word; the lead-in is his sentence from round 68 and his caveat from round 67; the order is mine to his plan',
     what=('The order you asked for, whole. Your paragraph at the top goes, and nothing else changes a word.\n'
           'First, the ones that work with most substances:\n'
           '1. CBD Isolate: Simplest\n'
           '2. DMSO\n'
           '3. Syrian Rue Oil: Gentler\n'
           '4. Ocean Water Calms\n'
           '5. Shungite, Holy Water\n'
           'Then the lead-in: "' + LEAD + '"\n'
           'Then the rest:\n'
           '6. Metta Sniffer: Chill Love\n'
           '7. Humic Acid for the Brain\n'
           '8. Creatine for Brain & Bliss\n'
           '9. Methyl B12 for Clarity\n'
           '10. Mango Leaf Tea: Chill Bliss\n'
           '11. Lime or EOs for Calm\n'
           'On the page it is one move: the six sections from the Metta Sniffer to Lime or EOs go to the end of the '
           'chapter, after Shungite, Holy Water, with the lead-in in front of them.'),
     why=('Your answer on round 68: "yes i want as much as possible said once... perhaps instead of this paragraph, we '
          'could simply list the remedies that work more universally first, then have a sentence before the rest '
          'explaining that the following remedies work best with ayahuasca dmt, 5-meo-dmt. loveyhausca, altho the '
          'metta sniffer definitely has many reports of working well even sober for anxiety".'),
     stays=('Every section, word for word, and the order inside each group. Beach morning glory stays under "Need to '
            'Stop the Trip?", right after this chapter. In "My Brain Feels Damaged", step 3 keeps "I find these work '
            'much better with ayahuasca, loveyhuasca, DMT and 5-MeO-DMT than with shrooms, iboga, or LSD, where they '
            'can still be somewhat helpful, but not nearly as amazing."'),
     deciding=('Four remedies have no place in what you told me, and I placed them by what their sections say. Tell me '
               'in the comment where any of them should go instead.\n'
               '- Syrian Rue Oil, first group: its section says it chills out "psychedelic trip intensity" '
               'without naming a substance, and your friend used it in psychosis.\n'
               '- Shungite, Holy Water, first group: "most people I have given the holy water to find it relaxing '
               'even while sober".\n'
               '- Mango Leaf Tea and Lime or EOs, second group, only because they sit there now. Under the lead-in '
               'they would be among the remedies that "work best with ayahuasca, DMT, 5-MeO-DMT, loveyhuasca", '
               'which you have not said of either. If they help on anything, they go up into the first group.\n'
               'Two more things. The lead-in\'s second sentence is the caveat only your paragraph had ("I have not '
               'yet tried ..."), with "the others" said as "shrooms, iboga, or LSD"; say if you want the first '
               'sentence alone. And its "although" clause says what the Metta Sniffer paragraph right after it '
               'says ("even when they are sober and just anxious"); it is your sentence, so I left it.'),
     advice_note=('Approve the order if the four placements are right, or tell me which to move. The lead-in is the '
                  'last paragraph before the Metta Sniffer heading.'),
     ask_because='it moves six sections and takes out a paragraph of his on his word, and where four of the remedies go is my reading, not something he said',
     found_by='his answer on round 68',
     reading=('The chapter\'s opening as it stands, with your paragraph: [High 276 in one window](' + H +
              'f25759db-444b-48f0-97ed-a439d7ae3a76). Without it the CBD isolate opening read [Medium 2 on the heading, '
              'High 125, Medium 34, High 26, Medium 69](' + H + '6f6e0242-bada-4a11-a958-1b11752931d1), so those two '
              'Medium paragraphs come back as work for me.'),
     tested=('The lead-in with the Metta Sniffer paragraph after it: [Human, High 219 in one window](' + H +
             'b952a4f8-421c-4f91-9fca-a344d78e4fb0). With the end of Shungite, Holy Water before it and the sniffer '
             'section after: [Human, High 302 in one window](' + H + '089491e0-a1b0-4f3d-8a47-f4ac69bbbf10).'),
     edits=[cut_block(P('T112-STAB'))],
     inserts=[{'before': P('B208'), 'kind': 'p', 'text': LEAD, 'seq': 1}],
     moves=[{'blocks': GROUP2, 'before': P('B208'), 'seq': 2}],
     spans=[whole(P('T112-STAB'))])

P1 = ('When things get too intense, it usually helps a lot to have one calm person with you (in the room is best, but '
      'on the phone can work too if nobody calm lives close enough to come over). Alone, a frightened or dead-certain '
      'mind tends to just keep circling the same thought. A whole group of people isn\'t the answer either, since you '
      'usually end up with somebody explaining what it all means while somebody else panics along with you.')
P2 = ('So have one calm person be the anchor and take the lead (ideally whoever is calmest, which isn\'t always the one '
      'who knows the most about psychedelics). Just keep in mind that one person can only handle so much. If the anchor '
      'is getting worn out or has too much else to deal with, it\'s time to bring in one more calm adult to back them '
      'up (just one more though, or you\'re back to the crowd problem), or a crisis professional, which in practice '
      'mostly means one of the phone lines under Who to Contact. And if they can\'t keep everyone from getting hurt, or '
      'there\'s any risk of violence or self-harm, don\'t wait until they\'re worn out to get that help.')
SC = ('I\'m in an intense psychedelic or altered state and I need some help calming down (I took ___ and I\'m at ___). I '
      'don\'t need you to solve my life, even if I start begging you to. Please just stay with me (on the phone is fine) '
      'and speak slowly, since I can\'t follow much right now. Remind me where I am, even if I keep asking, and help me '
      'not make any big decisions until tomorrow.')
card(id='ANCHOR-TEACH', type='teach', advice='approve', approve_label='use this for now',
     title='2. Get One Human Anchor: Human with your section after it, still AI by itself',
     whose='mine: the two paragraphs are my wording from turn 34; the script is the published post\'s; the label above the script is yours and stays',
     what=('My sixth try at this section, made with your move from "Alone at 3 in the Morning": I took each piece of '
           'the advice and asked where it stops working.\n'
           '- "One person in the room is what works." The script is sent to someone who may be far away, so the '
           'phone has to count: "(in the room is best, but on the phone can work too if nobody calm lives close '
           'enough to come over)".\n'
           '- "bring in one more calm adult". More people is the crowd the first paragraph warns about: "(just one '
           'more though, or you\'re back to the crowd problem)".\n'
           '- "or a crisis professional". At that hour it is a phone line: "which in practice mostly means one of '
           'the phone lines under Who to Contact", linked.\n'
           '- "get that help right away if there\'s any risk of violence or self-harm" is now "don\'t wait until '
           'they\'re worn out to get that help".\n'
           '- The script: a friend on the phone can\'t "remind me where I am" unless the message says where, so it '
           'has blanks for what was taken and where. "I need grounding" is "I need some help calming down". The '
           'four requests in a row are two sentences, each with its reason.'),
     why=('As the guide has it, this section reads AI in every window and pulls the start of your section into an AI '
          'window with it. Four tighter tries, each the same advice with a bracket added ("not zero and not five"), '
          'read AI 100%. The fifth, sixth and seventh tries read Human where the section stands, and this is the '
          'sixth, the cleanest of them there. By itself it reads AI, script and paragraphs both, and your rule is '
          'that a paragraph that reads AI alone isn\'t passed by the section around it. So it is not done, and how you '
          'would say it teaches me what my seven tries are still missing.'),
     stays=('The heading, the picture, and your label "Script for the person in the altered state:". The bold on the '
            'anchor and on who backs them up. Every point of the section: one calm person, why alone and why a crowd '
            'go wrong, the anchor leads, backup when the anchor is worn out, help right away when someone could get '
            'hurt, and the script\'s four requests.'),
     deciding=('"Use this for now" puts it in as it is: the guide reads better where it stands, and the section stays '
               'on my list as open by itself. Or revise: the box holds my try, and the script is the part that reads '
               'worst alone (AI 100%). What the try adds that the guide didn\'t say: the phone as a way to anchor, '
               '"just one more", the phone lines for a crisis professional, and the blanks in the script. What it '
               'says differently: "fatigue or logistics" is "getting worn out or has too much else to deal with".'),
     advice_note=('I can\'t find any more AI tells here; these are the ones I fixed: "One person in the room is what '
                  'works" (a flat claim), "fatigue or logistics" (abstract nouns), "one more calm adult or a crisis '
                  'professional" (who that is at that hour was unsaid), "get that help right away if there\'s any risk '
                  'of violence or self-harm" (a stock safety clause), "I need grounding" (jargon), and "Please stay '
                  'with me, speak slowly, remind me where I am, and help me not make any big decisions" (four requests '
                  'in a row) ... can you help show me the tells I\'m missing?'),
     ask_because='the script is the published post\'s own, the try adds four things the guide did not say, and it reads AI by itself',
     found_by='the check of your new section in place, this turn',
     reading=('The section as the guide has it: by itself [AI 100%](' + H + 'd4b1b69f-69a8-4ba6-b1a0-5d796b174818); '
              'with your section after it [AI 71%](' + H + 'a6a12395-3fd2-4a53-b754-3894939c3cc8), every window of '
              'this section AI and the start of yours pulled into an AI window.'),
     tested=('With your section after it: [Human, High 286, Medium 20, High 184](' + H +
             '9d330ba2-2dd5-44c9-bb28-b9c86833f93b). The Medium is the script\'s last sentence, "Remind me where I '
             'am, even if I keep asking, and help me not make any big decisions until tomorrow." By itself: [AI 100%, '
             'every window](' + H + '3d94dfab-74df-495f-9e7e-2b391ece72bb); split, the script alone reads [AI 100%](' +
             H + 'f86da45b-ccc3-4450-a4ea-c9e9055d2a66) and the two paragraphs [AI 81%](' + H +
             '023b3f86-ab6d-4251-a1be-bf795b98c4ba), where only the opening sentence with its bracket reads Human.'),
     sense=('No fresh reader read it: this session starts no agents unless you ask. Reading it myself for sense: the '
            'guide\'s version never says the anchor can be on the phone, though its script is something you send, '
            'and "a crisis professional" doesn\'t say who that is or how to reach one; the try answers both. '
            '"Remind me where I am" assumed the friend knows where; the blanks fix that. One thing I am unsure of: '
            'whether blanks belong in a script someone pastes while tripping, or whether they will send it with the '
            'blanks empty.'),
     edits=[{'block': P('B254'), 'before': T(P('B254')), 'after': P1},
            {'block': P('B255'), 'before': T(P('B255')), 'after': P2},
            {'block': P('B258'), 'before': T(P('B258')), 'after': SC}],
     spans=[whole(P('B254')), whole(P('B255')), whole(P('B258'))])
