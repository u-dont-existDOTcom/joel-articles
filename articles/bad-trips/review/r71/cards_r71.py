# The cards of round 71, read by build_r71.py (which defines P, PALL, T, whole, span_of, cut_block, cut_words,
# replace_words, card and BLOB). Turn 115: his round-70 answer (export of 2026-12-08 01:00 local;
# ../../humanize/h91-20261201/HIS-MESSAGE-20261208-0100.md). No string here is %-formatted.

BUILT = '2026-12-08'
H = 'https://www.pangram.com/history/'
LNK = {k: 'https://www.pangram.com/history' + v[5]
       for f in sorted((ART / 'humanize' / 'h91-20261201').glob('RESULTS-h117*.json'))
       for k, v in json.loads(f.read_text(encoding='utf-8')).items()}
R115 = BLOB + 'articles/bad-trips/humanize/h91-20261201/RESULTS-H115.md'
LESSON = BLOB + 'docs/lessons/2026-12-08-0100-bad-trips.md'

INTRO = [
    'Round 71 (2026-12-08). Your opening of the helper section is in, word for word, heading included: [Human, High 119 '
    'in one window](' + H + '60e3e2b3-74ba-43fc-8b30-1a77d4ce8606), your check. With "What to Do and Say" after it, it '
    'reads [Human](' + LNK['hlpC0'] + '), with the heading and the Zendo paragraph at Medium there and four short pieces '
    'of the list at Medium or Low.',
    'You are right on both counts. The repository\'s own linter flags the list of three and the paired "doesn\'t ... '
    'neither does" in the try I sent you, and I had not run it on the try. And I named two tells on the card and had '
    'tried a fix for only one of them. Both are checks the page builder now runs before a card can go: a named tell '
    'needs a tried fix, and my new text is linted ([the lesson](' + LESSON + ')).',
    'Then I read "No Rash Actions" for overcompletion the way you read mine. It said three things twice. Said once, it '
    'goes from [AI 92%](' + LNK['nraBase'] + ') to [High 234 in one window](' + LNK['nraSf'] + '): card 2. It takes out '
    'a paragraph and reworks a caution, so it waits for you.',
    'One thing I tried and did not put in: I reworded the "What to Do and Say" list (its two labels said as sentences, '
    'its five questions in a row broken up, which the linter flags), and it read [AI 87%](' + LNK['wtdA'] + '), worse '
    'than the list as it is. Nothing in that list is said twice, so there was no repeat to take out, and changing '
    'its pattern did no good. The list stays as it is.',
    'Card 1: your new heading is cut off in the contents sidebar. The box where you type now says whether a heading '
    'fits. [Every check of this turn](' + R115 + ').',
]

card(id='HEAD-FIT', type='question', advice='ask',
     title='1. "Help by Anchoring, Not Guruing" is cut off in the contents sidebar',
     whose='his own: the heading he typed in round 70\'s box, in the guide word for word',
     question=('Your heading is in. In the post\'s contents sidebar it would show as "Help by Anchoring, Not Gu…": it '
               'needs 226px and a heading of this level has 205.\n'
               '(a) "Anchoring, Not Guruing": fits, and keeps both your words. The section reads the same under it, '
               '[Human, High 120 in one window](' + LNK['hdA'] + ').\n'
               '(b) Keep "Help by Anchoring, Not Guruing" and let the sidebar cut it.\n'
               '(c) Your own: type it in the box as "## ..." and the line under the box says whether it fits.'),
     why=('You asked for "some visible maker for \'your own words\' where it would show me how long it can be". The '
          'box on this page had none until now, so you could not have known. The heading before yours, "Helping? '
          'Anchor, Not Guru", fit.'),
     advice_note='(a): it fits, it keeps "Anchoring" and "Guruing", and the section reads the same under it.',
     spans=[whole(P('B279'))])

P1 = ('When you\'re in an intense altered state, whatever you just saw can feel urgent, like you have to act on it right '
      'now. More likely the urgency is part of the state, and a quick test is whether you can still question the thought '
      '(more on that in If the Trip Feels Amazing).')
LOCK = 'So put yourself on an action lock, and don\'t do anything life-changing for 24–72 hours.'
WRITE = 'Write it down and get some sleep. Then go back over it with a grounded person once your head is clear.'
CAUT = ('That goes double for anything that would harm someone, or that the other person hasn\'t consented to. However '
        'true a revelation felt, it\'s still not OK tonight to murder or assault someone, coerce them, cross their sexual '
        'boundaries, drive recklessly, or harm yourself.')
card(id='NORASH', type='repeat', advice='approve', approve_label='use it',
     title='2. No Rash Actions: each thing said once',
     whose='mine: the five paragraphs it changes are a model\'s wording of the post; his list of don\'ts in the middle is his and is not touched',
     what=('The section said three things twice. Said once:\n'
           '- The urgency. "It isn\'t safe to act on the urgency." said the first paragraph again, and "Treat trip '
           'content first as experience-content ..." said it a third time, four paragraphs down. Both go. The first '
           'paragraph now has you as its subject and your own test from the next section, "whether you can still '
           'question the thought", with the link.\n'
           '- "Write it down and go back over it." The bold line said it, and the caution\'s last sentence said it '
           'again ("write it in the notebook and leave it there until you can go back over it with a clear head"). Now '
           'the caution follows the bold line with "That goes double for ...".\n'
           '- Smaller: "final, cosmic, and urgent" is "urgent"; the lock line has a verb where it had a colon; the '
           'bold line\'s three steps are two sentences; "one grounded person" is "a grounded person"; "it doesn\'t '
           'make it safe tonight for you to" is "it\'s still not OK tonight to".'),
     why=('Your note on the helper section: "so you didn\'t see the tells? overcompletion, list of 3...". This is '
          'that reading done on a section I had not sent you yet, before asking you anything. The section read AI in '
          'every window but one, your list among them.'),
     stays=('Your list of don\'ts, word for word. The lock and its 24–72 hours. Every item of the caution: murder or '
            'assault, coercion, sexual boundaries, reckless driving, harm to yourself, and anything the other person '
            'hasn\'t consented to.'),
     deciding=('What goes that you might want kept: the words "experience-content" and "fact-content", and the '
               'paragraph they led ("Because you saw it, it might feel like you have to act on it ... But more likely '
               'you had an experience, and it can wait until the state has passed"). Its point is the first '
               'paragraph\'s. And the caution no longer says "write it in the notebook" by itself; it leans on the '
               'bold line just above it.'),
     advice_note='Approve. Each part reads High by itself and the section reads High in one window; nothing a reader does is lost.',
     ask_because='it takes out a paragraph that named a distinction of the post, and it reworks a caution',
     found_by='reading the section for overcompletion, this turn',
     reading=('The section as the guide has it: [AI 92%](' + LNK['nraBase'] + '), every window AI but one, with your '
              'list at AI Medium, Human Low and AI Low.'),
     tested=('The section as it would read: [Human, High 234 in one window](' + LNK['nraSf'] + '). By themselves: the '
             'first paragraph [High 54](' + LNK['nraP1b'] + '); with the heading and lock line [High 75](' +
             LNK['nraPc'] + '); the bold line and the caution [High 66](' + LNK['nraTd'] + ').'),
     lint_ok={'B4/E15': 'the caution\'s five harms in one sentence: each is one the guide names, and cutting a caution\'s item is his call',
              'E125': 'the same five-item caution; kept whole on purpose',
              'E41': '"whether you can still question the thought" is his own test, from If the Trip Feels Amazing ("whether you can question your thoughts")',
              'X1': '"don\'t do anything life-changing" is an instruction, the plainest way to say a lock; with "hold off on anything life-changing" the line read Medium beside its paragraph (check c9027ea9), with this it read High (check dd1fce7b)'},
     edits=[{'block': P('B316'), 'before': T(P('B316')), 'after': P1},
            {'block': P('B317'), 'before': T(P('B317')), 'after': LOCK},
            {'block': P('B319'), 'before': T(P('B319')), 'after': WRITE},
            cut_block(P('B320')),
            {'block': P('B321'), 'before': T(P('B321')), 'after': CAUT}],
     spans=[whole(P('B316')), whole(P('B317')), whole(P('B319')), whole(P('B320')), whole(P('B321'))])
