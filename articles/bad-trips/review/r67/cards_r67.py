# The cards of round 67, read by build_r67.py (which defines P, PALL, T, whole, span_of, cut_block, cut_words,
# replace_words, card and BLOB). Turn 111: his round-66 answers (export of 2026-12-07 18:46 local;
# ../../humanize/h91-20261201/HIS-MESSAGE-20261207-1846.md). No string here is %-formatted.

BUILT = '2026-12-07'
H = 'https://www.pangram.com/history/'
R111 = BLOB + 'articles/bad-trips/humanize/h91-20261201/RESULTS-H111.md'

INTRO = [
    'Round 67 (2026-12-07). You asked on round 66 where step 1 was, and why everything is so disorganized. The card '
    'pointed at step 1 without showing it, and that was the card\'s fault. But the section is out of order too: "My '
    'Brain Feels Damaged" says "DMSO first" in its opening and only says how to give it at the very end, after the '
    'checks, the evidence and the bleed caution. Card 1 puts the section in the order a helper acts and shows all of '
    'it as it would read, so nothing on the card points somewhere you can\'t see. I read the rest of the medical '
    'chapter for the same thing: Active Seizure, Chest Pain, Swallowed Too Much and Serotonin Syndrome already go in '
    'the order you\'d act.',
    'Step 5 of the brain steps is in as you approved it, and the steps now read Human with every step High, alone '
    '([check](' + H + '3b3b64dd-f6d0-4f78-9774-742eba037eeb)) and in the section ([check](' + H +
    '8a68add0-3a53-46e1-9062-4e9f88fccea7)). The humic acid sentence stays in the opening, as you answered.',
    'Systema breathing is now mentioned in four places, each a few words and a link to its heading (card 2). [Every '
    'check of this turn](' + R111 + ').',
]

ORDER = [P('B102'), P('B103')] + PALL('B144') + [P('B104')] + PALL('R38-BRAIN-LIST') + [P('R38-BRAIN-2'), P('B106'), P('B105')]
NOTES = {P('B103'): 'the opening, unchanged',
         P('B144', 0): 'the steps, moved up from the end of the section; no word changed',
         P('B104'): 'the checks, which the steps now lead into',
         P('B106'): 'the bleed caution, now before the evidence, because it changes what the helper does',
         P('B105'): 'the evidence, last: the helper needs it least in the moment'}
READS = []
for n, i in enumerate(ORDER):
    t = T(i)
    if i in PALL('B144'):
        t = str(PALL('B144').index(i) + 1) + '. ' + t
    elif i in PALL('R38-BRAIN-LIST'):
        t = '- ' + t
    r = {'text': t}
    if i == P('B102'):
        r['kind'] = 'h2'
    if i in NOTES:
        r['note'] = NOTES[i]
    READS.append(r)

card(id='BRAIN-ORDER', type='structure', advice='approve', approve_label='this order',
     title='1. "My Brain Feels Damaged" in the order a helper acts',
     whose='his own: the section\'s paragraphs and steps, moved; none reworded',
     what=('Two moves, no word changed. The five steps go up to follow the opening paragraph, so "DMSO is my first '
           'immediate remedy" is followed at once by how to give it. The evidence paragraph ("I believe, based on my '
           'experience ...") goes to the end, after the bleed caution.'),
     why=('Your comment on round 66: "i don\'t see step 1, where is that? why is everything so disorganized?" As it '
          'stands the helper reads the opening, eight checks, when to call, the evidence for DMSO and the bleed '
          'caution before reaching the steps that say what to do.'),
     stays=('Every sentence. The checks still come before "So if any of the checks above fail, call medics right '
            'away". The humic acid sentence stays in the opening, as you answered.'),
     deciding=('The other order worth weighing: the steps first of all, right under the heading, and the opening '
               'paragraph after them. I\'d keep the opening first, because "Don\'t dismiss someone who says their '
               'brain feels damaged" is why the helper acts at all. And with step 1 now right under the opening, you '
               'can see both say humic acid (the opening: "Smelling humic acid or tasting a tiny bit can also help a '
               'lot, in my experience, but I\'m still collecting data from others"; step 1: "Also have them smell '
               'humic acid; if that doesn\'t help, give them a 5mg lick of it"). It reads High either way ([with the '
               'opening\'s sentence cut](' + H + 'a17f247c-0ac9-44cb-b257-eab81f883720)), so it stays unless you say '
               '"cut it" in the comment.'),
     advice_note='Approve. The whole section in the new order is below.',
     ask_because='it moves your paragraphs, and the order of a section is yours to decide',
     found_by='his comment on round 66\'s card DUPES',
     reading=('As it stands, the opening reads [High 120](' + H + '4fc491fc-b88a-4822-bd85-ecc026e505f3) and the end '
              'of the section, steps last, reads [High in every window](' + H + '8a68add0-3a53-46e1-9062-4e9f88fccea7).'),
     tested=('Human, every window High in the new order: the heading, opening, steps and checks ([High 124, 120, 26, '
             '27, 17, 142](' + H + '2e4d4a8e-d351-4d9b-84dc-c03073112a54)), and the checks, when to call, the bleed '
             'caution and the evidence ([High 386 in one window](' + H + 'a6d10942-9800-4bc0-baed-41450c4bff23)). '
             'The only windows below High are the numerals, which you said to ignore.'),
     moves=[{'blocks': PALL('B144'), 'before': P('B104'), 'seq': 1},
            {'blocks': [P('B106')], 'before': P('B105'), 'seq': 2}],
     reads=READS, reads_label='The section as it would read',
     spans=[whole(P('B102'))],
     card_after=P('B102'))

M1 = ("Whenever they're conscious, Systema breathing can also help them calm down, along with whatever else is "
      "recommended here. It's totally safe, free, and accessible to everyone.")
M2 = "If they can follow along, Systema breathing will help them calm down too."
card(id='SYSTEMA-MENTIONS', type='answer', advice='ask',
     title='2. Systema breathing, slipped in where the guide helps someone calm down',
     whose='his own: his answer on round 66 ("anytime someone is conscious we can just slip in the link ... it\'s totally safe, it\'s accessbile to everyone, free"); the sentences around his words are mine',
     question=('Four mentions are in, each linking the "Systema Breathing" heading, with no second explanation:\n'
               '- Medical and Brain Rescue, first paragraph (here): "' + M1 + '" It covers the whole medical '
               'chapter, so the emergency lists stay as they are.\n'
               '- The First Five Minutes, after "dim the lights": "' + M2 + '"\n'
               '- Lingering Symptoms, Anxiety and fear: "(like morning or bedtime yin yoga, Systema breathing, '
               'meeting a friend for lunch)".\n'
               '- Lingering Symptoms, Somatic hyperarousal: "slower breathing or Systema breathing".\n'
               'Anything to change, or another place you want it? (a) fine as it is.\n'
               'Not in yet: Alone at 3 a.m. That section reads AI 100% as it stands and in two rewordings I tried '
               'with the mention in, so it goes in when the section is reworked, which is next.'),
     why='Your answer on round 66: "anytime someone is conscious we can just slip in the link to the systema breathing to help them calm down, along with whatever else is recommended."',
     stays=('Each reads Human High alone and in its section: the medical chapter\'s opening [High 162](' + H +
            '0dd838ab-5963-4b0f-8dd4-d07abe1e1dcf); The First Five Minutes [High 273](' + H +
            'f81494e3-691e-4719-abed-857a182649f0); Lingering Symptoms [High 598](' + H +
            '2a288778-a55d-4b1a-8331-c06d98eeabe7), with its two-word heading at Medium as before.'),
     advice_note='(a), and tell me where else you\'d like it.',
     spans=[span_of(P('B100'), M1)])
