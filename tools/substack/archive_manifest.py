#!/usr/bin/env python3
"""archive_manifest.py - list every picture and embed in each post of a Substack export, for the movable copy.

The Substack system lane (docs/proposals/2026-11-20-substack-system-HANDOFF.md): "The lane keeps a current copy of every
post with its images and embeds listed". Joel chose a private repository for the copy (2026-12-02):
u-dont-existDOTcom/substack-archive. Substack's export gives each post's body as HTML; its pictures stay on Substack's
servers (substackcdn.com) and its videos and posts from elsewhere are embeds, so this lists them, post by post, for a
move to a new Substack or his VPS.

    python3 -I tools/substack/archive_manifest.py POSTS_DIR POSTS_CSV OUT_DIR

writes OUT_DIR/MANIFEST.json and OUT_DIR/MANIFEST.md. Nothing from the export's subscriber list is read.
"""
import csv
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path


class Collect(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.images, self.embeds, self.links = [], [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'img' and a.get('src'):
            self.images.append(a['src'])
        elif tag == 'iframe' and a.get('src'):
            self.embeds.append(('iframe', a['src']))
        elif tag == 'a' and a.get('href'):
            self.links += 1
        attrs_json = a.get('data-attrs')
        if attrs_json:
            try:
                d = json.loads(attrs_json)
            except ValueError:
                return
            cls = a.get('class', '')
            if d.get('videoId'):
                self.embeds.append(('youtube', 'https://www.youtube.com/watch?v=' + d['videoId']))
            elif 'instagram' in cls and (d.get('instagram_id') or d.get('url')):
                self.embeds.append(('instagram', 'https://www.instagram.com/p/%s/' % d['instagram_id'] if d.get('instagram_id') else d['url']))
            elif 'embedded-post' in cls and d.get('id'):
                self.embeds.append(('substack post', str(d.get('url') or d['id'])))
            elif ('tweet' in cls or 'twitter' in cls) and d.get('url'):
                self.embeds.append(('x', d['url']))
            elif 'tiktok' in cls and d.get('url'):
                self.embeds.append(('tiktok', d['url']))
            elif ('comment' in cls or 'note' in cls) and (d.get('url') or d.get('id')):
                self.embeds.append(('note', str(d.get('url') or d.get('id'))))


def _original(src):
    """A substackcdn image address names the original file at its end (after the resizing options)."""
    m = re.search(r'(https?%3A%2F%2F[^/?#]+)$', src) or re.search(r'/(https?%3A%2F%2F.+)$', src)
    if m:
        from urllib.parse import unquote
        return unquote(m.group(1))
    return src


def manifest(posts_dir, posts_csv):
    rows = {r['post_id']: r for r in csv.DictReader(open(posts_csv, encoding='utf-8'))}
    out = []
    for path in sorted(Path(posts_dir).glob('*.html')):
        key = path.stem
        r = rows.get(key, {})
        c = Collect()
        c.feed(path.read_text(encoding='utf-8'))
        images = list(dict.fromkeys(_original(s) for s in c.images))
        embeds = list(dict.fromkeys(c.embeds))
        out.append({'post': key, 'title': r.get('title', ''), 'published': r.get('is_published') == 'true',
                    'date': (r.get('post_date') or '')[:10], 'audience': r.get('audience', ''),
                    'images': images, 'embeds': [list(e) for e in embeds], 'links': c.links})
    return out


def page(items):
    pub = [i for i in items if i['published']]
    lines = ['# What each post carries: pictures and embeds', '',
             'Made by tools/substack/archive_manifest.py (in u-dont-existDOTcom/joel-articles) from the export in this '
             'repository. The pictures live on Substack\'s servers and the embeds elsewhere; a move to a new Substack or '
             'his VPS takes this list.', '',
             '%d posts (%d published, %d drafts); %d pictures and %d embeds in all.' % (
                 len(items), len(pub), len(items) - len(pub), sum(len(i['images']) for i in items),
                 sum(len(i['embeds']) for i in items)), '',
             '| Post | Date | Published | Pictures | Embeds |', '|---|---|---|---|---|']
    for i in sorted(items, key=lambda i: i['date'], reverse=True):
        kinds = {}
        for k, _ in i['embeds']:
            kinds[k] = kinds.get(k, 0) + 1
        lines.append('| %s | %s | %s | %d | %s |' % (
            (i['title'] or i['post']).replace('|', '\\|'), i['date'], 'yes' if i['published'] else 'draft',
            len(i['images']), ', '.join('%d %s' % (n, k) for k, n in sorted(kinds.items()))))
    lines.append('')
    return '\n'.join(lines)


def main(argv=None):
    argv = argv or sys.argv[1:]
    if len(argv) != 3:
        print(__doc__)
        return 2
    items = manifest(argv[0], argv[1])
    out = Path(argv[2])
    (out / 'MANIFEST.json').write_text(json.dumps(items, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    (out / 'MANIFEST.md').write_text(page(items), encoding='utf-8')
    print('%d posts, %d pictures, %d embeds' % (len(items), sum(len(i['images']) for i in items), sum(len(i['embeds']) for i in items)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
