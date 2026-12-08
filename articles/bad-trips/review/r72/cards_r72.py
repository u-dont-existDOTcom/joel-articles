# The cards of round 72, read by build_r72.py (which defines P, PALL, T, whole, span_of, cut_block, cut_words,
# replace_words, card and BLOB). Turn 116: his round-71 answers (export of 2026-12-08 12:57 local;
# ../../humanize/h91-20261201/HIS-MESSAGE-20261208-1257.md). No string here is %-formatted.

BUILT = '2026-12-08'
H = 'https://www.pangram.com/history/'
LNK = {k: 'https://www.pangram.com/history' + v[5]
       for f in sorted((ART / 'humanize' / 'h91-20261201').glob('RESULTS-h118*.json'))
       for k, v in json.loads(f.read_text(encoding='utf-8')).items()}
HIS = H + 'b08985a6-292c-499d-a6fc-139c69dfe52a'
R116 = BLOB + 'articles/bad-trips/humanize/h91-20261201/RESULTS-H116.md'
LESSON = BLOB + 'docs/lessons/2026-12-08-1257-bad-trips.md'

INTRO = [
    'Round 72 (2026-12-08). Both your answers are in. The helper section\'s heading is "Anchoring, Not Guruing". "No Rash '
    'Actions" is your version, word for word: [Human, High 117 in one window](' + HIS + '), your check; with its heading '
    'and your list of don\'ts, [Human, High 219 in one window](' + LNK['nr2B'] + ').',
    'You are right about the murder line, and it was a worse miss than a tell. I reworded "safe tonight" as "not OK '
    'tonight", tested it, and told you every item of the caution stayed, without once asking what the sentence says is '
    'allowed. Where it came from: the section\'s clock, wait 24 to 72 hours and look again, had been carried onto things '
    'no waiting makes OK. The linter now fails a sentence like it, and I went through the guide for the same thing: no '
    'other line of mine has it ([the lesson](' + LESSON + ')).',
    'One thing your version could not settle: your list of don\'ts was not in the box you rewrote the section in. The box '
    'held only the paragraphs my card changed, and the list stood between two of them. That is fixed in the page (a '
    'paragraph between two edited ones is in the box now). Card 1 asks where the list goes.',
    'Bold: only the lock sentence is bold now ("So put yourself on an action lock, and don\'t do anything life-changing '
    'for 24–72 hours."). Say if you want more of the paragraph bold.',
    'Card 2 is "Dealing With Sorrow", read first for what each line tells the reader and what it says twice, then '
    'checked: [AI 79%](' + H + '1e572807-d21c-4e94-94c3-a2a07dd7eb97) as it stands, [Human, High](' + LNK['sorV3'] +
    ') as on the card. [Every check of this turn](' + R116 + ').',
]

card(id='LIST-WHERE', type='question', advice='ask',
     title='1. Where does your list of don\'ts go in No Rash Actions?',
     whose='his own: his list of don\'ts, word for word, and his three paragraphs of round 71 around it',
     question=('Your version joined the lock line and the write-it-down line, which used to stand on either side of '
               'this list, so the list needed a new place. All three read the same in Pangram.\n'
               '(a) As it is now: after your three paragraphs, so they stay together as you checked them, and the '
               'section ends on the list. [Human, High 219 in one window](' + LNK['nr2B'] + '); with the next section\'s '
               'opening after it, [Human](' + LNK['nr2Bn'] + ').\n'
               '(b) Before the lock: first paragraph, the list, then "So put yourself on an action lock ...", and the '
               'section ends on "That goes double ...". [Human, High 219 in one window](' + LNK['nr2C'] + ').\n'
               '(c) Between the lock paragraph and "That goes double ...". [Human, High 219 in one window](' +
               LNK['nr2A'] + '). Then "That goes double" comes right after "maybe don\'t" and "think twice", which '
               'would make the line about harm sound optional.'),
     why=('I could not tell from your version where you meant it. Your check of the three paragraphs has no list in '
          'it either.'),
     advice_note='(a) or (b). (a) is your version untouched. (b) ends the section on the caution.',
     spans=[whole(P('B318'))])

P4 = 'Part of what hurts about missing someone is the fantasy that loving them means needing them to come back.'
P5 = ('In love states, people often just enjoy the love, or send heart emojis to everybody, which is nice. But it does more '
      'good where love is missing:')
card(id='SORROW', type='repeat', advice='approve', approve_label='use it',
     title='2. Dealing With Sorrow: the contrast said once',
     whose='mine: the four paragraphs it changes are the post\'s wording, one with a line he approved on a card in round 19, one a fix of mine of 2026-11-07; the opening, the quote, the sentence about Bee and the list are not touched',
     what=('The section says "missing hurts, sending love feels good" four times: your opening, the quote, the '
           'paragraph on contraction ("Missing someone is a contraction. There\'s a hunger and an ache to it ... Sending '
           'love is different. Sending love is pleasure in itself ... Love can bless without grabbing."), and "The '
           'difference is enormous." Said once, by your opening and the quote:\n'
           '- The paragraph on contraction keeps the one thing the quote doesn\'t say, the fantasy that loving them '
           'means needing them to come back. That is what the list\'s first line then answers ("without demanding that '
           'they come back").\n'
           '- "The difference is enormous." goes.\n'
           '- The two lines on love states are one paragraph that leads into the list. "The mistake people often make" '
           'and "it\'s nice" pulled against each other; now enjoying it is nice and sending it where it\'s missing does '
           'more good.'),
     why=('I read the section for what it says twice before changing any wording, and read each line that stays for '
          'what it tells the reader. Every paragraph here had passed by itself, and the section read AI on everything '
          'after the quote.'),
     stays=('Your opening, the quote, "it took me months of daily loveyhuasca after my ex-wife Bee left to understand '
            'it", the heart emojis, and all four lines of the list, word for word.'),
     deciding=('What goes that you might want kept: the word "contraction" (you approved "Missing someone is a '
               'contraction." in round 19); "it keeps circling back to you"; "Sending love is pleasure in itself, even '
               'when the person is gone"; "Love can bless without grabbing."; and "the deepest utility". If one of '
               'those is yours and you want it, say which and I will put it back and check it.'),
     advice_note='Approve, unless one of the lines that go is one you want.',
     ask_because='it changes a line you approved on a card in round 19 and takes out "Love can bless without grabbing."',
     found_by='reading the section for what it says twice, this turn',
     reading=('The section as the guide has it: [AI 79%](' + H + '1e572807-d21c-4e94-94c3-a2a07dd7eb97), AI on every '
              'window after the quote.'),
     tested=('The section as it would read: [Human: High 37, Medium on the quote\'s first two words, High 123](' +
             LNK['sorV3'] + '). With the whole of "Hand on Heart, Gratitude" after it: [3% AI](' + LNK['sorNext3'] +
             '), every window of this section Human (my sentence on missing at Medium), the one AI Low window on the '
             'next section\'s line "There\'s no need to manufacture loving thoughts ...".'),
     lint_ok={'B4/E15': '"just enjoy the love, or send heart emojis to everybody" is the post\'s pair of two, kept as it was; the section reads High with it (check 3a07aece)',
              'B7': 'the paragraph\'s last sentence is the lead-in to the list that follows it, not a landing line'},
     edits=[{'block': P('B380'), 'before': T(P('B380')), 'after': P4},
            cut_block(P('B381')),
            {'block': P('B382'), 'before': T(P('B382')), 'after': P5},
            cut_block(P('B383'))],
     spans=[whole(P('B380')), whole(P('B381')), whole(P('B382')), whole(P('B383'))])
