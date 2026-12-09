# The cards of round 83, read by build_r83.py. Turn 128: his round-82 export (2026-12-09 13:47 local;
# ../../humanize/h91-20261201/HIS-MESSAGE-20261209-1347.md). No string here is %-formatted.

BUILT = '2026-12-09'
H = 'https://www.pangram.com/history/'
MSG = BLOB + 'articles/bad-trips/humanize/h91-20261201/HIS-MESSAGE-20261209-1347.md'
TABLE = BLOB + 'articles/bad-trips/humanize/h91-20261201/SECTIONS-WHOLE.md'

INTRO = [
    'Round 83 (2026-12-09). Your "a" on both cards: the binder and the next-things section stay as they are. Nothing in '
    'the guide changed this turn. Every section reads Human Written, 56 of 60 with High in every window '
    '([the table](' + TABLE + ')).',
    'Two things are left before the post is updated, and both are yours to decide. [Your message with what it did](' +
    MSG + ').',
]

card(id='UNTRIED', type='question', advice='ask',
     title='1. Mango leaf tea, lime and essential oils: tried with which psychedelics?',
     whose='his own: the sections are his; the note is his message of 2026-12-08 00:20',
     question=('On 2026-12-08 you said you hadn\'t tried mango leaf tea, lime or essential oils with the other psychedelics '
               'yet and hoped to before publishing. As they stand, "Mango Leaf Tea: Chill Bliss" says "Tried by Me and '
               'Friends" and "Lime or EOs for Calm" names no psychedelic. (a) publish as they are; (b) add which ones '
               'you tried them with (tell me which, in your words); (c) wait until you try them.'),
     why='Your note: "hopefully i can remember to try those before publishing this".',
     stays='Both sections as they are, unless you pick (b).',
     advice_note='Your call: only you know what you tried them with.',
     spans=[span_of(P('H54-MANGO'), 'Mango leaf tea is super relaxing and very blissful')])

card(id='BERBERINE-WAIT', type='question', advice='ask',
     title='2. Berberine: your waiting line, or none?',
     whose='his own: on 2026-12-02 you were going to write how long to wait after berberine yourself',
     question=('Plan a Trip says "Supplements count too: berberine, for one, slows down some of the liver enzymes that '
               'clear drugs out of you." In turn 87 the line for how long to wait after berberine was left to you, and '
               'I don\'t write that one. (a) leave it as it is, with no waiting time; (b) your line, in your words.'),
     why='Owner edit t88-berberine-wait-is-his has waited for it since 2026-12-02.',
     stays='The sentence as it is, unless you give your line.',
     advice_note='(a) if the plain warning is enough for you.',
     spans=[span_of(P('B366d1'), 'Supplements count too: berberine, for one,')])
