#!/usr/bin/env python3
"""inventory.py - the Substack system lane's inventory of Joel's posts and the links between them.

Joel, 2026-11-20 22:40 UTC: "i'm also wondering if we should create or adopt some system for my whole substack so we can
ensure we keep track of stuff like this. like if i have a vid on systema breathing, anytime i mention it in any article you
already know to link that one, or if any article mentions another, it links that". The design is
docs/proposals/2026-11-20-substack-system-HANDOFF.md; this is its first step: every post, every short address on
u-dont-exist.com and where it opens, which posts link which, and the links that open nothing.

The data comes from the publication itself (read in a signed-in browser, since Substack refuses this workspace and
GitHub's servers): a posts table, the short addresses resolved, and the links between posts. This script only builds
the pages from it, so every number on them is computed here, not typed:

    python3 tools/substack/inventory.py build --dir work/substack-system-20261202 --date 20261202
    python3 tools/substack/inventory.py check --dir work/substack-system-20261202 --date 20261202

`build` writes INVENTORY.md and LINK-FINDINGS.md in the folder; `check` exits 1 when the data disagree with each
other (a short address or a link naming a post that isn't in the posts table) or when the pages are out of date.
"""
import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

PUB = 'https://ibogaqueen.substack.com'

# Registered articles (articles/INDEX.json) and the post each one is, matched by title on 2026-12-02.
REGISTERED = {
    197034035: 'romance',
    201523223: 'somatic-therapies',
    189761959: 'inner-child-therapy',
    202810155: 'inner-signal',
    209400477: 'nibbana',
    198340475: 'intentional-communities',
    181671197: 'neuro-de-armoring',
    170920118: 'bad-trips',
    176569317: 'healing-the-gut',
}


def load(folder, date):
    data = Path(folder) / 'data'
    posts = []
    with open(data / ('posts-%s.tsv' % date), encoding='utf-8') as f:
        head = f.readline().rstrip('\n').split('\t')
        for line in f:
            if not line.strip():
                continue
            row = dict(zip(head, line.rstrip('\n').split('\t')))
            row['id'] = int(row['id'])
            row['words'] = int(row['words'] or 0)
            posts.append(row)
    short = json.loads((data / ('short-addresses-%s.json' % date)).read_text(encoding='utf-8'))
    links = {}
    for line in (data / ('cross-links-%s.txt' % date)).read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        src, _, rest = line.partition(':')
        links[int(src)] = [int(x) for x in rest.replace(' ', '').split(',') if x]
    return posts, short, links


def problems(posts, short, links):
    ids = {p['id'] for p in posts}
    out = []
    if len(ids) != len(posts):
        out.append('a post id appears twice in the posts table')
    for name, a in short['addresses'].items():
        if 'post' in a and a['post'] not in ids:
            out.append('short address %s opens post %s, which is not in the posts table' % (name, a['post']))
        if not a.get('dead') and 'post' not in a and 'url' not in a:
            out.append('short address %s has neither a post, a url nor dead' % name)
    for name, where in short.get('dead_in_posts', {}).items():
        if not short['addresses'].get(name, {}).get('dead'):
            out.append('dead_in_posts names %s, which is not marked dead' % name)
        out += ['dead address %s is listed in post %s, not in the posts table' % (name, p) for p in where if p not in ids]
    for src, targets in links.items():
        if src not in ids:
            out.append('the links list has post %s, which is not in the posts table' % src)
        out += ['post %s links %s, which is not in the posts table' % (src, t) for t in targets if t not in ids]
    return out


def _post_link(p):
    return '[%s](%s/p/%s)' % (p['title'].replace('|', '\\|').replace('[', '(').replace(']', ')'), PUB, p['slug'])


def _short_link(name, addresses=None):
    http = bool((addresses or {}).get(name, {}).get('http_only'))
    return '[%s](%s://%s.u-dont-exist.com)' % (name, 'http' if http else 'https', name)


def pages(posts, short, links, date):
    by_id = {p['id']: p for p in posts}
    shorts_of = defaultdict(list)
    for name, a in sorted(short['addresses'].items()):
        if 'post' in a:
            shorts_of[a['post']].append(name)
    linked_from = defaultdict(set)
    for src, targets in links.items():
        for t in targets:
            linked_from[t].add(src)
    stamp = '%s-%s-%s' % (date[:4], date[4:6], date[6:])
    addresses = short['addresses']
    dead = sorted(n for n, a in addresses.items() if a.get('dead'))

    inv = ['# Every post on ibogaqueen.substack.com (%s)' % stamp, '',
           'Made by [tools/substack/inventory.py](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/tools/substack/inventory.py) '
           'from the posts as Substack served them on %s. To change this page, change the data beside it and build '
           'it again. The links that open nothing are on [the link findings page](LINK-FINDINGS.md).' % stamp, '',
           '%d posts (%d long posts of 3,000 words or more, %d podcast or video posts, %d for paid subscribers only); '
           '%d short addresses on u-dont-exist.com, of which %d open one of these posts, %d open something else, '
           'and %d open nothing.' % (
               len(posts), sum(p['words'] >= 3000 for p in posts), sum(p['type'] == 'podcast' for p in posts),
               sum(p['audience'] == 'only_paid' for p in posts), len(addresses),
               sum('post' in a for a in addresses.values()),
               sum('url' in a for a in addresses.values()), len(dead)), '',
           '"Linked from" counts his other posts that link this one; "links to" counts his posts this one links. A '
           'registered article is one this repository keeps the master of.', '',
           '| Date | Post | Short address | Section | Paid | Words | Linked from | Links to | Registered |',
           '|---|---|---|---|---|---|---|---|---|']
    for p in sorted(posts, key=lambda p: (p['date'], p['id']), reverse=True):
        inv.append('| %s | %s | %s | %s | %s | %s | %d | %d | %s |' % (
            p['date'], _post_link(p) + (' (%s)' % p['type'] if p['type'] == 'podcast' else ''),
            ', '.join(_short_link(n, addresses) for n in shorts_of.get(p['id'], [])),
            p['section'], 'yes' if p['audience'] == 'only_paid' else '', '{:,}'.format(p['words']),
            len(linked_from.get(p['id'], ())), len(set(links.get(p['id'], ()))), REGISTERED.get(p['id'], '')))
    other = sorted((n, a) for n, a in addresses.items() if 'url' in a)
    inv += ['', '## Short addresses that open something other than a post', '',
            '| Address | Opens | What it is | Posts that link it |', '|---|---|---|---|']
    inv += ['| %s | %s | %s | %d |' % (_short_link(n, addresses), a['url'], a.get('kind', ''), a['posts']) for n, a in other]
    inv.append('')

    f = ['# Links in his posts that open nothing, or not where they should (%s)' % stamp, '',
         'Made by [tools/substack/inventory.py](https://github.com/u-dont-existDOTcom/joel-articles/blob/main/tools/substack/inventory.py) '
         'from the posts as Substack served them on %s, with every short address opened in his browser. What to do '
         'about each is asked on [the questions page](OWNER-QUESTIONS.md).' % stamp, '']
    if short.get('fixed'):
        f += ['**Fixed %s.** %s The details: [%s](%s).' % (short['fixed']['date'], short['fixed']['how'], short['fixed']['log'], short['fixed']['log']), '']
    dead_posts = short.get('dead_in_posts', {})
    n_links = sum(len(v) for v in dead_posts.values())
    touched = {p for v in dead_posts.values() for p in v}
    f += ['## Short addresses with no DNS record (%d addresses, in %d posts)' % (len(dead), len(touched)), '',
          'Each of these names has no record at his DNS host (%s), so a reader who clicks it gets an error page. '
          'Adding the missing name as a redirect there mends every post that links it at once, with no edit to any '
          'post.' % short.get('dns', 'his DNS host'), '',
          '| Address | Link text in the post | Posts that link it |', '|---|---|---|']
    for n in dead:
        a = addresses[n]
        f.append('| %s | %s | %s |' % (
            n + '.u-dont-exist.com', ' / '.join('"%s"' % t for t in a.get('texts', [])),
            '; '.join(_post_link(by_id[p]) for p in dead_posts.get(n, []) if p in by_id)))
    for url, d in short.get('dead_substack_links', {}).items():
        f += ['', '## A post that no longer exists, linked from %d posts' % len(d['in_posts']), '',
              '`%s`: %s. Linked from: %s.' % (url, d['status'], '; '.join(_post_link(by_id[p]) for p in d['in_posts'] if p in by_id))]
    twos = {pid: names for pid, names in shorts_of.items() if len(names) > 1}
    f += ['', '## One post, two short addresses (%d posts)' % len(twos), '',
          'Both work. The registry needs one of them as the link a new mention gets; the other stays working for '
          'the posts that already use it.', '', '| Post | Addresses (posts that use each) |', '|---|---|']
    for pid, names in sorted(twos.items()):
        f.append('| %s | %s |' % (_post_link(by_id[pid]), ', '.join('%s (%d)' % (_short_link(n, addresses), addresses[n]['posts']) for n in names)))
    httponly = sorted(n for n, a in addresses.items() if a.get('http_only'))
    fragile = sorted(n for n, a in addresses.items() if 'sslip.io' in a.get('url', ''))
    f += ['', '## Smaller things', '']
    if httponly:
        f.append('- %s answer only over http (his DNS host forwards them without a certificate). The posts link them '
                 'as http, so they work; a browser that insists on https shows an error.' % ', '.join(_short_link(n, addresses) for n in httponly))
    if fragile:
        f.append('- %s opens a page on his VPS at a temporary name (%s) that changes if the VPS address changes.' % (
            ', '.join(_short_link(n, addresses) for n in fragile), ', '.join(addresses[n]['url'] for n in fragile)))
    f.append('')
    return '\n'.join(inv), '\n'.join(f)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('command', choices=['build', 'check'])
    ap.add_argument('--dir', required=True)
    ap.add_argument('--date', required=True, help='the date stamp of the data files, e.g. 20261202')
    a = ap.parse_args(argv)
    posts, short, links = load(a.dir, a.date)
    bad = problems(posts, short, links)
    inv, findings = pages(posts, short, links, a.date)
    folder = Path(a.dir)
    if a.command == 'build':
        if bad:
            print('\n'.join(bad), file=sys.stderr)
            return 1
        (folder / 'INVENTORY.md').write_text(inv, encoding='utf-8')
        (folder / 'LINK-FINDINGS.md').write_text(findings, encoding='utf-8')
        print('wrote INVENTORY.md (%d posts) and LINK-FINDINGS.md' % len(posts))
        return 0
    for name, text in (('INVENTORY.md', inv), ('LINK-FINDINGS.md', findings)):
        path = folder / name
        if not path.exists() or path.read_text(encoding='utf-8') != text:
            bad.append('%s is out of date: run build' % path)
    print('\n'.join(bad) if bad else 'inventory data and pages agree (%d posts)' % len(posts))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
