#!/usr/bin/env python3
"""named_tells.py - the AI tells my own forecasts named, and which of them are still in a text I am about to show him.

Lesson bad-trips-2026-12-08a. Round 69's card ANCHOR-TEACH told Joel "I can't find any more AI tells here; these are the
ones I fixed: ..." about a try whose own forecasts, entered minutes before, named three phrases of it as tells: "Just keep
in mind that one person can only handle so much" (a reminder any guide has), "a frightened or dead-certain mind tends to
just keep circling the same thought" (a general statement about minds) and "help me not make any big decisions until
tomorrow" (the post's own request). His version cut the first and replaced the other two. The rule was already there
(R-stuck-paragraph: "A paragraph with AI tells the editor can see is fixed, not shown to him"); nothing compared the ask
with the ledger. This does:

  python3 tools/humanization/named_tells.py LEDGER.jsonl --text FILE [--key KEY ...] [--sha SHA ...]

It gathers the tells of the ledger's forecasts with those keys or SHA-256s (with neither: of every forecast whose own text
shares a sentence with FILE), takes the quoted phrase of each ('...' or "...", the first one), and lists the phrases still
in FILE. Exit 1 if any is. A card that asks for his help then either fixes each one or names it as a tell I still see,
with what my fix of it read; it does not say it can't find more while one stands.

In a builder:  left(tells, text) -> [(tell, phrase)]   and   from_ledger(path, keys=(), shas=(), text=None) -> [tell]
"""
import argparse
import json
import pathlib
import re
import sys

QUOTED = re.compile(r"""(?:(?<![A-Za-z])'((?:[^']|(?<=[A-Za-z])'(?=[A-Za-z])){8,}?)'(?![A-Za-z])|"([^"]{8,}?)")""")


def norm(s):
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    s = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', s)          # a link is its words
    s = re.sub(r'[*_`>#]', '', s)                            # emphasis, quote and heading marks
    return re.sub(r'\s+', ' ', s).strip().lower()


def phrase(tell):
    """The words a tell quotes: its first '...' or "..." of eight characters or more (an apostrophe inside a word is not
    a quote mark). None when it quotes nothing, which makes it a description, not something to look for."""
    m = QUOTED.search(tell.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"'))
    return (m.group(1) or m.group(2)).strip() if m else None


def left(tells, text):
    """[(tell, phrase)] for each named tell whose quoted phrase is still in TEXT (markdown and spacing ignored; an
    ellipsis in the phrase matches any words between its halves)."""
    t = norm(text)
    out, seen = [], set()
    for tell in tells:
        ph = phrase(tell)
        if not ph or norm(ph) in seen:
            continue
        parts = [re.escape(x.strip()) for x in re.split(r'\s*(?:\.\.\.|…)\s*', norm(ph)) if x.strip()]
        if parts and re.search('.*?'.join(parts), t):
            out.append((tell, ph))
            seen.add(norm(ph))
    return out


def sentences(text):
    return {s for s in re.split(r'(?<=[.!?])\s+', norm(text)) if len(s.split()) >= 6}


def from_ledger(path, keys=(), shas=(), text=None):
    """The tells of the forecasts in a lane's ledger with these keys or SHA-256s (a prefix is enough); with neither, of
    every forecast whose own text shares a sentence of six words or more with TEXT."""
    want = sentences(text) if text is not None and not keys and not shas else None
    out = []
    for line in pathlib.Path(path).read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get('type') != 'prediction' or not r.get('tells'):
            continue
        hit = (r.get('key') in keys) or any((r.get('sha256') or '').startswith(s) for s in shas)
        if want is not None:
            hit = bool(want & sentences(r.get('text') or ''))
        if hit:
            out += [t for t in r['tells'] if t not in out]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('ledger')
    ap.add_argument('--text', required=True, help='the text about to be shown to him (a file)')
    ap.add_argument('--key', action='append', default=[])
    ap.add_argument('--sha', action='append', default=[])
    a = ap.parse_args(argv)
    text = pathlib.Path(a.text).read_text(encoding='utf-8')
    tells = from_ledger(a.ledger, a.key, a.sha, text)
    still = left(tells, text)
    for tell, ph in still:
        print('named as a tell and still in the text: %s' % tell)
    print('%d tell(s) named in the forecasts, %d still in the text' % (len(tells), len(still)))
    return 1 if still else 0


if __name__ == '__main__':
    sys.exit(main())
