# The cards of round 70, read by build_r70.py (which defines P, PALL, T, whole, span_of, cut_block, cut_words,
# replace_words, card and BLOB). Turn 114: his round-69 answers (export of 2026-12-08 00:20 local;
# ../../humanize/h91-20261201/HIS-MESSAGE-20261208-0020.md). No string here is %-formatted.

BUILT = '2026-12-08'
H = 'https://www.pangram.com/history/'
# every link of this turn's checks, read from the saved results so none is typed by hand
LNK = {k: 'https://www.pangram.com/history' + v[5]
       for f in sorted((ART / 'humanize' / 'h91-20261201').glob('RESULTS-h116*.json'))
       for k, v in json.loads(f.read_text(encoding='utf-8')).items()}
R114 = BLOB + 'articles/bad-trips/humanize/h91-20261201/RESULTS-H114.md'
LESSON = BLOB + 'docs/lessons/2026-12-08-0020-bad-trips.md'
ASKED = ('he asked: Joel, 2026-11-08 17:22 UTC: "give me your best tries and what would teach you the best and i\'ll do '
         'that"; 2026-11-14 22:08 UTC: "didn\'t understand why you gave me no cards and quit working tho"')

INTRO = [
    'Round 70 (2026-12-08). Your "Get One Human Anchor" is the section now, word for word: [Human, High 288 in one '
    'window](' + LNK['anchHisA'] + ') by itself and [High 472 in one window](' + LNK['anchHisC'] + ') with "Alone at 3 '
    'in the Morning" after it. Mine on it: the bold that was there, the link on Who to Contact, and the script kept as a '
    'quoted block with your quotation marks.',
    '"Too Intense? Stabilizers" is in your order with your lead-in, one doubled word out ("but they so far they seem" '
    'is "but so far they seem"). The lead-in reads [High 235](' + LNK['leadHisPair'] + ') with the sniffer paragraph '
    'and [High 323](' + LNK['leadHisSec'] + ') where it sits. The new joins read High too: [CBD isolate into DMSO](' +
    LNK['junc1'] + '), and [Lime or EOs into the next chapter](' + LNK['junc3'] + ') (its heading alone at Medium 5). '
    'Your note that you haven\'t tried mango leaf tea or lime or EOs with the other psychedelics is on my list to bring '
    'back to you before this is published; nothing about it is in the guide.',
    'One fix of mine went in with that. With your paragraph gone from the top, the last sentence of the CBD isolate '
    'section read [Low](' + LNK['stabOpen'] + '). It was a model\'s closer: "... and I haven\'t worked out what decides '
    'which. The same person can get it one way in one session and the other way the next, so deep in an iboga trip CBD '
    'is a gamble." It now ends on your own words from 2 December: "It\'s hard to understand how it affects each person '
    'differently each time." The chapter\'s opening reads [High 423 in one window](' + LNK['cbdEnd'] + ').',
    'What your version of the anchor section showed me, with three checks that put one sentence of mine back at a '
    'time: [the lesson](' + LESSON + '). The short of it: my card said I could find no more AI tells while my own '
    'records named seven in the text I showed you, and you cut or replaced four of them. The page builder now compares '
    'each card with those records and refuses one that leaves a named tell unsaid.',
    'One card: "Helping? Anchor, Not Guru", the next section in the order, still reads AI after two more tries. [Every '
    'check of this turn](' + R114 + ').',
]

TRY = ('When someone is crying, grieving, or touching an old wound, they don\'t need you to interpret it for them. '
       'Questions every thirty seconds don\'t help, and neither does "bro, you\'re purging ancestral karma" while '
       'they\'re white-knuckling the carpet.')
card(id='HELPER-TEACH', type='teach', advice='edit', whose=ASKED, keep_label='skip this one',
     try_keys=['hlpSec', 'hlp280', 'hlp82', 'hlpSec2', 'hlpPair2'],
     title='1. Helping? Anchor, Not Guru: two more tries with your last two lessons, still AI',
     reading=('The section as the guide has it: [AI 100%](' + H + 'b5807ffd-8fe9-47d4-abc9-c2cff0e98fd5), every window '
              'AI, your own last sentence among them (AI Medium).'),
     tested=('My best try, for sense: the first paragraph as it is, then "' + TRY + '" and your sentence after it. As '
             'a section it reads [AI 86%: AI Medium 85, AI Low 23, then your sentence at Human Low 28](' +
             LNK['hlpSec2'] + '). The new paragraph with only your sentence after it: [AI 100%, your sentence AI Low](' +
             LNK['hlpPair2'] + ').'),
     sense=('No fresh reader read it: this session starts no agents unless you ask. Reading it myself for sense, three '
            'things. The Zendo sentence makes the reader wait about forty words to learn why they are reading about '
            'the Zendo Project, and it lists four principles without saying what a helper does with any of them. '
            '"Calls for loving awareness" and your sentence after it ("the task is to send love to the one who is '
            'suffering") say one thing twice; my try drops the first, so "loving awareness" would no longer be in this '
            'section. And "talking them through it rather than down from it" comes right after two chapters on '
            'calming a trip and stopping one; a reader could ask how those fit together.'),
     why=('This turn I tried what your last two fixes taught: people as the subjects of the sentences, and the point '
          'first. The first try opened the Zendo paragraph on what the helper does and said the four principles as '
          'things to do, and it read worse than the guide\'s by itself ([Human Low 89](' + LNK['hlp280'] + '), where '
          'the guide\'s reads [High](' + H + 'c19e2a65-dd9f-4c39-bd2f-25d9b7c4c00b)), so the try above keeps the '
          'guide\'s. In both tries the sentence with the karma line reads AI, whatever I put around it. The section '
          'is short, and nothing in my two paragraphs is a sentence only you would write, which is what carried the '
          'anchor section in your version.'),
     advice_note=('Edit it: the two paragraphs in your words. These are the AI tells I fixed: "Crying, grieving, '
                  'remembering, or touching a genuine wound calls for loving awareness" and "Interrogation, analysis '
                  'every thirty seconds, and ... are generally less helpful" (a list as the subject of each '
                  'sentence), and loving awareness said again by your next sentence. These I still see and could not '
                  'fix: "sums up its approach in four principles: creating a safe space, sitting with the person '
                  'rather than guiding them" (four things listed in one sentence; my fix of it read worse), and '
                  '"Questions every thirty seconds don\'t help, and neither does" in my try (a paired negative). Can '
                  'you help show me the tells I\'m missing? Your last sentence stays as it is.'),
     spans=[whole(P('B280')), whole(P('B82'))])
