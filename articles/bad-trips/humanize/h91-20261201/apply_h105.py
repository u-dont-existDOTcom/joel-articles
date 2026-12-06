#!/usr/bin/env python3
"""apply_h105.py - "After the Storm" as he checked it (turn 105; his message of 2026-12-06 16:22 local, "7 i fixed it").

  His check: https://www.pangram.com/history/dbe4b100-2ef3-4bce-82b5-fb934c9424af (Human, one High window of 269 words).
  Against the guide: the paragraph on the fruit of an insight (B430) moves up under the heading; the label B427 is gone;
  B428 keeps my first two sentences with his ", even if her success could be generalized", and his three sentences take
  the place of the list of don'ts; B429's eight questions become his two sentences. The two links of B428 are restored,
  his single line breaks are read as paragraph breaks, and the space after his last full stop is dropped.

  Run with --check to rebuild his checked text from these parts and print its SHA-256 (4d64d980...8cad) without writing.
"""
import hashlib, json, pathlib, re, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
B428 = ("It's tempting to go back in after a rough night and fix it with another ceremony. But the "
        "[reddit poster](https://www.reddit.com/r/mdmatherapy/comments/17nne25/reaching_resolution_32_sessions_over_5_years_for/) "
        "in [Off the Healing Treadmill](#§off-the-healing-treadmill) went through dozens of MDMA sessions that felt harmful "
        "before one finally helped her, and very few people could keep that up, even if her success could be generalized. "
        "Integration therapy has you investigate what the blockage is. Diagnose and debug why that session didn't work or "
        "made things worse while you're sober and thinking well. The same advice applies for the results from intense "
        "breathwork, fasting, pushing kundalini, going without sleep, or meditating or stretching to extremes.")
B429 = ("Sometimes the blockage was medical or environmental rather than psychological. Sometimes there's a change in one's "
        "outward life that's needed in addition to inner change.")
plain = lambda s: re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s).replace('**', '')
md = MD.read_text(encoding='utf-8')
blocks = json.loads(BL.read_text(encoding='utf-8'))
by = {b['id']: b for b in blocks}
if '--check' in sys.argv:
    his = '# After the Storm\n\n' + plain(by['B430']['md']) + '\n' + plain(by['B420']['md']) + '\n\n' + plain(B428) + '\n' + plain(B429) + ' '
    print(hashlib.sha256(his.encode('utf-8')).hexdigest())
    sys.exit(0)
old = '\n\n'.join(by[i]['md'] for i in ('B419', 'B420', 'B427', 'B428', 'B429', 'B430'))
assert md.count(old) == 1
new = '\n\n'.join([by['B419']['md'], by['B430']['md'], by['B420']['md'], B428, B429])
md = md.replace(old, new, 1)
for bid, text in (('B428', B428), ('B429', B429)):
    by[bid]['md'], by[bid]['text'] = text, plain(text)
ids = [b['id'] for b in blocks]
i = ids.index('B419')
assert ids[i:i + 6] == ['B419', 'B420', 'B427', 'B428', 'B429', 'B430']
blocks[i:i + 6] = [by['B419'], by['B430'], by['B420'], by['B428'], by['B429']]
MD.write_text(md, encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: B430 moved up, B427 cut, B428 and B429 his')
