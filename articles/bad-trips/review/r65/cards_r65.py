# The cards of round 65, read by build_r65.py (which defines P, PALL, T, whole, span_of, cut_block, cut_words,
# replace_words, card and BLOB). Turn 109: his round-64 answers and his message of 2026-12-07 00:45 local
# (../../humanize/h91-20261201/HIS-MESSAGE-20261207-0045.md). No string here is %-formatted.

BUILT = '2026-12-07'
H = 'https://www.pangram.com/history/'
MSG = BLOB + 'articles/bad-trips/humanize/h91-20261201/HIS-MESSAGE-20261207-0045.md'
R109 = BLOB + 'articles/bad-trips/humanize/h91-20261201/RESULTS-H109.md'
NOTE = 'his note of 2026-12-07 00:45: "we move from talking to someone as if they are the tripper vs they are caring for the tripper, that makes the guide look really weird"'

INTRO = [
    'Round 65 (2026-12-07). Your round-64 answers are in, word for word. With your order paragraph the Grounding Menu\'s '
    'opening reads [Human, High 141 and High 148](' + H + '1d91ff41-e140-490a-a746-da2626c4be4d); with the old line it '
    'read [AI 24%](' + H + 'f1590ded-b5ef-4489-8aea-ea475df5c924). The Demons section is the text of [your check](' + H +
    '08079d67-08b3-4943-a671-564e3e0d5d28) (Human, High 292, one window). Your sentence closes the helper\'s section, '
    'which still reads [AI 100%](' + H + 'b5807ffd-8fe9-47d4-abc9-c2cff0e98fd5) because of the two paragraphs before '
    'it; those are mine to rework next. I put two links on your order paragraph ("the environment" to The First Five '
    'Minutes, "the meaning of the experience" to After the Storm): say if you\'d rather not have them.',
    'Systema breathing is now said your way in the Breath entry and links systema.innerself.love (card 4). In this '
    'repository no other article\'s text mentions Systema; on your Substack the somatic guide and the creatine post do, '
    'and I have not touched those yet. The core you gave is in the shared rules, so every lane says it the same way and '
    'links your page.',
    'On who "you" is: I read the whole guide for it ([every place, with what I did or suggest](' + R109 + ')). The '
    'medical chapters speak to the helper all the way through, and the remedies to whoever is using them. The flips are '
    'in the Tripsitting chapter and in a few single lines. One is already fixed, because nothing but the pronoun '
    'changed and it reads [Human High 143](' + H + '325d3ae8-6fd0-4a7a-acfa-2a7ce7f2ae7e) as before: the Music entry of '
    'the menu spoke to the helper ("Use music the person already knows and likes") and now speaks to the one tripping, '
    'like every other entry. Card 3 is the brainstorm you asked for: how the guide should handle its two readers, with '
    'your idea written as a paragraph. Cards 1, 2 and 6 are single lines.',
]

T67 = T(P('B144', 0))
A67 = T67.replace("Smell humic acid; if that doesn't help, take a 5mg lick of it.",
                  "Have them smell humic acid; if that doesn't help, give them a 5mg lick of it.").replace(
                  'Smell the Metta NMT sniffer', 'Have them smell the Metta NMT sniffer')
assert A67 != T67 and A67.count('Have them') == 2
card(id='WHO-BRAIN-STEPS', type='addressee', advice='approve', approve_label='say it to the helper',
     title='1. "My Brain Feels Damaged": the first step speaks to the wrong person',
     what=('Step 1 tells the reader to smell and take the remedies themselves ("Smell humic acid ... take a 5mg lick of '
           'it"). The section, and steps 2 to 5, speak to the person helping ("Ask what the symptoms actually are", '
           '"Bring in medical help"). This says step 1 to the helper too.'),
     why='Steps 2 to 5 tell the helper what to do, so step 1 reads as if the helper should smell it and take the lick themselves. The amounts and the order don\'t change.',
     stays='Everything else in the step: DMSO first, the 5mg, the two links.',
     deciding='Whether step 1 is said to the helper, like steps 2 to 5, or stays said to the person in trouble.',
     advice_note=('Approve. The steps as a whole still read AI in Pangram and are on my list to rework (the three stock '
                  'lines in steps 2, 3 and 5); this change goes in with that rework and is checked then.'),
     ask_because='the 5mg lick is an amount you gave, and this changes who the step tells to take it',
     found_by=NOTE,
     edits=[{'block': P('B144', 0), 'before': T67, 'after': A67}],
     spans=[span_of(P('B144', 0), "Smell humic acid; if that doesn't help, take a 5mg lick of it."),
            span_of(P('B144', 0), 'Smell the Metta NMT sniffer')])

card(id='WHO-CHEST', type='addressee', advice='approve', approve_label='say "their pain"',
     title='2. Chest Pain: the last line turns to the person in pain',
     whose='his own: the closing line of his Chest Pain version (round 37)',
     what=('The section says "they" for the person with chest pain all the way down ("as long as they\'re fully alert", '
           '"They feel faint, or they collapse"), and its last line says "even if you feel the pain fade". This keeps '
           'it "they".'),
     why='In the same section "you" is the one giving the DMSO, so "you feel the pain fade" reads as the helper\'s pain.',
     stays='Your point: DMSO can block pain signals, so a checkup later can still be worth it.',
     deciding='Whether your closing line says "their pain", like the rest of the section, or keeps "you".',
     advice_note='Approve, or say it your way: it is your sentence.',
     ask_because='the sentence is from your own Chest Pain version, and I only change words of yours when you say so',
     found_by=NOTE,
     reading=('The section\'s last three blocks as they stand: [Human: High 51, Medium 11, High 59](' + H +
              'b171033d-a475-43f0-a50c-16eae208a443). The Medium is a list item above this line.'),
     tested=('Human, the changed line in a High window of 58 ([check](' + H + '6b51c83b-aee1-4f55-8aea-825c1543895b)): '
             'the same windows as before, with the same list item at Medium 11.'),
     edits=[replace_words(P('R37-CHEST-2'), 'so even if you feel the pain fade, it could still be worth having a medical checkup later.',
                          'so even if their pain fades, it could still be worth getting them a medical checkup later.')],
     spans=[span_of(P('R37-CHEST-2'), 'even if you feel the pain fade, it could still be worth having a medical checkup later.')])

FRAME = ("I wrote this for two people: the one tripping and the one sitting with them. If you're tripping alone, you're "
         "both, because the tripper is also the sitter of their own trip, and can take the role of the inner adult caring "
         "for the inner child (my [Inner Child Therapy guide](http://innerchild.u-dont-exist.com) shows how). When a part "
         "talks to the sitter and nobody's sitting with you, do it for yourself.")
card(id='AUDIENCE', type='structure', advice='approve', approve_label='this way, with this paragraph',
     title='3. Two readers: how should the guide talk to them?',
     whose='his own: his idea of 2026-12-07 00:45 ("the tripper is also the sitter of their own trip, and they can also take the role of the inner adult caring for the inner child"), written as a paragraph',
     what=('A new paragraph at the top of the Tripsitting chapter, made from your idea, that says once who the guide '
           'talks to. After it, each section keeps one "you" from its first line to its last, and a section that turns '
           'to the other reader says so where it turns (The First Five Minutes already does: "As the person helping, '
           'you ...").'),
     why=('The guide can\'t be written to one reader only: Alone at 3 a.m. has to say "you" to the one tripping, and '
          'When Talk Turns to Harm has to say it to the helper. What reads weird is a turn nobody announced. Your idea '
          'makes the turns make sense: someone tripping alone reads the helper\'s parts as their own sitter, and a '
          'sitter reads the tripper\'s parts as what to help with.'),
     stays=('Which reader each section speaks to stays as it is now: the medical chapters and The First Five Minutes '
            'to the helper; the Grounding Menu, Alone at 3 a.m., No Rash Actions, If the Trip Feels Amazing, Shadow '
            'Work and After the Storm to the one tripping; Helping? Anchor, Not Guru, What to Do and Say, When Talk '
            'Turns to Harm and Ask Before You Touch to the helper.'),
     deciding=('Two other ways, which I\'d not pick. (b) Write everything to the sitter, with "they" for the one '
               'tripping: one voice, but Alone at 3 a.m. and No Rash Actions lose the direct "you" a frightened person '
               'needs. (c) Split each mixed section into a part for each reader: clear, but it repeats, and you don\'t '
               'want the redundancy. Also your call: two sections turn to the other reader with no word saying so, '
               'the Grounding Menu (after The First Five Minutes, which speaks to the helper) and No Rash Actions '
               '(after three sections for the helper). With this paragraph in, is that enough, or should each open '
               'with a few words saying who it is for? And one line of yours: in Get One Human Anchor, which says '
               '"you" to the one tripping ("panics along with you"), the label above the script reads "Script for '
               'the person in the altered state:". It is your line from the post and you have said it stays; say if '
               'you\'d rather it said "If you\'re the one tripping, you can send this:".'),
     advice_note=('Approve the approach; the paragraph is yours to reword. In Pangram your sentence reads High and my '
                  'two around it read Medium. I can\'t find any more AI tells here, and I see some human tells, like '
                  '"I wrote this for two people", "the sitter of their own trip" and "nobody\'s sitting with you" ... '
                  'can you help show me the tells I\'m missing?'),
     ask_because='how the guide speaks to its two readers is a choice about the whole guide, and you asked to brainstorm it',
     found_by=NOTE,
     reading=('The chapter\'s three opening paragraphs as they stand are the first window of [this check](' + H +
              'b80429d2-2bef-4e87-b4ad-548ee30479cb): Human, High 77.'),
     tested=('Human, no AI window: High 77, Medium 15, High 40, Medium 17 in the chapter\'s opening ([check](' + H +
             'b80429d2-2bef-4e87-b4ad-548ee30479cb)); alone, Medium 15, High 40, Low 17 ([check](' + H +
             'e06e2d5a-e84e-4d86-adcd-d6c2ad192ebe)). The High 40 is your sentence; the first and last sentences are mine.'),
     inserts=[{'before': P('B233'), 'kind': 'p', 'text': FRAME, 'seq': 1}],
     spans=[whole(P('B232'))],
     card_after=P('B232'))

card(id='SYSTEMA', type='answer', advice='ask',
     title='4. Systema breathing: your explanation, written in',
     whose='his own: his message of 2026-12-07 00:45, nearly word for word; in the guide since turn 109',
     question=('This item is now your explanation, nearly word for word, with "Or try" in front like the Buteyko item, '
               'and the name links systema.innerself.love. It replaced "Systema continuous partial breathing in '
               'coordination with relaxed movement and muscular detensioning is excellent for entering a flow state. '
               'It helps to watch a video on how to do it prior though, as it\'s a bit tricky to understand compared '
               'to simple reduced breathing."\n'
               'Anything to change? (a) fine as it is.\n'
               'Three things to look at. "(the rest-and-digest side)" is my gloss on "parasympathetic", for a reader '
               'who doesn\'t know the word. The video link is gone from the guide, since your page carries it. And '
               '"relaxed movement and muscular detensioning" and "flow state" are no longer said here: say if you '
               'want them back.'),
     why='You said it isn\'t "partial breathing", and gave the description and the one link to use.',
     stays=('It is in the guide. The Breath list reads [Human High 174 in one window](' + H +
            '5447ebe8-6302-4339-ba6c-3f420a88ede3). In the menu\'s opening the item sits in the same High 174 window '
            '([check](' + H + '94449c3a-836f-4fbf-918f-8582d7163215)), though that check split three short pieces '
            'higher up into Medium windows of 6 or 7 words, none of them in this item.'),
     advice_note='(a), unless you want the movement and flow-state part back.',
     spans=[whole(P('B302', 2))])

card(id='MENU-ORDER', type='structure', advice='approve', approve_label='move Time up',
     title='5. Grounding Menu: Time before Human, as your order now has it',
     what=('Your order paragraph puts time before the person ("Then recognizing that time is passing ... Once reality '
           'is established to that degree, connect to someone"). The menu has Human before Time. This moves the Time '
           'entry up, so the entries follow your order: Body, Smell, Breath, Music, Time, Human, Ordinary world.'),
     why='A reader who follows the order you give should find the entries in that order.',
     stays='Every entry\'s words. Smell, Breath and Music stay under Body, as ways of noticing the body.',
     deciding='Whether the menu\'s entries follow the order your paragraph gives, or stay as they are (Human before Time).',
     advice_note='Approve. Nothing is reworded, so there is nothing to check in Pangram beyond the section once it has moved.',
     ask_because='it reorders a menu you have arranged before, to match the order you wrote last night',
     moves=[{'blocks': [P('B309'), P('B310', 0), P('B310', 1)], 'before': P('B307'), 'seq': 1}],
     spans=[whole(P('B309'))])

card(id='WHO-MH-LIST', type='addressee', advice='approve', approve_label='say "You"',
     title='6. Get Mental-Health Help If: "The person"',
     what=('This list closes a chapter that speaks to the one who tripped ("Don\'t make huge decisions or diagnose '
           'yourself"), and one item says "The person can\'t function afterward". This says "You".'),
     why='It is the only item that names somebody, and it names them as someone else.',
     stays='The other five items. The last one ("The trauma material is bigger than the room can hold") is on my list to say plainly.',
     deciding='Whether the item says "You", like the chapter around it, or keeps "The person".',
     advice_note='Approve.',
     ask_because='the list is from your post, and the item changes from "the person" to "you"',
     found_by=NOTE,
     edits=[replace_words(P('B97', 4), "The person can't function afterward", "You can't function afterward")],
     spans=[whole(P('B97', 4))])
