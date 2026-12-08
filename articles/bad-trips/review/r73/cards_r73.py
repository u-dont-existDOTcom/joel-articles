# The cards of round 73, read by build_r73.py (which defines P, PALL, T, whole, span_of, cut_block, cut_words,
# replace_words, card and BLOB). Turn 117: his answers to round 72, given in the chat at 2026-12-08 13:54 local
# (../../humanize/h91-20261201/HIS-MESSAGE-20261208-1354.md). No string here is %-formatted.

BUILT = '2026-12-08'
H = 'https://www.pangram.com/history/'
LNK = {k: 'https://www.pangram.com/history' + v[5]
       for f in sorted((ART / 'humanize' / 'h91-20261201').glob('RESULTS-h119*.json'))
       for k, v in json.loads(f.read_text(encoding='utf-8')).items()}
HIS = H + '2343e6fd-a389-4762-8a48-390b829f0d14'
R117 = BLOB + 'articles/bad-trips/humanize/h91-20261201/RESULTS-H117.md'
LESSON = BLOB + 'docs/lessons/2026-12-08-1354-bad-trips.md'

INTRO = [
    'Round 73 (2026-12-08). Both your answers are in. The list of don\'ts is cut, and "No Rash Actions" is your three '
    'paragraphs: [Human, High 126 in one window](' + LNK['nr3'] + ') with its heading. "Dealing With Sorrow" is the card '
    'with your quote as one sentence: [Human, High 168 in one window](' + HIS + '), your check.',
    'Your note on sentences of two or three words, used where the guide still had them. Two were the post\'s wording, so '
    'I tested them and put them in. The five quoted questions in "What to Do and Say" ("Music or quiet?" "Water?") are '
    'one sentence now: with your opening before it, [Human, High 183 in one window](' + LNK['hlp3J2'] + '), where it read '
    '[Medium 65, High 55, Medium 12, Low 3, Medium 5, High 21, Medium 6](' + LNK['hlp3'] + '). And the line that ended '
    '"one simple signal: love is here." in "Hand on Heart, Gratitude" is one clause: [Human, High 192 in one window](' +
    LNK['hh1'] + '). Say if you want either back. The third is a sentence of yours, so it is card 2.',
    'The page: you were right that it never said how many cards it had. The bar read "0 of 1 decided · 1 of 1 questions '
    'answered" for two cards. It now says "1 of 2 cards answered", the cards are listed by name just below with a jump '
    'to each, and the save panel names any card with no answer. Saving does not wait for them.',
    'Found while checking: "When Talk Turns to Harm" reads [AI 100% as a whole section](' + LNK['harm0'] + '), though '
    'each of its four paragraphs is yours and read High by itself. Without the script for emergency services it reads '
    '[AI 45%](' + LNK['harmD'] + '). No card yet: I try fixes before I ask. It is next.',
    '[Every check of this turn](' + R117 + '). [The lesson](' + LESSON + ').',
]

B324 = T(P('B324'))
OLD = '"I am God. I am chosen. Everybody must hear this tonight. I finally understand everything."'
NEW = '"I am God, I am chosen, everybody must hear this tonight, and I finally understand everything."'
assert B324.count(OLD) == 1
card(id='AMAZING', type='plain', advice='approve', approve_label='use it',
     title='2. If the Trip Feels Amazing: the four short thoughts as one sentence',
     whose='his own: the first paragraph of the section he rewrote and checked himself',
     what=('Your first sentence quotes four thoughts as four sentences of two to five words: "I am God. I am chosen. '
           'Everybody must hear this tonight. I finally understand everything." Joined with commas they are one quoted '
           'sentence. Nothing else in the section changes.'),
     why=('Your note on the last round\'s card for "Dealing With Sorrow": "pangram doesn\'t like super short sentences like 2-3 words or so". '
          'After "No Rash Actions", two of these read Medium.'),
     stays='Every word of the four thoughts, in your order. I added the commas and an "and".',
     deciding=('Four short sentences sound like racing thoughts; one sentence with commas sounds a little calmer. If '
               'the staccato is what you want, keep yours: it reads Human either way.'),
     advice_note='Approve if the look of it doesn\'t matter to you; keep yours if the staccato does.',
     ask_because='it is your own sentence',
     found_by='the linter\'s new flag for sentences of one to three words, and the check of the two sections together',
     reading=('The two sections as they stand: [Human: High 149, Medium 3 on "I am chosen.", High 5, Medium 4 on "I '
              'finally understand everything.", High 211, Medium 1 on the numeral "2.", High 199](' + LNK['nr3n'] + ').'),
     tested=('With the four thoughts as one sentence: [Human: High 373, Medium 1 on the numeral "2.", High 199](' +
             LNK['nr3nJ'] + ').'),
     edits=[{'block': P('B324'), 'before': B324, 'after': B324.replace(OLD, NEW)}],
     spans=[span_of(P('B324'), OLD)])

card(id='EXAMPLES', type='question', advice='ask',
     title='1. No Rash Actions no longer names what counts as life-changing',
     whose='his own: his three paragraphs of round 71; the list he cut was his too',
     question=('Your cut is in. One thing it takes with it: the list was the only place the guide named the acts '
               'themselves (driving, travelling, breaking up, quitting your job, the message, the post, the big '
               'purchase). In round 21 the danger list in "If the Trip Feels Amazing" was cut because this list said '
               'it, so that section doesn\'t name them either.\n'
               '(a) Fine as it is: "don\'t do anything life-changing" is enough.\n'
               '(b) You want a few of them back in your own words: type the sentence in the box and I\'ll place and '
               'check it.'),
     why='You may not have had round 21\'s cut in mind when you cut the list. If you did, answer "a" and it is closed.',
     advice_note='(a), unless you miss the examples. I won\'t write them for you.',
     spans=[whole(P('B317'))])
