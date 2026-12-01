"""apply_h91.py - turn 85's change to the guide, from the repo root:

  python3 articles/bad-trips/humanize/h91-20261201/apply_h91.py

His answer of 2026-12-01 16:14 UTC to turn 84's question "Cut the bridge line before Tripsitting Yourself or Others?":
"cut if duplicate stuff yeah". B224 ("Once the body is stable and those tools have done what they can, ...") read AI High
in all six wordings since h42; it carries no fact or warning, and the heading after it says the same move. Cut; the
niacin section now ends, then the image, then "Tripsitting Yourself or Others". The cut is on KEEP-AS-IS.json (C22) so
no pass puts it back.

Nothing new of mine goes in this turn: the drafts in DRAFTS.md wait for their Pangram checks (gate
bad-trips-2026-11-12l), which this session could not run (RESULTS.md says why).
"""
import json
import pathlib

REPO = pathlib.Path(__file__).resolve().parents[4]
ART = REPO / 'articles' / 'bad-trips'
B224 = ('Once the body is stable and those tools have done what they can, fear, grief, memory, certainty, and whatever '
        'else the altered mind has opened still need somebody to sit with them.')
blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
ids = [x['id'] for x in blocks]
if 'B224' in ids:
    i = ids.index('B224')
    assert blocks[i]['md'] == B224, 'B224 changed since the turn began'
    assert blocks[i - 1]['kind'] == 'hr' and blocks[i + 1]['kind'] == 'image', 'neighbours changed'
    del blocks[i]
    (ART / 'GUIDE-SO-FAR.md').write_text('\n\n'.join(x['md'] for x in blocks) + '\n', encoding='utf-8')
    (ART / 'GUIDE-SO-FAR-blocks.json').write_text(json.dumps(blocks, ensure_ascii=False, indent=1) + '\n',
                                                  encoding='utf-8')
    print('applied: B224 cut')
else:
    print('B224 already cut')
