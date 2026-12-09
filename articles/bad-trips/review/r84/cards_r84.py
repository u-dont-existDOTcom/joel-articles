# The cards of round 84, read by build_r84.py. Turn 129: his round-83 export and "you can update the post and the web app"
# (2026-12-09 14:07 local; ../../humanize/h91-20261201/HIS-MESSAGE-20261209-1407.md). No string here is %-formatted.

BUILT = '2026-12-09'
H = 'https://www.pangram.com/history/'
MSG = BLOB + 'articles/bad-trips/humanize/h91-20261201/HIS-MESSAGE-20261209-1407.md'
LESSON = BLOB + 'docs/lessons/2026-12-09-1407-bad-trips.md'
POST = 'https://ibogaqueen.substack.com/p/shadow-work-and-tripsitting-yourself'

INTRO = [
    'Round 84 (2026-12-09). Your two answers are in, each High. This page is the guide as it now stands in '
    '[your post](' + POST + '), updated at 14:22 UTC with "updated 9 Dec, 2026" in the title and no email.',
    'The triage router went in and came straight back out: it read AI 100%, and I had published it before reading its '
    'check, which I should not have done. The two cards ask what goes at the top, and what you mean by updating the web '
    'app. [What each part did](' + MSG + '). [The lesson](' + LESSON + ').',
]

card(id='ROUTER', type='question', advice='ask',
     title='1. The triage router at the top of the post',
     whose='mine: the 15 rows of turn 88 (TRIAGE-ROUTER.md), your choice of a router on 2026-12-02',
     question=('Substack has no tables, so the 15 rows went in as a list ("A seizure: Active Seizure. Medics now? Yes '
               'if ..."), and every row read [AI High](' + H + 'b37b664e-0174-4b9e-bfb4-88279957f728). They are out '
               'again, and the post opens with your web-app link. (a) leave it so; (b) a Datawrapper table embedded '
               'there (Pangram can\'t read an embed, but its links open a new tab); (c) I write the router as a few '
               'sentences that group the situations, check it, and bring it back on a card; (d) something else.'),
     why='Your choice of 2026-12-02: rows in the post itself, not an iframe ("right i agree we don\'t want opening new tab").',
     stays='The post as it is now: your web-app link first, then the guide.',
     advice_note='(a): the web app right above it already routes.',
     spans=[span_of(P('B0'), 'Quick Triage Web-App Version HERE')])

card(id='WEBAPP', type='question', advice='ask',
     title='2. The web app: what "update" means, and your sign-in',
     whose='his own: the app at ibogaqueen.com/1625-2/',
     question=('The live app is not my version 9 of 4 November. Its first screen is an "Optimized quick-reference '
               'companion" now, and about 110 of its lines are new since then. Two things: (1) What should I change? '
               '(a) only what disagrees with the guide now (your charcoal, berberine and cannabinoids, the binder, CBD '
               'amounts and the like), keeping its structure; (b) rebuild it from the guide\'s sections; (c) something '
               'else. (2) I can\'t sign in to WordPress, so please sign in at ibogaqueen.com/wp-admin in the app\'s '
               'browser pane, or tell me you\'ll paste the new version in yourself.'),
     why='Your message: "you can update the post and the web app".',
     stays='The app as it is until you answer.',
     advice_note='(a), and sign in when you have a minute.',
     spans=[span_of(P('B0'), 'Quick Triage Web-App Version HERE')])
