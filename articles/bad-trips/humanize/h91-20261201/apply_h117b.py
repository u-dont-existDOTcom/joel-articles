#!/usr/bin/env python3
"""apply_h117b.py - two fixes of mine from his note of 2026-12-08 13:54 local, "pangram doesn't like super short sentences
like 2-3 words or so" (turn 117). Both are the post's wording, tested alone and in their sections before going in.

B282, What to Do and Say: the five quoted questions of one to four words ("Would less light help?" "Music or quiet?"
"Closer or farther away?" "Water?" (in small sips) "Need the bathroom?") are one sentence of indirect questions. After his
opening the two sections read Human, High 183 in one window (62c17224), where they read Medium 65, High 55, Medium 12,
Low 3, Medium 5, High 21, Medium 6 (1b028032). Joined by commas with their quotes kept they read AI 40% (b11dc9cf).

B386, Hand on Heart, Gratitude: "you're just giving the body one simple signal: love is here." is "since the hand on your
heart is already telling your body that love is here." The section reads Human, High 192 in one window (4c281232), and
after Dealing With Sorrow the line no longer reads AI Low (78c205bb; dee5f956 before).
--check prints what would change without writing.
"""
import json, pathlib, sys

ART = pathlib.Path('articles/bad-trips')
MD, BL = ART / 'GUIDE-SO-FAR.md', ART / 'GUIDE-SO-FAR-blocks.json'
Q_OLD = '- Ask simple questions: "Would less light help?" "Music or quiet?" "Closer or farther away?" "Water?" (in small sips) "Need the bathroom?"'
Q_NEW = ("- Ask simple questions, like whether less light would help, whether they'd rather have music or quiet, whether you "
         "should come closer or move farther away, and whether they need water (in small sips) or the bathroom.")
H_OLD = "There's no need to manufacture loving thoughts, you're just giving the body one simple signal: love is here."
H_NEW = "There's no need to manufacture loving thoughts, since the hand on your heart is already telling your body that love is here."
blocks = json.loads(BL.read_text(encoding='utf-8'))
assert MD.read_text(encoding='utf-8') == '\n\n'.join(b['md'] for b in blocks) + '\n'
by = {b['id']: b for b in blocks}
assert by['B282']['md'].count(Q_OLD) == 1 and by['B386']['md'].count(H_OLD) == 1
if '--check' in sys.argv:
    print('would apply: B282 the questions as one sentence; B386 the love-is-here line as one clause')
    sys.exit(0)
by['B282']['md'] = by['B282']['md'].replace(Q_OLD, Q_NEW)
by['B386']['md'] = by['B386']['md'].replace(H_OLD, H_NEW)
MD.write_text('\n\n'.join(b['md'] for b in blocks) + '\n', encoding='utf-8')
BL.write_text(json.dumps(blocks, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('applied: the questions as one sentence; the love-is-here line as one clause')
