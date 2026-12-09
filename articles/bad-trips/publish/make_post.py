#!/usr/bin/env python3
"""make_post.py: the bad trips guide as it stands, as HTML for its Substack post's editor (post 170920118).

Joel, 2026-12-09 14:07 local: "you can update the post and the web app". The post gets GUIDE-SO-FAR-blocks.json, block
for block, with the triage router's 15 rows right under his web-app link at the top (owner edit t87-datawrapper; the
rows from TRIAGE-ROUTER.md's same-post version). Substack has no tables, so each row is a list item: the situation, the
section's link, and whether to call medics now.

Pictures and videos are not rebuilt: each is the post's own node HTML from his editor (source/owner-editor-20261103.html),
found by its image file or video id, so the editor parses them as the same captionedImage and youtube2 nodes.
Links to "#§slug" stay as they are: inside the post that is the link Substack's headings answer to
(tools/humanization/section_links.py; lesson toc-2026-11-25c).

Writes POST-<stamp>.html (the editor's content) and POST-<stamp>-blocks.json (each block's kind and whitespace-free
text, with "<captionedImage:file>", "<youtube2:id>" and "<horizontalRule>" for the native ones), which the editor is
checked against before and after the change.

  python3 articles/bad-trips/publish/make_post.py STAMP     (from the repo root)
"""
import html
import json
import pathlib
import re
import sys

from bs4 import BeautifulSoup

ART = pathlib.Path('articles/bad-trips')
HERE = ART / 'publish'
STAMP = sys.argv[1]
NO_ROUTER = '--no-router' in sys.argv  # 2026-12-09 14:21: the router read AI 100% (b37b664e) after it went live; the post goes back to the guide alone
blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
src = BeautifulSoup((ART / 'source/owner-editor-20261103.html').read_text(encoding='utf-8'), 'html.parser')
IMG, VID = {}, {}
for c in src.find_all(class_='captioned-image-container'):
    im = c.find('img')
    a = json.loads(im.get('data-attrs') or '{}') if im else {}
    IMG[a.get('src', '').rsplit('/', 1)[-1]] = str(c)
# 2026-12-09 turn 132: six pictures replaced (publish/IMAGE-UPDATES-20261209.md); each new one's node is the old one's,
# with the file name and size swapped (the editor carries src, internalRedirect and the srcset by file name)
for old, v in json.loads((ART / 'publish/images-20261209/UPLOADED.json').read_text(encoding='utf-8'))['replaced'].items():
    h = IMG[old].replace(old, v['new_file'])
    IMG[v['new_file']] = re.sub(r'(&quot;bytes&quot;:|"bytes":)\d+', lambda m: m.group(1) + str(v['bytes']), h)
for c in src.find_all(class_='youtube-wrap'):
    VID[json.loads(c.get('data-attrs'))['videoId']] = str(c)


def inline(md):
    out, i = [], 0
    t = html.escape(md, quote=False)
    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: '<a href="%s">%s</a>' % (html.escape(m.group(2), quote=True), m.group(1)), t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', t)
    assert '**' not in t, md[:80]
    return t


def items(md, ordered):
    pat = r'^\d+\.\s+' if ordered else r'^[-*]\s+'
    out = []
    for line in md.split('\n'):
        if re.match(pat, line):
            out.append(re.sub(pat, '', line))
        else:
            out[-1] += ' ' + line.strip()
    return out


ROUTER = (ART / 'TRIAGE-ROUTER.md').read_text(encoding='utf-8')
part = ROUTER[ROUTER.index('## The version to paste into the post'):]
rows = re.findall(r'^\| (.+?) \| \[(.+?)\]\((#§.+?)\) \| (.+?) \|$', part, re.M)
assert len(rows) == 15, len(rows)
router_md = '\n'.join('- %s: [%s](%s)%s Medics now? %s.' % (w, t.rstrip(':'), a, '' if t.endswith('?') else '.', m)
                      for w, t, a, m in rows)  # the table's three columns; no "?." after a heading that asks

html_out, plan = [], []


def text_of(h):
    return re.sub(r'\s+', '', BeautifulSoup(h, 'html.parser').get_text())


def block(kind, md):
    if kind == 'p':
        h = '<p>%s</p>' % inline(md)
        plan.append(('p', text_of(h)))
    elif re.fullmatch(r'h[1-6]', kind):
        n = int(kind[1])
        h = '<h%d>%s</h%d>' % (n, inline(md.lstrip('#').strip()), n)
        plan.append((kind, text_of(h)))
    elif kind in ('ul', 'ol') and not re.match(r'^(\d+\.|[-*])\s', md):
        block('p', md)  # B327c: a paragraph after the list, kept with the list's kind by apply_h107.py
        return
    elif kind in ('ul', 'ol'):
        its = items(md, kind == 'ol')
        h = '<%s>%s</%s>' % (kind, ''.join('<li><p>%s</p></li>' % inline(x) for x in its), kind)
        for x in its:
            plan.append(('li', text_of('<p>%s</p>' % inline(x))))
    elif kind == 'blockquote':
        lines = [re.sub(r'^>\s?', '', l).rstrip() for l in md.split('\n')]
        while lines and not lines[-1]:
            lines.pop()
        inner = '<br>'.join(inline(l) for l in lines)  # one paragraph, lines broken as his poem was (<br>, a blank line between stanzas)
        h = '<blockquote><p>%s</p></blockquote>' % inner
        plan.append(('quote', text_of('<p>%s</p>' % inner)))
    elif kind == 'hr':
        h = '<hr>'
        plan.append(('hr', '<horizontalRule>'))
    elif kind == 'image':
        f = re.search(r'\((\S+?)\)', md).group(1).rsplit('/', 1)[-1]
        h = IMG[f]
        plan.append(('image', '<captionedImage:%s>' % f))
    elif kind == 'youtube':
        v = re.search(r'v=([\w-]+)', md).group(1)
        h = VID[v]
        plan.append(('youtube', '<youtube2:%s>' % v))
    else:
        raise SystemExit('kind %s' % kind)
    html_out.append(h)


for b in blocks:
    block(b['kind'], b['md'])
    if b['id'] == 'B0' and not NO_ROUTER:
        block('ul', router_md)
(HERE / ('POST-%s.html' % STAMP)).write_text('\n'.join(html_out) + '\n', encoding='utf-8')
(HERE / ('POST-%s-blocks.json' % STAMP)).write_text(json.dumps({'router_md': router_md, 'blocks': plan}, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')
print(len(plan), 'blocks;', sum(1 for k, _ in plan if k == 'image'), 'pictures,', sum(1 for k, _ in plan if k == 'youtube'), 'videos')
