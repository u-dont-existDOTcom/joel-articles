#!/usr/bin/env python3
"""apply_x1209k_toc.py - the contents hint at the top of the article (rule R-toc-hint), before the post update.

The bad trips lane's rule of 2026-12-09 (his words, 15:58 local: "we should add that to any long article bc people don't
generally know about that on substack, it's hard to see unless youmouse over"): a long post has a bold line at the top
telling readers to mouse over to the left for the Table of Contents menu, in his words from the bad trips guide with
"article" for "guide". This post has 25 headings and no link at its top, so the line is its first block; the article's
source file gets it too, so a whole-post update keeps it. c107a9cd -> the new SHA-256 printed.
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[5]
MD = ROOT / 'articles/neuro-de-armoring/humanize/HUMANIZED-SO-FAR.md'
HINT = '**Mouse over to the left of this article to see the Table of Contents menu.**'
BEFORE = 'c107a9cd408405e992c3bd4131ed05705bdda57c2b64233480aa68318aee757c'
t = MD.read_text(encoding='utf-8')
if t.startswith(HINT):
    print('already applied', hashlib.sha256(t.encode('utf-8')).hexdigest()); sys.exit(0)
assert hashlib.sha256(t.encode('utf-8')).hexdigest() == BEFORE, 'the article is not c107a9cd'
assert t.startswith('[image 1](')
MD.write_text(HINT + '\n\n' + t, encoding='utf-8')
print('applied', hashlib.sha256(MD.read_bytes()).hexdigest())
