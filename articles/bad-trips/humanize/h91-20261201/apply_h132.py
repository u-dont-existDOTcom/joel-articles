#!/usr/bin/env python3
"""apply_h132.py - his ToC hint (turn 132; he added it to the live post himself, 2026-12-09 15:57 local).

He put "Mouse over to the left of this guide to see the Table of Contents menu." in bold at the top of the post, under the
web-app link, and asked for it on every long article ("people don't generally know about that on substack, it's hard to
see unless you mouse over"). His words, as the live post has them (read back from body_html 15:57:54 UTC); the guide
gets the same line so the next whole-post update keeps it.
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
HINT = '**Mouse over to the left of this guide to see the Table of Contents menu.**'
blocks = json.loads(BL.read_text(encoding='utf-8'))
assert MD.read_text(encoding='utf-8') == '\n\n'.join(b['md'] for b in blocks) + '\n'
ids = [b['id'] for b in blocks]
if 'B0-TOC' in ids:
    print('already applied'); sys.exit(0)
assert ids[0] == 'B0' and 'Quick Triage Web-App' in blocks[0]['md'] and blocks[1]['kind'] == 'hr'
blocks.insert(1, {'id': 'B0-TOC', 'kind': 'p', 'md': HINT, 'text': None})
if '--check' in sys.argv:
    print('ok'); sys.exit(0)
MD.write_text('\n\n'.join(b['md'] for b in blocks) + '\n', encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: his ToC hint under the web-app link')
