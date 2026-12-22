#!/usr/bin/env python3
"""The two Hearthwork manuals as paste payloads for temporary Substack drafts, for the free whole check through Joel's
Pangram extension (R-free-route-for-big-checks). Built from checks/whole-20261217/make_payload.py (the article's), whose
notes hold: headings are <h1> to <h6>, every other line a <p>, links, bold and italics as plain text, quote marks curled
as Substack's editor curls them. Here each block's lines (list items, quote lines, card lines) become their own <p>, the
page furniture above the manual's first heading goes, and since the extension reads at most 99,999 characters a manual is
split at its h2 and h3 headings into parts of at most 95,000 characters.

  python3 articles/hearthwork/checks/whole-manuals/make_payloads.py

Writes PAYLOAD-<G|P><n>.html, TEXT-<G|P><n>.txt and PAYLOADS.json beside itself."""
import hashlib, html, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE.parent / 'whole-20261217'))
from make_payload import curl, plain  # noqa: E402

SOURCES = [('G', ROOT / 'articles/hearthwork/manuals/GROUPS-HUMANIZED.md', '# Hearthwork for Groups and Communities',
            'Hearthwork group manual, part %d (temp, delete after)'),
           ('P', ROOT / 'articles/hearthwork/checks/pairs/CANDIDATE.md', '# Hearthwork for Pairs',
            'Hearthwork pairs manual, part %d (temp, delete after)')]
LIMIT = 95000


def lines_of(md, first):
    md = md[md.index(first):] if first in md else md
    out = []
    for b in re.split(r'\n\s*\n', re.sub(r'<!--.*?-->', '', md, flags=re.S)):
        b = b.strip()
        if not b or b in ('---', '***'):
            continue
        if b.startswith('#'):
            t = re.sub(r'\[§\]\([^)]*\)', '', b.split('\n')[0])
            out.append(('h', len(t.split(' ')[0]), curl(plain(t.lstrip('#').strip()))))
            continue
        for ln in b.split('\n'):
            ln = re.sub(r'^\s*>\s?', '', ln)
            ln = re.sub(r'^\s*(?:[-*]|\d+\.)\s+', '', ln).rstrip('\\').strip()
            if not ln or re.match(r'^<a name=', ln):
                continue
            # Markdown's escaped brackets lose their backslashes: a published post reads \[ ... \] as math (2026-12-22)
            out.append(('p', 0, curl(plain(re.sub(r'\\([\[\]()*_#.])', r'\1', ln)))))
    return out


def html_of(b):
    k, lvl, t = b
    return ('<h%d>%s</h%d>' % (lvl, html.escape(t, quote=False), lvl)) if k == 'h' else '<p>%s</p>' % html.escape(t, quote=False)


def split(seq):
    parts, cur, size = [], [], 0
    for b in seq:
        n = len(b[2]) + 2
        if cur and size + n > LIMIT:
            # back up to the last h2 or h3 in this part, so a part starts at a heading
            cut = max((i for i, x in enumerate(cur) if x[0] == 'h' and x[1] <= 3 and i > 0), default=len(cur))
            parts.append(cur[:cut])
            cur, size = cur[cut:], sum(len(x[2]) + 2 for x in cur[cut:])
        cur.append(b)
        size += n
    parts.append(cur)
    return parts


def main():
    record = []
    for tag, src, first, title in SOURCES:
        seq = lines_of(src.read_text(encoding='utf-8'), first)
        for i, part in enumerate(split(seq), 1):
            text = '\n\n'.join(t for _, _, t in part) + '\n'
            body = ''.join(html_of(b) for b in part)
            name = '%s%d' % (tag, i)
            (HERE / ('PAYLOAD-%s.html' % name)).write_text(body, encoding='utf-8')
            (HERE / ('TEXT-%s.txt' % name)).write_text(text, encoding='utf-8')
            words = ' '.join(text.translate(str.maketrans({'‘': "'", '’': "'", '“': '"', '”': '"'})).split())
            record.append({'part': name, 'title': title % i, 'source': str(src.relative_to(ROOT)),
                           'source_sha256': hashlib.sha256(src.read_bytes()).hexdigest(), 'chars': len(text),
                           'words': len(text.split()), 'first': part[0][2][:60], 'last': part[-1][2][:60],
                           'payload_sha256': hashlib.sha256(body.encode()).hexdigest(),
                           'words_sha256': hashlib.sha256(words.encode()).hexdigest()})
            print(name, len(text), len(text.split()), part[0][2][:50])
    (HERE / 'PAYLOADS.json').write_text(json.dumps({'parts': record}, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
