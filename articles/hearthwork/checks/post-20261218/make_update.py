#!/usr/bin/env python3
"""make_update.py: UPDATE-PLAN.json, what the Hearthwork post's editor must hold once the finished article goes in.

Joel, 2026-12-18 02:11 UTC, after his third whole-article check read Human Written in every window: "its fixed now ...
you can post." Post 195715173 ("Hearthwork: An Integrated Peer-Counseling Path to Healthy Community").

Built the way the neuro de-armoring lane's x1209k/make_update.py built its update: one transaction in the post's editor
(update.js), never a paste. The editor's document becomes the article (HUMANIZED-SO-FAR.md), block for block, in order:
- each heading and paragraph is the article's, its links, bold and italics as the Markdown has them, its quote marks
  curled as the temporary draft showed them (make_payload.py's curl()), and its "<br>" a space, as the draft he checked
  read it;
- a "> " block is a blockquote; the "- " lines are one bulleted list, as the post has its manuals list now;
- the post's own native blocks are carried over where the article has them: the two pictures ("<!-- IMAGE ... -->", by
  file name, each with its new file once R-section-pictures' edit is in, UPLOADED.json), the three pull quotes (by their
  text, which is the article's word for word), the Substack note ("<!-- EMBED Substack note ... -->", by its id), and
  the Share button, which stays right after the opening quote, where the post has it;
- the dividers ("---") are the article's.
The title has no date, and stays. The plan holds the editor document it was made from (node count and the SHA-256 of its
JSON), which update.js checks before anything changes, and each block's text, which the built document must match; the
reader's text (paragraphs, quotes, pull quotes and list items, in order) must equal the text his third check read.

  python3 articles/hearthwork/checks/post-20261218/make_update.py
"""
import hashlib
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE.parent / 'whole-20261217'))
from make_payload import curl  # noqa: E402

SRC = ROOT / 'articles/hearthwork/HUMANIZED-SO-FAR.md'
CHECKED = HERE.parent / 'whole-20261217' / 'DRAFT-TEXT-20261218b.txt'   # the text his third check read (SHA-256 2d9c9d97...)
UPLOADED = HERE / 'UPLOADED.json'
POST = 195715173
BASE = {'nodes': 139, 'doc_json_sha256': 'a4acf89deabc6bf791cec76520bd134b0fb70b28a5d8fb09c3eab837f405d95e',
        'read': '2026-12-18 02:3x UTC, the post\'s editor in the desktop app\'s browser pane'}
TITLE = 'Hearthwork: An Integrated Peer-Counseling Path to Healthy Community'
NOTE_ID = 235637762
LINK = re.compile(r'\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)')


def inline(s, urls):
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]+)\]\(\x00(\d+)\x00\)',
               lambda m: '<a href="%s">%s</a>' % (html.escape(urls[int(m.group(2))], quote=True), m.group(1)), s)
    s = re.sub(r'\*\*\*(.+?)\*\*\*', r'<strong><em>\1</em></strong>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![*\w])\*([^*\n]+)\*(?!\*)', r'<em>\1</em>', s)
    return s


def plain_of(h):
    return html.unescape(re.sub(r'<[^>]+>', '', h))


def prep(text):
    """Links out as placeholders, the text curled as the draft showed it, '<br>' a space."""
    text = re.sub(r'\s+', ' ', text.replace('<br>', ' ')).strip()
    urls = []

    def keep(m):
        urls.append(m.group(2))
        return '[%s](\x00%d\x00)' % (m.group(1), len(urls) - 1)
    prot = LINK.sub(keep, text)
    assert '](' not in prot.replace('](\x00', ''), ('a link the pattern missed', text[:80])
    return curl(prot), urls


def main():
    raw = SRC.read_bytes()
    md = raw.decode('utf-8')
    swaps = json.loads(UPLOADED.read_text(encoding='utf-8'))['replaced'] if UPLOADED.exists() else {}
    chunks = [c.strip() for c in re.split(r'\n\s*\n', md) if c.strip()]
    items, expect, reader = [], [], []
    pending_list = []

    def flush_list():
        if not pending_list:
            return
        lis = []
        for t in pending_list:
            c, urls = prep(t)
            lis.append('<li><p>%s</p></li>' % inline(c, urls))
            reader.append(plain_of(inline(c, urls)))
        h = '<ul>%s</ul>' % ''.join(lis)
        items.append({'k': 'html', 'html': h, 'n': 1})
        expect.append(['bulletList', plain_of(h)])
        pending_list.clear()

    after_opening_quote = False
    for c in chunks:
        lines = c.split('\n')
        # the block id lines and notes
        while lines and re.match(r'^<!-- B\w+ -->$', lines[0]):
            lines = lines[1:]
        if not lines:
            continue
        b = '\n'.join(lines).strip()
        m = re.match(r'^<!-- IMAGE (\S+) -->$', b)
        if m:
            flush_list()
            name = m.group(1).split('/images/')[1]
            fid = name.split('_')[0]
            it = {'k': 'native', 'type': 'captionedImage', 'file': fid}
            if name in swaps:
                v = swaps[name]
                it['swap'] = {'src': v['new_url'], 'width': v['width'], 'height': v['height'], 'bytes': v['bytes'], 'type': v['type']}
            items.append(it)
            expect.append(['captionedImage', ''])
            continue
        if b.startswith('<!-- EMBED Substack note'):
            flush_list()
            items.append({'k': 'native', 'type': 'comment', 'commentId': NOTE_ID})
            expect.append(['comment', ''])
            continue
        assert not b.startswith('<!--'), ('a note this plan does not know', b[:80])
        if b == '---':
            flush_list()
            items.append({'k': 'hr'})
            expect.append(['horizontalRule', ''])
            continue
        if b.startswith('- '):
            pending_list.append(b[2:])
            continue
        flush_list()
        if b.startswith('> PULLQUOTE: '):
            t = re.sub(r'\*+', '', b[len('> PULLQUOTE: '):]).strip()
            items.append({'k': 'native', 'type': 'pullquote', 'text': curl(t)})
            expect.append(['pullquote', curl(t)])
            reader.append(curl(t))
            continue
        if b.startswith('#'):
            hashes, text = b.split(' ', 1)
            cc, urls = prep(text)
            h = '<h%d>%s</h%d>' % (len(hashes), inline(cc, urls), len(hashes))
            items.append({'k': 'html', 'html': h, 'n': 1})
            expect.append(['heading', plain_of(h)])
            continue
        if b.startswith('> '):
            cc, urls = prep(b[2:])
            h = '<blockquote><p>%s</p></blockquote>' % inline(cc, urls)
            items.append({'k': 'html', 'html': h, 'n': 1})
            expect.append(['blockquote', plain_of(h)])
            reader.append(plain_of(h))
            if not after_opening_quote:
                # the post's Share button stays right after its opening quote
                items.append({'k': 'native', 'type': 'button', 'text': 'Share'})
                expect.append(['button', ''])
                after_opening_quote = True
            continue
        cc, urls = prep(b)
        h = '<p>%s</p>' % inline(cc, urls)
        items.append({'k': 'html', 'html': h, 'n': 1})
        expect.append(['paragraph', plain_of(h)])
        reader.append(plain_of(h))
    flush_list()
    # the article's first heading is the post's body title, which the temporary draft left out (it had its own title)
    checked = CHECKED.read_text(encoding='utf-8').split('\n')
    assert len(reader) == len(checked), (len(reader), len(checked))
    diff = [(i, a[:70], b[:70]) for i, (a, b) in enumerate(zip(reader, checked)) if a != b]
    assert not diff, diff[:5]
    plan = {'post': POST, 'source': {'path': str(SRC.relative_to(ROOT)), 'sha256': hashlib.sha256(raw).hexdigest()},
            'base': BASE, 'title': {'from': TITLE, 'to': TITLE}, 'items': items, 'expect': expect,
            'counts': {'blocks': len(items), 'reader_lines': len(reader),
                       'headings': sum(1 for k, _ in expect if k == 'heading'),
                       'pictures': sum(1 for i in items if i.get('type') == 'captionedImage'),
                       'swapped_pictures': sum(1 for i in items if i.get('swap')),
                       'pullquotes': sum(1 for i in items if i.get('type') == 'pullquote'),
                       'dividers': sum(1 for i in items if i['k'] == 'hr'),
                       'links': sum(i.get('html', '').count('<a href=') for i in items), 'bold_labels': 0}}
    out = HERE / 'UPDATE-PLAN.json'
    out.write_text(json.dumps(plan, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(json.dumps(plan['counts']), hashlib.sha256(out.read_bytes()).hexdigest())


if __name__ == '__main__':
    main()
