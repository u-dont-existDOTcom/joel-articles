#!/usr/bin/env python3
"""apply_h115.py - his round-70 answer (turn 115; his export of 2026-12-08 01:00 local).

HELPER-TEACH, revised: his own version of the section's opening, word for word. The heading is "Help by Anchoring, Not
Guruing" (was "Helping? Anchor, Not Guru"); the Zendo paragraph stays as it was; the second paragraph is one sentence,
"When someone is grieving or touching an old wound, they don't need you to interpret it for them, nor pester them with a
bunch of questions." (the karma line and "loving awareness" are gone, his cut); his last sentence stays. His check of the
four blocks: Human, High 119 in one window (60e3e2b3). --check prints what would change without writing.
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
HEAD = '## Help by Anchoring, Not Guruing'
P82 = ("When someone is grieving or touching an old wound, they don't need you to interpret it for them, nor pester them "
       "with a bunch of questions.")
blocks = json.loads(BL.read_text(encoding='utf-8'))
assert MD.read_text(encoding='utf-8') == '\n\n'.join(b['md'] for b in blocks) + '\n'
by = {b['id']: b for b in blocks}
ids = [b['id'] for b in blocks]
i = ids.index('B279')
assert ids[i:i + 4] == ['B279', 'B280', 'B82', 'B83'] and by['B279']['md'].strip() == '## Helping? Anchor, Not Guru'
assert by['B82']['md'].startswith('Crying, grieving, remembering, or touching a genuine wound calls for loving awareness.')
if '--check' in sys.argv:
    print('would apply: B279 "%s"; B82 "%s"' % (HEAD, P82))
    sys.exit(0)
by['B279']['md'], by['B82']['md'] = HEAD, P82
MD.write_text('\n\n'.join(b['md'] for b in blocks) + '\n', encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: his heading and his second paragraph of the helper section')
