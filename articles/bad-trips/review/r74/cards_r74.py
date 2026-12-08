# The cards of round 74, read by build_r74.py (which defines P, PALL, T, whole, span_of, cut_block, cut_words,
# replace_words, card and BLOB). Turn 118: his round-73 answers (export of 2026-12-08 15:01 local;
# ../../humanize/h91-20261201/HIS-MESSAGE-20261208-1501.md). No string here is %-formatted.

BUILT = '2026-12-08'
H = 'https://www.pangram.com/history/'
LNK = {k: 'https://www.pangram.com/history' + v[5]
       for f in sorted((ART / 'humanize' / 'h91-20261201').glob('RESULTS-h1[12][0-9]*.json'))
       for k, v in json.loads(f.read_text(encoding='utf-8')).items()}
R118 = BLOB + 'articles/bad-trips/humanize/h91-20261201/RESULTS-H118.md'
LESSON = BLOB + 'docs/lessons/2026-12-08-1501-bad-trips.md'
SECS = BLOB + 'articles/bad-trips/humanize/h91-20261201/SECTIONS-WHOLE.md'
NEW = json.loads((ART / 'humanize' / 'h91-20261201' / 'NEW-h120.json').read_text(encoding='utf-8'))

INTRO = [
    'Round 74 (2026-12-08). Both your answers are in. The four thoughts in "If the Trip Feels Amazing" are one sentence: '
    'after "No Rash Actions" the two sections read [Human: High 373, Medium on the numeral "2.", High 199](' +
    LNK['nr3nJ'] + '). "a" on the examples closes that one.',
    'Your export came through from the page, so its saving works. I have stopped looking for a fault there unless it '
    'happens again.',
    '"When Talk Turns to Harm" took twenty-four tries and still reads AI as a section. Card 1 shows what I found and my '
    'best try, and asks for your eye. Short version: no single change to a sentence moved it; your third paragraph '
    'reads AI as soon as the heading is over it; and the script for emergency services turns everything before it AI '
    'as long as it keeps its protocol words.',
    '[Which sections have been checked whole, and how each reads](' + SECS + '): 8 High, 4 below High, 46 not checked '
    'whole yet. [Every check of this turn](' + R118 + '). [The lesson](' + LESSON + ').',
]

TRY = NEW['P3n'] + '\n\n' + NEW['P4a']
card(id='HARM', type='teach', advice='edit', keep_label='skip this one',
     whose=('he asked: Joel, 2026-11-08 17:22 UTC: "give me your best tries and what would teach you the best and i\'ll '
            'do that". The four paragraphs are his own words (his versions of 2026-11-20 and 2026-12-05); the try is mine'),
     try_keys=['hv3', 'hv4', 'hv5', 'hv6', 'hy1', 'hy2', 'hy3', 'hy5', 'hz1', 'hz2', 'hz3', 'hw1', 'hw2', 'hw3', 'hw4',
               'hx1', 'hx2', 'hx5', 'hq1', 'hq2'],
     try_text=TRY,
     title='1. When Talk Turns to Harm: every paragraph yours, AI 100% as a section',
     reading=('The section as the guide has it: [AI 100% in one window](' + LNK['harm0'] + '). Its first two paragraphs '
              'by themselves: [Human, at Low and Medium](' + LNK['hv1'] + '). Its last two: [AI 100%](' + LNK['hv2'] +
              '). Your third paragraph alone under the heading: [AI 100%](' + LNK['hy7'] + '), though it read High in '
              'your own check, which had no heading.'),
     tested=('My best try changes only the last two paragraphs:\n"' + NEW['P3n'] + '"\n"' + NEW['P4a'] + '"\nUnder the '
             'heading, those two read [Human, High 181 in one window](' + LNK['hw1'] + '). After your first two '
             'paragraphs the section still reads [AI 100%](' + LNK['hx1'] + ').'),
     why=('Twenty-four checks this turn, and every version of the whole section read AI 100%. I changed one thing at a time first '
          '(the two weapon sentences joined, the script\'s clauses joined, a link into the last paragraph, a reason '
          'added), and none of those moved it. Then I cut it in halves and pairs. Your first two paragraphs read Human '
          'by themselves and the last two read AI, so I rewrote the last two. They read High as a pair and AI as soon '
          'as your first two are above them, and without the last paragraph the section reads [AI 44%](' + LNK['hw4'] +
          '). The High of the pair is not solid either: with its first sentence turned round to put the advice first '
          '(the linter asked for that), the same two paragraphs read [AI 98%](' + LNK['hq1'] + '). So I have a pair '
          'that passes alone and no section that passes, and I can\'t see what in the whole Pangram is reading.'),
     sense=('No fresh reader read it: this session starts no agents unless you ask. Reading it myself for sense, three '
            'things. Nothing in the section says to call emergency services before the paragraph on how to speak with '
            'them; my try opens it with "If it comes to calling emergency services". The third paragraph is five '
            'orders with no reason in any; my try says them as what you would do and gives one reason, yours from the '
            'touch section ("they might feel attacked and fight"). And in two checks the AI windows begin at your line '
            '"Tonight the commandment we obey is no harm ..." ([one](' + LNK['harmD'] + '), [two](' + LNK['hw4'] +
            ')). I reworded its list of three ("no harm, no need to prove anything, no mission to complete") as two '
            'plain sentences, and the section read [AI 100%](' + LNK['hx2'] + ') as before, so I left the line as you '
            'wrote it. It does put "tonight" on harm, which you objected to in my caution; here it is a line said to '
            'someone in the moment.'),
     advice_note=('Edit it: these are your words and I could not make the section read Human. These are the AI tells I '
                  'fixed in my try: "shift your focus from philosophy to safety" (a from-to frame); "Don\'t attempt to '
                  'physically wrestle away a weapon. The only time you should consider physically removing the means '
                  'of violence would be when it can be done" (the weapon said twice, with a passive); five orders in a '
                  'row with no reason; no link into the paragraph on emergency services; and "crisis-trained '
                  'responders or EMS if available to help with de-escalation" (the words of a protocol in a script '
                  'someone says aloud, which read AI quoted and unquoted). I also tried your "Tonight" line without '
                  'its list of three, which changed nothing, so that line is yours as written. I can\'t find any more AI tells here. Can '
                  'you help show me the tells I\'m missing?'),
     lint_ok={'B4/E15': 'the four don\'ts of his third paragraph (block, crowd, threaten, mock) are his content, kept in one sentence as he had them',
              'E186': '"without being noticed and turned into a target" is his own wording, kept',
              'O65': 'with the advice put first the two paragraphs read AI 98% (check 1f3ab4c7) where this order read High 181 (check 6ca6b96a)'},
     spans=[whole(P('B286')), whole(P('B289')), whole(P('B291')), whole(P('B293'))])
