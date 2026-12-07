# The cards of round 66, read by build_r66.py (which defines P, PALL, T, whole, span_of, cut_block, cut_words,
# replace_words, card and BLOB). Turn 110: his round-65 answers and his messages of 2026-12-07 17:15 and 17:24 local
# (../../humanize/h91-20261201/HIS-MESSAGE-20261207-1715.md). No string here is %-formatted.

BUILT = '2026-12-07'
H = 'https://www.pangram.com/history/'
R110 = BLOB + 'articles/bad-trips/humanize/h91-20261201/RESULTS-H110.md'

INTRO = [
    'Round 66 (2026-12-07). Your round-65 answers are in. Step 1 of "My Brain Feels Damaged" is your version word for '
    'word, with links of mine (DMSO, creatine, B-12 and the sniffer to their sections; sniffrelax.com, as you said). '
    'Alone it reads [Human, High 120](' + H + '4a7cbdd7-363e-43e7-9bd2-6783bf8f3e3d). Systema breathing is your two '
    'paragraphs under a small heading, "Systema Breathing", right after the Breath list (card 3): [Human, High 150](' + H +
    'eb1d0b03-4464-4127-9b72-28230e881607), and High 326 in one window with the Breath and Music entries around it ([check](' + H +
    '59d41e77-327f-437f-9dac-94feefa3aaad)). Time is before Human in the menu ([Human, High 224](' + H +
    '3f0adfc5-5b20-42ee-adb1-d38feb2282dd)). Chest Pain\'s last line says "their pain". The paragraph for the two '
    'readers is in as you approved it; it reads Human with my two sentences at Medium ([check](' + H +
    'b80429d2-2bef-4e87-b4ad-548ee30479cb)). One rewording of those two read High alone and Low in place, so it stays '
    'as you approved it.',
    'Two changes of mine followed from your answers, both tested. (1) Your step 1 took the brain steps from [AI 100%](' + H +
    '6b22e57a-cfd9-42fc-a5d5-0e6313d898c1) to [AI 45%](' + H + 'e5a99c91-b294-49d3-b6f1-d7794d26f4b9): yours read High '
    'and steps 2 to 5 still read AI High. Steps 2 to 4 are now said plainly to the helper ("Don\'t say they\'re okay '
    'until you know enough to say it"; "I\'d rather they lose the rest of the trip than risk their brain"), every remedy '
    'and link kept, and each reads High alone and in the section. Step 5 is card 2. (2) With "You can\'t function '
    'afterward" the mental-health list went from Human Medium to [AI Low](' + H + '896c0686-3213-4a21-8ec3-6561bc1d2301), '
    'so its last item now says what it means ("The trauma that came up is more than you and the people around you can '
    'handle"), and the list reads [Human, High 119 in one window](' + H + '26d4d672-c58a-4aa7-a79d-14f96de88b72).',
    'On your note about step 1, "probably duplicating info in other places": I checked each thing it says against the '
    'whole guide ([what is said where](' + R110 + ')). How to give DMSO (skin, smell, drink) is said nowhere else in '
    'full, so it stays in the step. Creatine, B-12 and the sniffer each have a section, so the step links to them. '
    'What is said twice is in this same section, and those are cards 1 and 2.',
]

HUM = ("Smelling humic acid or tasting a tiny bit can also help a lot, in my experience, but I'm still collecting data "
       "from others.")
card(id='DUPES', type='repeat', advice='approve', approve_label='cut it from the opening',
     title='1. "My Brain Feels Damaged": humic acid is said in the opening and again in step 1',
     whose='his own: the opening paragraph of "My Brain Feels Damaged", from his post',
     what=('This cuts the humic acid sentence from the section\'s opening paragraph. Step 1, as you just wrote it, says '
           'the same thing with the amount and the evidence link: "Also have them smell humic acid; if that doesn\'t '
           'help, give them a 5mg lick of it. (See humic acid evidence here.)"'),
     why='Your note on round 65: "probably duplicating info in other places, ideally we can prevent that..."',
     stays=('The rest of the opening: don\'t dismiss them, DMSO first while you ask about the symptoms, about a minute '
            'to know if it helps, electrolytes. And step 1 as you wrote it.'),
     deciding=('What goes with the sentence is "in my experience, but I\'m still collecting data from others". Step 1 '
               'points to your humic acid evidence page, which may be enough; if you want those words kept, say so and '
               'I\'ll put them in the step. The other way round (keep the opening, shorten step 1) would undo what you '
               'just wrote, so I\'d not do that. Not changed and yours to say: the opening\'s "DMSO is my first '
               'immediate remedy while I ask what the symptoms actually are" and steps 1 and 2 say one thing as what '
               'you do and as what to do, and the Serotonin Syndrome steps have their own short line on giving DMSO '
               '("have them smell it or rub a little on a clean patch of skin").'),
     advice_note='Approve. Nothing is reworded, and the paragraph reads the same without the sentence.',
     ask_because='the sentence is yours, from your post, and cutting it drops "I\'m still collecting data from others"',
     found_by='his comment on round 65\'s card WHO-BRAIN-STEPS',
     reading=('The opening paragraph as it stands: [Human, High 120 in one window](' + H +
              '4fc491fc-b88a-4822-bd85-ecc026e505f3).'),
     tested=('Human, High 96 in one window without the sentence ([check](' + H + 'baaf29bd-d43c-4222-a7d5-48721d441ca0)).'),
     edits=[cut_words(P('B103'), HUM)],
     spans=[span_of(P('B103'), HUM)])

S5 = T(P('B144', 4))
N5 = "Call medics while you do all this for anything on the Call Medics For list, or if you just can't get them stable."
card(id='STEP5-POINTER', type='safety', advice='approve', approve_label='point to the list',
     title='2. "My Brain Feels Damaged", step 5: point to your Call Medics For list',
     what=('Step 5 names seven conditions for calling medics, in clinical words ("objective neurological signs", "when '
           'basic stability cannot be established"). This says it plainly and links your Call Medics For list, which '
           'has every one of them in words a helper can check ("A forehead that\'s dangerously hot to the touch", '
           '"Sudden weakness on one side of the body").'),
     why=('The section already says when to call, twice, just above the steps: the stroke checks "that would trigger a '
          'call to medics", and "So if any of the checks above fail, call medics right away". A third count of the '
          'same conditions, right after that, is what reads AI in every wording I tried.'),
     stays=('That medics are called while the other steps go on ("in parallel"), and "if you just can\'t get them '
            'stable" for "when basic stability cannot be established". Steps 1 to 4.'),
     deciding=('The cost: a helper who reads only the numbered steps has to tap the link to see the conditions. The '
               'checks a few lines above cover breathing, heat, the stroke signs, seizure and chest pain. If you\'d '
               'rather keep the conditions in the step, this wording keeps them and reads High in the section, with '
               'its second sentence at Medium alone: "Call medics while you do all this if a stroke sign shows up, or '
               'if they get dangerously hot, collapse, have trouble breathing or bad chest pain. The same goes for a '
               'seizure that won\'t stop or keeps coming back, and for when you just can\'t get them stable."'),
     advice_note='Approve: one place for the conditions, and it is your own list.',
     ask_because='it is a line about when to call for help, and it changes from naming the conditions to linking the list of them',
     found_by='the checks of steps 2 to 5 this turn',
     reading=('The steps as they stand, with steps 1 to 4 reading High and this one AI High 29: [AI 17%](' + H +
              'e80ba39a-97d3-4e4d-a57a-4f805715bd24).'),
     tested=('Human, every step High: the list alone ([check](' + H + '3b3b64dd-f6d0-4f78-9774-742eba037eeb)) and '
             'after the three paragraphs before it ([High 285, 120, 26, 27, 17, 24](' + H +
             '8a68add0-3a53-46e1-9062-4e9f88fccea7)). The only windows below High are the numerals, which you said to ignore.'),
     edits=[{'block': P('B144', 4), 'before': S5, 'after': N5}],
     spans=[whole(P('B144', 4))])

card(id='SYSTEMA-HEADING', type='answer', advice='ask',
     title='3. Systema breathing: your two paragraphs, under a small heading',
     whose='his own: his comment on round 65\'s card SYSTEMA, word for word; the heading\'s two words are mine',
     question=('Your two paragraphs are in under a small heading (one size below "Alone at 3 a.m."), so any other part '
               'of the guide can link here with the words "Systema breathing". The link to systema.innerself.love is '
               'on the first two words. The old item is out of the Breath list.\n'
               'Anything to change? (a) fine as it is.\n'
               'Three things to look at. Where it sits: right after the Breath list, so "more subtle to understand" '
               'follows the Buteyko line it compares with; the other place would be the end of the menu, with a '
               'one-line pointer in the Breath list. "priority number #1" is as you typed it. And nothing else in the '
               'guide mentions Systema breathing yet, so there was nothing to point here: if you want a short mention '
               'somewhere (Alone at 3 a.m., say, or "slower breathing" under Lingering Symptoms), tell me where.'),
     why='Your message of 17:15: "maybe you can make a little subheading for systema brewathing part so that if it\'s referenced elsewhere in the article it can point back to that anchor".',
     stays=('It is in the guide. Under its heading it reads [Human, High 150 in one window](' + H +
            'eb1d0b03-4464-4127-9b72-28230e881607); with the Breath and Music entries around it, [High 326 in one window](' + H +
            '59d41e77-327f-437f-9dac-94feefa3aaad).'),
     advice_note='(a), unless you\'d rather have it at the end of the menu.',
     spans=[whole(P('T110-SYS-H'))])
