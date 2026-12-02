#!/usr/bin/env python3
"""apply_h93.py - turn 93: his own version of the during-or-soon-after list (B264), in his words.

His message of 2026-12-02 20:07 local (HIS-MESSAGE-20261202-2007.md) answers turn 92's question by doing it: he took my
draft of the two entries and got the whole list to all-high-confidence Human in six checks. The last one
(https://www.pangram.com/history/e4fe68b1-18e8-4526-87e6-773478e6c8f5, 0% AI, one window) is the text applied here,
word for word, with the two links restored and the phone number bold as the guide had them, and his new sentence about
the volunteers as its own paragraph after the two entries.
"""
import json, pathlib, re

ART = pathlib.Path('articles/bad-trips')
MD = ART / 'GUIDE-SO-FAR.md'
BL = ART / 'GUIDE-SO-FAR-blocks.json'

OLD = ("- [Fireside Project](https://firesideproject.org/support-line): U.S.-only according to its current FAQ; phone "
       "or text psychedelic peer support at **623-473-7433**, daily from **11 a.m. to 11 p.m. Pacific Time**.\n"
       "- [TripSit live chat](https://tripsit.me/webchat): a harm-reduction chat you open in your browser, for people "
       "using drugs and for whoever's looking after them.")

NEW = ("- [Fireside Project](https://firesideproject.org/support-line): this is the line to call first if you want to "
       "speak on the phone with someone, although they also have texting. The number is **623-473-7433**, 11 a.m. to "
       "11 p.m. Pacific time, every day. Their FAQ says they are U.S. only, for now.\n"
       "- [TripSit live chat](https://tripsit.me/webchat): If you prefer typing or you're not in the US, open up "
       "TripSit in your browser.")

AFTER = "Both groups are staffed by volunteers who are trained in talking with folks during difficult trips."

md = MD.read_text(encoding='utf-8')
assert md.count(OLD) == 1, 'the two entries are not in the guide as expected'
md = md.replace(OLD, NEW + '\n\n' + AFTER, 1)
MD.write_text(md, encoding='utf-8')

blocks = json.loads(BL.read_text(encoding='utf-8'))
by_id = {b['id']: b for b in blocks}
assert by_id['B264']['md'].strip() == OLD, 'B264 is not the list this script expects'
by_id['B264']['md'] = NEW
by_id['B264']['text'] = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', NEW).replace('**', '')
i = blocks.index(by_id['B264'])
blocks.insert(i + 1, {'id': 'B264b', 'kind': 'p', 'md': AFTER, 'text': AFTER})
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: B264 in his words, B264b added (%d blocks)' % len(blocks))
