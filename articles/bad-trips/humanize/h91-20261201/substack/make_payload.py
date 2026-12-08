#!/usr/bin/env python3
"""The bad trips guide as it stands (GUIDE-SO-FAR.md), as the paste for temporary Substack drafts, for the free whole-article
check through Joel's Pangram extension (R-free-route-for-big-checks; Joel, 2026-12-08 21:27 local: "yeah we can do a whole
article check for free taht should be cheaper...").

Adapted from the neuro de-armoring lane's humanize/fix-20261106/substack/make_payload.py (copied, not changed there), with
lists and quotes kept as lists and quotes, since this guide has them. Pictures, video embeds and rules ("---") go: the
check reads text. Links, bold and italics become their plain text (ptext.plain). Quote marks are curled as Substack's
editor curls them on paste (that lane's curl()). A part holds at most LIMIT characters (the extension reads 99,999, and the page adds its title and byline) of text and parts split before an
h1, so each part is whole sections.
Writes PAYLOAD-<P>.html, TEXT-<P>.txt (every block's text, which the paste's word check hashes) and PAYLOADS.json.

  python3 make_payload.py                          the guide as it stands: draft A
  python3 make_payload.py --swaps SWAPS-B.json B   the guide with tries in place (block id -> new Markdown, or null to
                                                   leave the block out): one part, draft B, PAYLOAD-B.html and TEXT-B.txt,
                                                   added to PAYLOADS.json beside A (turn 120: the page in the app's browser
                                                   had signed out, so the tries went to his free check in place)"""
import hashlib
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / 'articles' / 'intentional-communities' / 'candidate' / 'fix-20261014'))  # ptext, as paragraphs_alone.py
from ptext import plain  # noqa: E402

SRC = ROOT / 'articles/bad-trips/GUIDE-SO-FAR-blocks.json'
MD = ROOT / 'articles/bad-trips/GUIDE-SO-FAR.md'
TITLE = 'Bad trips guide, draft %s (temp, delete after)'
LIMIT = 99000
OPENERS = set('([{—–-/')
SKIP = {'hr', 'image', 'youtube'}


def curl(s):
    out = []
    for i, c in enumerate(s):
        prev = s[i - 1] if i else ' '
        nxt = s[i + 1] if i + 1 < len(s) else ' '
        if c == '"':
            out.append('“' if prev.isspace() or prev in OPENERS else '”')
        elif c == "'":
            out.append('‘' if (prev.isspace() or prev in OPENERS or prev in '"“') and nxt.isalnum() else '’')
        else:
            out.append(c)
    return ''.join(out)


def items(md, ordered):
    pat = r'^\d+\.\s+' if ordered else r'^[-*]\s+'
    out, cur = [], None
    for line in md.split('\n'):
        if re.match(pat, line):
            cur = re.sub(pat, '', line)
            out.append(cur)
        elif out:
            out[-1] += ' ' + line.strip()
    return [curl(plain(x)) for x in out]


def convert(b):
    """(html, [text lines]) for one block, or None for a block the check doesn't read."""
    k, md = b['kind'], b['md'].strip()
    if k in SKIP:
        return None
    esc = lambda t: html.escape(t, quote=False)
    if k in ('h1', 'h2', 'h3', 'h4'):
        t = curl(plain(md.lstrip('#').strip()))
        return '<%s>%s</%s>' % (k, esc(t), k), [t]
    if k in ('ul', 'ol'):
        xs = items(md, k == 'ol')
        return '<%s>%s</%s>' % (k, ''.join('<li><p>%s</p></li>' % esc(x) for x in xs), k), xs
    if k == 'blockquote':
        lines = [re.sub(r'^>\s?', '', x) for x in md.split('\n')]
        paras = [p for p in re.split(r'\n\s*\n', '\n'.join(lines)) if p.strip()]
        ts = [curl(plain(p.replace('\n', ' '))) if '\n' not in p.strip() or len(p.split('\n')) < 3 else
              curl(plain(p)) for p in paras]
        return '<blockquote>%s</blockquote>' % ''.join('<p>%s</p>' % esc(t).replace('\n', '<br>') for t in ts), ts
    t = curl(plain(md))
    return '<p>%s</p>' % esc(t), [t]


def main():
    blocks = json.loads(SRC.read_text(encoding='utf-8'))
    letter, swaps = None, {}
    if len(sys.argv) == 4 and sys.argv[1] == '--swaps':
        swaps, letter = json.loads((HERE / sys.argv[2]).read_text(encoding='utf-8')), sys.argv[3]
        ids = {b['id'] for b in blocks}
        assert set(swaps) <= ids, set(swaps) - ids
        blocks = [dict(b, md=swaps[b['id']], kind=b['kind'] if re.match(r'(- |\d+\. |#)', swaps[b['id']]) else 'p')
                  if b['id'] in swaps else b for b in blocks if not (b['id'] in swaps and swaps[b['id']] is None)]
        # a list block swapped for a paragraph becomes a paragraph (turn 120: the three lists came out empty)
    parts, cur, size = [], [], 0
    for b in blocks:
        c = convert(b)
        if c is None:
            continue
        n = sum(len(t) + 2 for t in c[1])
        if b['kind'] == 'h1' and cur and size + n > LIMIT:
            parts.append(cur)
            cur, size = [], 0
        cur.append(c)
        size += n
    parts.append(cur)
    out = []
    if letter:
        assert len(parts) == 1, 'a variant must fit one draft'
    for i, seq in enumerate(parts):
        P = letter or 'ABCDEF'[i]
        text = '\n\n'.join(t for _, ts in seq for t in ts) + '\n'
        body = ''.join(h for h, _ in seq)
        (HERE / ('PAYLOAD-%s.html' % P)).write_text(body, encoding='utf-8')
        (HERE / ('TEXT-%s.txt' % P)).write_text(text, encoding='utf-8')
        words = ' '.join(text.translate(str.maketrans({'‘': "'", '’': "'", '“': '"', '”': '"'})).split())
        out.append({'part': P, 'title': TITLE % P, 'payload': 'PAYLOAD-%s.html' % P, 'text': 'TEXT-%s.txt' % P,
                    'chars': len(text), 'words': len(text.split()), 'blocks': len(seq),
                    'payload_sha256': hashlib.sha256(body.encode('utf-8')).hexdigest(),
                    'words_sha256': hashlib.sha256(words.encode('utf-8')).hexdigest()})
    old = json.loads((HERE / 'PAYLOADS.json').read_text(encoding='utf-8')) if letter and (HERE / 'PAYLOADS.json').exists() else {}
    if letter:
        out[0]['swaps'] = sys.argv[2]
        out = [p for p in old.get('parts', []) if p['part'] != letter] + out
    (HERE / 'PAYLOADS.json').write_text(json.dumps({'source': str(MD.relative_to(ROOT)),
                                                    'source_sha256': hashlib.sha256(MD.read_bytes()).hexdigest(),
                                                    'parts': out}, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for p in out:
        print(json.dumps({k: v for k, v in p.items() if 'sha' not in k}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
