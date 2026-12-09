# The cards of round 81, read by build_r81.py. Turn 126: his "keep going til you need me" (2026-12-09 01:39 local;
# ../../humanize/h91-20261201/HIS-MESSAGE-20261209-0139.md). No string here is %-formatted.

BUILT = '2026-12-09'
H = 'https://www.pangram.com/history/'
MSG = BLOB + 'articles/bad-trips/humanize/h91-20261201/HIS-MESSAGE-20261209-0139.md'
LESSON = BLOB + 'docs/lessons/2026-12-09-0139-bad-trips.md'
TABLE = BLOB + 'articles/bad-trips/humanize/h91-20261201/SECTIONS-WHOLE.md'

INTRO = [
    'Round 81 (2026-12-09). Every section of the guide has now been checked whole in the web app, and every one reads '
    'Human Written, 0% AI. 52 read High in every window. The other 6 have Medium windows only, on list numbers, '
    'headings, a 6-word fragment and three sentences ([the table](' + TABLE + ')).',
    'One of those sentences is yours, in "Ask Before You Touch", and the card has a version that reads High in one '
    'window. Another is my charcoal caution. Six tries showed that the Medium sits on whatever ends that short section, '
    'so it stays as it is. The third is your "And tell medics how much you gave.", 8 words in a section of 1,100, '
    'which I left alone. Pangram: 49 checks of mine this turn, about 142 credits. [What the turn did](' + MSG + '). '
    '[The lesson](' + LESSON + ').',
]

HUG = ("A hug can be too much when they're already overwhelmed. And if you hold them")
HUG2 = ("Even a hug can be too much when they're already overwhelmed, and if you hold them")
card(id='TOUCH', type='plain', advice='approve', approve_label='take it',
     title='1. Ask Before You Touch: "Even" and a join, High in one window',
     whose='his own: the section is his (round 45, TEACH-TOUCH); "Even" and the join are mine',
     what=('"A hug can be too much when they\'re already overwhelmed. And if you hold them..." becomes "Even a hug can be '
           'too much when they\'re already overwhelmed, and if you hold them...".'),
     why=('In the web app the section as it stands reads [Human: High 30, Medium 11, High 112](' + H +
          '95f84045-46ac-46a8-98f7-d5363f3b868f), the Medium on the hug sentence. With the join alone the Medium moved to '
          '"Never touch them in a sexual way, even if they ask you to." ([High 140, Medium 13](' + H +
          '25f8a7f2-52eb-47ec-a112-916415ca343e)).'),
     stays='Every word of yours. "Even" ties the hug to your question about respectful touch: a hug is one kind of it.',
     deciding='"Even" adds a small emphasis: a hug, which people think of as safe, can be too much.',
     advice_note='Approve. It is one word and a comma, and the section reads High in one window.',
     ask_because='the section is yours',
     found_by='the web-app check of every section never checked whole (batch h128e)',
     reading=('The section as it stands: [Human, High 30, Medium 11, High 112](' + H +
              '95f84045-46ac-46a8-98f7-d5363f3b868f).'),
     tested=('With "Even" and the join: [Human, High 154 in one window](' + H + '50468593-b683-476b-8292-bd89503cb2e4).'),
     edits=[replace_words(P("B391"), HUG, HUG2)],
     spans=[span_of(P("B391"), HUG)])
