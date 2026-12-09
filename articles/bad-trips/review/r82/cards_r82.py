# The cards of round 82, read by build_r82.py. Turn 127: his message of 2026-12-09 13:03 local
# (../../humanize/h91-20261201/HIS-MESSAGE-20261209-1303.md). No string here is %-formatted.

BUILT = '2026-12-09'
H = 'https://www.pangram.com/history/'
MSG = BLOB + 'articles/bad-trips/humanize/h91-20261201/HIS-MESSAGE-20261209-1303.md'
LESSON = BLOB + 'docs/lessons/2026-12-09-1303-bad-trips.md'

INTRO = [
    'Round 82 (2026-12-09). In: your "Even a hug" (TOUCH) and your Activated Charcoal as you checked it, '
    '[High 76 in one window](' + H + 'd9b6600b-aeb2-4b56-b942-fc7e8b14ec27). The repeat you found is lesson h, which '
    'also says my "end of the section" reading was wrong.',
    'Two new sections from your message are in, each in your words and High on its first check. The cards show where '
    'they sit. Pangram: 2 checks of mine this turn, about 2 credits; 70 left at your last check. '
    '[What each part did](' + MSG + '). [The lesson](' + LESSON + ').',
]

card(id='BINDER', type='answer', advice='ask',
     title='1. Microsomal Toxin Binder, after Activated Charcoal',
     whose='his own: his message of 2026-12-09 13:03, nearly word for word; the opening "I\'d tell anyone about" is mine',
     question=('It sits right after Activated Charcoal, with the name linked to the page you gave. Anything off? '
               'Two things I can\'t know: since it has activated charcoal in it, does it flatten a trip the way plain '
               'charcoal does? And the product page I could read calls it "Toxin Binder" and lists Himalayan shilajit '
               'rather than humic and fulvic acid by name, so do you want the name and the list as you gave them? '
               '(a) fine as it is.'),
     why='Your message: "i want to tell people for sure about the Global Healing brand Microsomal Toxin Binder".',
     stays=('[Human, High 67 in one window](' + H + 'a3dc0223-7bbb-4537-af4e-4a5aec9aa544), heading and paragraph.'),
     advice_note='(a), or tell me what to change.',
     spans=[span_of(P('B162b'), "I'd tell anyone about Global Healing's Microsomal Toxin Binder.")])

card(id='NEXT', type='answer', advice='ask',
     title="2. The Next Things I'm Trying, before the appendix",
     whose="his own: his message of 2026-12-09 13:03, nearly word for word",
     question=('It is the last section before "Appendix: More Resources", after Plan a Trip or Ceremony. It keeps your '
               '"ChatGPT thinks regular pectin may work even better". Anything off? (a) fine as it is.'),
     why='Your message: "maybe just put a section at the bottom for \'the next things I\'m trying\'".',
     stays=('[Human, High 108 in one window](' + H + '5d0d6320-be06-4232-a076-81424d265abc).'),
     advice_note='(a), or tell me what to change.',
     spans=[span_of(P('B370b'), "There are still times when zeolite doesn't seem to fix the gut")])
