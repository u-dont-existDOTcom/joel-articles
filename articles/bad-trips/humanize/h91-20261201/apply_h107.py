#!/usr/bin/env python3
"""apply_h107.py - "If the Trip Feels Amazing" as he rewrote it (turn 107; his message of 2026-12-06 20:52 local).

  His check: https://www.pangram.com/history/9c1bcfdd-b241-48d8-8674-97c01ca92ef1 (Human, 446 words: High 246 and High
  199; the one-word window between them is the numeral "2.", which he says to ignore). The whole section is his: "the
  whole section actually sounded super lame and generic ... i fixed it". Applied word for word; the label and the two
  questions take the bold the guide gave them, and the space after "play out." is dropped.

  --check rebuilds his checked text from these parts and prints its SHA-256 (960331bf...5dcf) without writing.
"""
import hashlib, json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
P1 = ("The action lock applies even more when the trip feels blissful and you're thinking \"I am God. I am chosen. Everybody "
      "must hear this tonight. I finally understand everything.\" The important thing is whether you can question your "
      "thoughts. Most people don't practice this in daily life, and then when their thoughts get super powerful, they don't "
      "understand how to choose the skillful ones. If everyone \"must\" do something, what happens when reality hits and "
      "they don't do it? That's what happens in daily life, so if God isn't able to handle that, that's not a very powerful "
      "God. What happens when someone says your ideas are wrong, can you listen and consider their points? That's what "
      "differentiates grandiosity and mania from genuine spiritual insight. It doesn't mean that everyone has to understand "
      "you for your experience to be valid for you, but it's not valid for them until they decide that it is.")
LABEL = "Two questions that help at this point would be:"
Q1, A1 = ("How much and how deeply have I slept?",
          " Because going without deep, relaxing, restorative sleep can set mania off by itself, so adhering to a normal sleep "
          "schedule should be prioritized over any mission, even if you don't feel tired when you should. And besides, "
          "everyone needs to get deep restorative sleep, so what is the mission worth if it can't even accomplish that first?")
Q2, A2 = ("Is this pattern I'm in now something I've already learned about?",
          " It helps to reflect on that, because almost invariably in life we go through lessons we already learned to some "
          "extent, due to a lack of integration. And when we ignore the lessons, they come back more forcefully, but with less "
          "room for nuanced understanding. If we can go back and see why we failed to apply them in the past, we can ask "
          "something more useful this time, even if it's just \"help me understand how to integrate this better than I have "
          "before, considering how it tends to play out.\"")
P3 = ("Anyone who has lived for a bit has already gone through periods where they didn't sleep well and their mind wasn't "
      "working optimally as a result. Other people are important to rely on as mirrors when our self-awareness lags behind. "
      "If the lost restorative sleep, racing thoughts and/or pressured speech (talking so fast nobody can get a word in) "
      "have come around before, or everyone's telling you you're not yourself, show those pattern observations to a "
      "grounded person or a professional before you act on any compulsion.")
if '--check' in sys.argv:
    his = ('## If the Trip Feels Amazing\n' + P1 + '\n\n' + LABEL + '\n\n1. ' + Q1 + A1 + '\n\n2. ' + Q2 + A2 + ' \n\n' + P3)
    print(hashlib.sha256(his.encode('utf-8')).hexdigest())
    sys.exit(0)
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by = {b['id']: b for b in blocks}
old = '\n\n'.join(by[i]['md'] for i in ('B324', 'B326', 'B327'))
assert md.count(old) == 1
new = {'B324': P1, 'B326': '**' + LABEL + '**', 'B327': '1. **' + Q1 + '**' + A1, 'B327b': '2. **' + Q2 + '**' + A2, 'B327c': P3}
md = md.replace(old, '\n\n'.join(new[i] for i in ('B324', 'B326', 'B327', 'B327b', 'B327c')), 1)
ids = [b['id'] for b in blocks]
i = ids.index('B327')
for bid in ('B324', 'B326', 'B327'):
    by[bid]['md'], by[bid]['text'] = new[bid], new[bid].replace('**', '')
extra = []
for bid in ('B327b', 'B327c'):
    b = dict(by['B327'])
    b.update({'id': bid, 'md': new[bid], 'text': new[bid].replace('**', '')})
    extra.append(b)
blocks[i + 1:i + 1] = extra
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: B324, B326, B327 his; B327b and B327c new')
