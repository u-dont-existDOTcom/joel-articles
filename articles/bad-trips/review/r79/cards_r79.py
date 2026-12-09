# The cards of round 79, read by build_r79.py. Turn 124: his free check of draft C (2026-12-09 00:45 local;
# ../../humanize/h91-20261201/HIS-MESSAGE-20261209-0045.md). No string here is %-formatted.

BUILT = '2026-12-09'
H = 'https://www.pangram.com/history/'
MSG = BLOB + 'articles/bad-trips/humanize/h91-20261201/HIS-MESSAGE-20261209-0045.md'
LESSON = BLOB + 'docs/lessons/2026-12-09-0045-bad-trips.md'

INTRO = [
    'Round 79 (2026-12-09). Your free check of the whole guide reads [Human Written, 100%](https://www.pangram.com/feed/'
    'b55cfe0d-5b39-4298-afed-defbc2de85c4). What it read below High I checked in the web app, section by section. '
    'ZeoCharge, CBD Isolate, Niacin and After the Storm read High in one window there, so their Mediums were the '
    'extension\'s small windows. My planning paragraph reads High alone and in its section, with one Medium only when '
    'your MDMA paragraph comes before it, and none of my three tries cleared that, so it stays as it is.',
    'One section of yours reads below High in the web app too: "(Re)defining \'Bad Trip\'". The card has the version '
    'that reads High in one window. Pangram: 13 checks of mine this turn, about 37 credits; your dashboard shows 540 '
    'left. [Your message with what each part did](' + MSG + '). [The lesson](' + LESSON + ').',
]

A = ('Old painful memories could have been triggered, or you may have gone in with a fearful or unloving mindset, or the '
     'setting or people around you could have fed into it. Be kind to yourself or to whoever\'s going through it, because '
     'blaming anyone only makes the experience heavier.')
A2 = ('Old painful memories could have been triggered, or you may have gone in with a fearful or unloving mindset, or the '
      'setting or people around you could have fed into it, so be kind to yourself or to whoever\'s going through it, '
      'since blaming anyone only makes the experience heavier.')
CUT = ('And even though every difficult experience can be a learning or healing opportunity, it still makes sense to first '
       'reduce the trauma the trip itself is causing, so we can address what was already there underneath.')
S = ('And we could practice to see that spot on the floor without such a crude pointer. Samsara, the cycle of existence, '
     'already offers no shortage of difficult experiences to process.')
S2 = ('And we could practice to see that spot on the floor without such a crude pointer, since samsara, the cycle of '
      'existence, already offers no shortage of difficult experiences to process.')
card(id='REDEF', type='plain', advice='approve', approve_label='take all three',
     title='1. (Re)defining "Bad Trip": two joins and one cut, High in one window',
     whose='his own: the section is his (round 44 and round 24); the joins and the cut are mine',
     what=('Three changes to your section: "Be kind to yourself..." joined to the sentence before it with "so", and its '
           '"because" made "since"; the sentence "And even though every difficult experience..." cut, since your '
           'garbage-on-the-floor picture right after it makes the same point; "Samsara, the cycle of existence..." joined '
           'to the sentence before it with "since".'),
     why=('In the web app the section as it stands reads [Human: High 121, Medium 19, High 37, Medium 36, High 82](' + H +
          'c7dfc4b5-6e37-4136-b8d3-cb97ca3ab1b0), the Mediums on "Be kind..." and "And even though...". With only the cut, '
          '[Medium 19 on "Be kind..." and Medium 14 on "Samsara..."](' + H + '621177c8-a84a-4c8a-9158-6c10f03bddde).'),
     stays=('Every point: the causes, the kindness and why, the garbage picture, samsara as the teacher you already have.'),
     deciding=('The cut drops "every difficult experience can be a learning or healing opportunity". Your picture says '
               'the rest of it ("thanks for showing me that spot, but now I have to clean up the new mess first").'),
     advice_note='Approve. Each sentence keeps your words, and the whole section reads High in one window.',
     ask_because='the section is yours',
     found_by='his free checks of drafts A, B and C (Medium on these sentences each time), then the web app',
     reading=('The section as it stands: [Human, High 121, Medium 19, High 37, Medium 36, High 82](' + H +
              'c7dfc4b5-6e37-4136-b8d3-cb97ca3ab1b0).'),
     tested=('With all three: [Human, High 261 in one window](' + H + '6f749caf-e468-413b-a7d1-af5f67ac7a1b).'),
     edits=[replace_words(P('B330b'), A, A2), cut_words(P('B330c'), CUT), replace_words(P('B357'), S, S2)],
     spans=[span_of(P('B330b'), A), span_of(P('B330c'), CUT), span_of(P('B357'), S)])
