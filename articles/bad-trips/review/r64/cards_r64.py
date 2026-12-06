# The cards of round 64, read by build_r64.py (which defines P, PALL, T, whole, span_of, cut_block, cut_words,
# replace_words, card and BLOB). Turn 108: his answers of 2026-12-06 23:15 local to items 11 to 16 of his questions page
# (../../humanize/h91-20261201/HIS-MESSAGE-20261206-2315.md). No string here is %-formatted.

BUILT = '2026-12-06'
H = 'https://www.pangram.com/history/'
MSG = BLOB + 'articles/bad-trips/humanize/h91-20261201/HIS-MESSAGE-20261206-2315.md'
SWEEP = BLOB + 'articles/bad-trips/humanize/h91-20261201/RESULTS-H107.md'
R108 = BLOB + 'articles/bad-trips/humanize/h91-20261201/RESULTS-H108.md'

INTRO = [
    'Round 64 (2026-12-06). This is the whole guide as it stands tonight, with four cards in place. You asked why you '
    'stopped getting it. After round 63 (27 November) I put my questions on a list of numbered items and stopped '
    'building this page, for 34 turns, although the rule says suggestions go to you here, in context. So you have not '
    'seen in context anything I changed since then. The push tool now refuses a question about the guide\'s text '
    'unless a page like this goes out the same turn.',
    'Sections with changes since the page you last saw: Call Medics For; If Someone Might Get Hurt; Who to Contact; '
    'Chest Pain and Injury; My Acute Rescue Remedies; Remedies Needing Caution; Nausea Smoothers; CBD Isolate; Methyl '
    'B12; DMSO; Shungite, Holy Water; Beach Morning Glory; Niacin; Grounding Menu; Get One Human Anchor; When Talk Turns '
    'to Harm; No Rash Actions; If the Trip Feels Amazing (yours); Dealing With Sorrow; Hand on Heart, Gratitude; Demons, '
    'Jinn, and Entities; Abuse Memories Surface? (yours); (Re)defining "Bad Trip"; Spiritual ≠ "Ass-Kicking"; After the '
    'Storm (yours); Plan a Trip or Ceremony; the Appendix. Anything that reads wrong to you in those, say so on the '
    'nearest card or in a message.',
    'From your message of 23:15 ([word for word, with what each answer did](' + MSG + ')): the paragraph you said to cut '
    'is out of the opening of My Acute Rescue Remedies, which now reads [Human High in one window](' + H +
    'a550e2df-bf06-4f06-baf5-8c7d9357b296). Your gratitude answer and what you showed her in the Demons story are '
    'written in, and cards 3 and 4 show them where they sit. Cards 1 and 2 are the two you wanted to see in context '
    'before deciding.',
    'On the overlap you asked about: the Tripsitting chapter speaks to three readers in turn. The First Five Minutes, '
    'the Grounding Menu and Get One Human Anchor are for whoever is there, tripping or helping. Alone at 3 a.m. is for '
    'someone with nobody there. Helping? Anchor, Not Guru, What to Do and Say and When Talk Turns to Harm are for the '
    'helper. No Rash Actions and If the Trip Feels Amazing are for the person tripping. Card 2 is the one line that '
    'three of those sections share.',
]

card(id='ORDER-LINE', type='question', advice='ask',
     title='1. Grounding Menu: the order line, the room and the meaning',
     whose='the post\'s line, which he approved in round 32; his answer 13b of 2026-12-06 23:15: "the room and meaning should still be addressed, maybe we do address them?"',
     question=('You picked 13b and asked whether the guide still covers the room and the meaning. It does, in other '
               'sections:\n'
               'The room (the lights, the noise, who is in it) is in The First Five Minutes, the section before this '
               'one. What left this menu in round 33 was the post\'s Room entry ("Name five ordinary '
               'objects. Look at one stable object and describe it plainly. Say: "This is a wall. This is a blanket. '
               'This is my hand.""), after your round-32 note called it boilerplate.\n'
               'The meaning never had an entry here. No Rash Actions, If the Trip Feels Amazing and After the Storm '
               'deal with it.\n'
               'So I would keep the line, say the arrows in words, and make "the room" and "the meaning" links to '
               'those sections: "A useful order is the room, then the body, then a human, then time, and the meaning '
               'last. Most people begin with meaning because the experience feels cosmic."\n'
               '(a) that. (b) put a short Room entry back in the menu too: say what it should hold. Or write the line '
               'as you would say it.'),
     why=('The line names five things and the menu has entries for three of them, so a reader can\'t follow the order '
          'as it stands. On your worry that we cut too much: the room as a setting is still in the guide, in The First '
          'Five Minutes; what went was the exercise of naming objects.'),
     stays=('Nothing changes here until you answer. The menu\'s opening reads AI in Pangram as it stands ([AI 24%](' + H +
            'f1590ded-b5ef-4489-8aea-ea475df5c924)) and with this line ([AI 28%](' + H +
            '2b245dd4-c8f4-4ce3-aa2a-615fe3a2887d)); two rewrites of mine read worse ([AI 45%](' + H +
            '75a2b2c3-5ce6-4279-89b2-31921e242e7d), [AI 45%](' + H + '63c2d1a9-71dd-487a-b4b5-58d9b32b1b7f)). So the '
            'opening is still mine to work as a piece, whatever the line says.'),
     advice_note='(a). The room and the meaning are each handled better where they are than a menu entry could do it.',
     spans=[whole(P('B252'))])

OLD83 = ("Stay present. If it helps, you can say to yourself: This feeling is allowed to move through. I don't have to "
         "become it. I can love the part of me that feels it. Or simply: Can I send love to the one who's suffering?")
NEW83 = "If it helps, you can say to yourself: Can I send love to the one who's suffering?"
card(id='MANTRA-3X', type='repeat', advice='approve', approve_label='cut it from the helper\'s section',
     title='2. One line, said three times',
     what=('One line is in three places, all marked: the Breath entry of the Grounding Menu ("This is a wave, and I '
           'can love the part of me that feels it."), Alone at 3 a.m. (the wording you gave it in round 31), and here in '
           'the helper\'s section. This takes it out of the helper\'s section, which keeps the question put to the helper. '
           '"Stay present." goes with it.'),
     why=('You asked whether the sections stand alone without it. They do, because each speaks to a different reader: '
          'the menu to whoever is in the room, Alone at 3 a.m. to someone with nobody there, and this section to the '
          'helper. The helper\'s own line is the question. The other one is for the person tripping, and by here the '
          'helper has read it twice.'),
     stays=('The Breath entry and Alone at 3 a.m. keep the line. Someone alone at 3 a.m. may read only that section, so '
            'I would not send them to the menu for one sentence.'),
     deciding=('If you want it gone from Alone at 3 a.m. as well, say so in the comment: that section would then point '
               'to the Breath entry.'),
     advice_note='Approve. "Stay present." tells the helper nothing they can do, and the question does.',
     ask_because='you placed this line in two of these spots yourself in round 31, so where it is said is your call',
     reading=('The helper\'s section as it stands: [AI 100%](' + H + '8a37f401-a44f-4f43-8d79-03f8116f88ef).'),
     tested=('AI 89% with this cut ([check](' + H + '556cc2f1-34f0-4c88-994e-853c90b97110)): the question reads Human '
             'Low 18, and the two paragraphs before it read AI High. Those two are mine to rework next, whichever way '
             'you answer.'),
     edits=[replace_words(P('B83'), OLD83, NEW83)],
     spans=[span_of(P('B302', 0), '"This is a wave, and I can love the part of me that feels it."'),
            span_of(P('R31-ALONE'), '"This feeling is allowed to move through. I can love the part of me that feels it."'),
            span_of(P('B83'), "Stay present. If it helps, you can say to yourself: This feeling is allowed to move through. I don't have to become it. I can love the part of me that feels it. Or simply:")],
     card_after=P('B83'))

card(id='GRATITUDE', type='answer', advice='ask',
     title='3. Gratitude: your answer, written in',
     whose='his own: his answer 15 of 2026-12-06 23:15, nearly word for word; in the guide since turn 108',
     question=('This paragraph is now your answer, nearly word for word ("As for gratitude," is mine, and so are the '
               'capitals). It replaced the post\'s: "Gratitude comes like icing on the cake. Being thankful for every '
               'lesson, difficult experience, reprieve, heart opening, and moment of compassion can create a deep '
               'connection with the sacred. Never force gratitude. Let it bubble up gently." I also cut "Sometimes '
               'that shifts the whole field." from the paragraph above it.\n'
               'Anything to change or put back? (a) fine as it is.\n'
               'One to look at: "Never force gratitude. Let it bubble up gently." is gone, since what you describe is '
               'saying thank you on purpose. Say if you want it back.'),
     why=('Your words say what gratitude does in a hard trip and give the reader something to try. The old paragraph '
          'could have sat in any wellness guide.'),
     stays=('It is in the guide. The section reads [Human High in one window of 189](' + H +
            '693a1883-64fc-463d-bd91-ea6052b76276), and the paragraph alone [Human High 87](' + H +
            'd316ba43-ebd0-4647-8ee4-8742ec8f32ac). As it stood: [Human, with windows at Low 6, Medium 33 and Medium '
            '8](' + H + 'ea4ae4da-a213-4df6-b893-7f081d403757).'),
     advice_note='(a), unless a line of the old paragraph was yours and you miss it.',
     spans=[whole(P('B388'))])

card(id='DEMONS', type='answer', advice='ask',
     title='4. Demons: what you showed her, written in',
     whose='his own: his answer 16 of 2026-12-06 23:15, in the story where it said only "I had to show her"; in the guide since turn 108',
     question=('Your answer is in the story now: "I had to show her how to send love to the demon that was attacking '
               'her: how to realize it was attacking because of its own lack of love, and to imagine it as needy." '
               'Out, all from the post: "Hatred, fear, shame, pride, and rage make hooks. Love removes hooks."; "The '
               'common mistake is fighting the terrifying thing with the energy it already consumes. Panic fights '
               'panic, hatred fights hatred, pride fights pride, and suddenly a small war is running inside '
               'consciousness."; "Love is a better move, although"; "Practice being the space rather than the '
               'storm."\n'
               'Anything to change or put back? (a) fine as it is.\n'
               'One sentence I left alone, from the version you checked on 20 November: "It might look passive, but this is how you become '
               'unhookable." reads Medium (11 words) in the section, and High in that check.'),
     why=('The section was built on what you showed her and never said it. Its first and last paragraphs already '
          'say what the slogans said: fighting didn\'t help, and its hooks catch on hatred, fear, pride and '
          'grandiosity.'),
     stays=('It is in the guide. The section reads [Human](' + H + '3046f4cc-b68f-415a-ad3b-8f00f4fa10ec): High 29, '
            'Medium 3 ("Sending love did."), High 170, Medium 11, High 76. With only the slogans cut it read [AI 53%](' +
            H + 'b3868f54-7631-4833-a5c8-f3f646f8b36c). The two changed paragraphs alone: [Human High 89](' + H +
            '9d75f008-d945-4f76-a807-6eb92585934c) and [Human High 59](' + H + 'ab5ef2e4-69a0-4ac5-bda5-6d96e58cfcd2).'),
     advice_note='(a).',
     spans=[whole(P('B396')), whole(P('B400')),
            span_of(P('B401'), 'It might look passive, but this is how you become unhookable.')],
     card_after=P('B401'))
