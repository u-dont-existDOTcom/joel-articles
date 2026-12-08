#!/usr/bin/env python3
"""sync_section_links.py - the guide's heading catalog and triage router kept in step with the guide, every turn.

  python3 articles/bad-trips/tools/sync_section_links.py           (from the repo root; writes what is out of step)
  python3 articles/bad-trips/tools/sync_section_links.py --check   (writes nothing; exit 1 if anything is out of step)

Why (lesson bad-trips-2026-12-07q). Joel, 2026-11-20 21:49 UTC: "every time a heading changes, we have to fix the anchor
links. make sure that's part of the protocol in joel-articles. so the anchor links should all be catalogued so this is
automatic and easy". On 2026-12-07 his heading "Alone at 3 in the morning" replaced "Alone at 3 a.m." and nothing
followed it: SECTION-LINKS.json, last brought in step on 2026-11-27, still held the old heading, lacked two headings
("CBD Isolate: Simplest", "Systema Breathing") and 23 of the guide's links, and TRIAGE-ROUTER.md's row still pointed at the old anchor.
Each turn had run `section_links.py check` (the slugs of the guide's headings) and never
`section_links.py links CATALOG --article GUIDE`, which compares the two. This does the comparing and the fixing:

  1. SECTION-LINKS.json: its headings are the guide's headings (words and anchor, an entry's other fields kept while its
     words stay), and its links are the guide's same-post links (block, words, href, the section they sit in).
  2. Every same-post link in the guide lands on a heading (exit 1 if one doesn't: that is a link to fix in the guide).
  3. TRIAGE-ROUTER.md and TRIAGE-ROUTER.csv: each row's link carries its heading's current anchor, "#§slug" in the table
     to paste into the post (it had "#slug", which scrolls nowhere: each heading on the page has id "§slug", lesson
     toc-2026-11-25c) and the /i/ form in the other table and the CSV. A row whose section got new words is listed in
     RENAMED below, old words to new; a row naming no heading of the guide is an error.
"""
import json
import pathlib
import re
import sys

ART = pathlib.Path(__file__).resolve().parents[1]
REPO = ART.parents[1]
sys.path.insert(0, str(REPO / 'tools' / 'humanization'))
import section_links as SL  # noqa: E402

# A heading's old words -> its words now, for the router's rows (the catalog follows the guide by itself).
RENAMED = {
    'Alone at 3 a.m.': 'Alone at 3 in the Morning',   # his version of the section, 2026-12-07 22:31 local (round 68)
    'Helping? Anchor, Not Guru': 'Anchoring, Not Guruing',          # his heading of round 70, shortened by his answer on round 71
    'Help by Anchoring, Not Guruing': 'Anchoring, Not Guruing',     # (a) on card HEAD-FIT, 2026-12-08 12:57 local
}
LINK = re.compile(r'\[([^\]]+)\]\((#§[^)\s]+)\)')


def heading_words(md):
    return re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', md.lstrip('#').strip()).replace('*', '')


def main():
    check = '--check' in sys.argv
    blocks = json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))
    cpath = ART / 'SECTION-LINKS.json'
    cat = json.loads(cpath.read_text(encoding='utf-8'))
    said = []

    old = {h['text']: h for h in cat['headings']}
    heads, links, here = [], [], None
    for b in blocks:
        if re.fullmatch(r'h[1-4]', b['kind']):
            here = heading_words(b['md'])
            h = dict(old.get(here) or {})
            h.update({'level': int(b['kind'][1]), 'text': here, 'anchor': SL.slug(here)})
            heads.append(h)
            continue
        for t, href in LINK.findall(b['md']):
            links.append({'in': here, 'block': b['id'], 'text': t.replace('*', ''), 'href': href})
    was = [(h['level'], h['text'], h['anchor']) for h in cat['headings']]
    now = [(h['level'], h['text'], h['anchor']) for h in heads]
    for x in now:
        if x not in was:
            said.append('catalog: heading added: %s (#%s)' % (x[1], x[2]))
    for x in was:
        if x not in now:
            said.append('catalog: heading gone: %s (#%s)' % (x[1], x[2]))
    key = lambda ln: (ln.get('block'), ln['text'], ln['href'])  # noqa: E731
    have = {}
    for ln in cat['links']:
        have.setdefault(key(ln), []).append(ln)
    new_links = []
    for ln in links:
        kept = have.get(key(ln))
        if kept:
            k = kept.pop(0)
            k['in'] = ln['in']
            new_links.append(k)
        else:
            new_links.append(ln)
            said.append('catalog: link added: %s "%s" %s' % (ln['block'], ln['text'], ln['href']))
    for rest in have.values():
        for ln in rest:
            said.append('catalog: link gone from the guide: %s "%s" %s' % (ln.get('block'), ln['text'], ln['href']))
    anchors = {h['anchor'] for h in heads}
    dead = [ln for ln in new_links if SL.anchor_of(ln['href']) not in anchors]
    for ln in dead:
        print('NO HEADING for the link in %s: "%s" %s' % (ln['block'], ln['text'], ln['href']))
    dup = sorted({h['anchor'] for h in heads if [x['anchor'] for x in heads].count(h['anchor']) > 1})
    for a in dup:
        print('TWO HEADINGS share the anchor #%s' % a)

    by_text = {h['text']: h['anchor'] for h in heads}
    base, pid = cat['post']['base'], cat['post']['id']
    bad_rows, files = [], {}

    def fix(m, same_post):
        words = m.group(1)
        plain = words.replace('*', '')
        if plain not in by_text and plain.replace('""', '"') in by_text:   # the CSV doubles a quote mark inside a field
            plain = plain.replace('""', '"')
        if plain not in by_text and plain in RENAMED:
            plain = words = RENAMED[plain]
        if plain not in by_text:
            bad_rows.append(plain)
            return m.group(0)
        href = '#§' + by_text[plain] if same_post else '%s/i/%s/%s' % (base, pid, by_text[plain])
        return '[%s](%s)' % (words, href)

    row = re.compile(r'\[([^\]]+)\]\(((?:#§?|%s/i/%s/)[^)\s]*)\)' % (re.escape(base), re.escape(pid)))
    for name in ('TRIAGE-ROUTER.md', 'TRIAGE-ROUTER.csv'):
        p = ART / name
        out = []
        with open(p, encoding='utf-8', newline='') as f:   # newline='': the CSV's line ends stay as they are
            before = f.read()
        for line in before.split('\n'):
            if (name.endswith('.md') and line.startswith('|')) or (name.endswith('.csv') and '](' in line):
                line = row.sub(lambda m: fix(m, m.group(2).startswith('#')), line)
            out.append(line)
        text = '\n'.join(out)
        if text != before:
            files[p] = text
            said.append('router: %s brought in step with the headings' % name)
    for r in sorted(set(bad_rows)):
        print('ROUTER ROW names no heading of the guide: %s (add it to RENAMED, or fix the row)' % r)

    changed = bool(said)
    for s in said:
        print(s)
    if dead or dup or bad_rows:
        return 1
    if check:
        print('in step' if not changed else '%d thing(s) out of step: run without --check' % len(said))
        return 1 if changed else 0
    if changed:
        cat['headings'], cat['links'] = heads, new_links
        cat['source'] = ('articles/bad-trips/GUIDE-SO-FAR-blocks.json, by articles/bad-trips/tools/sync_section_links.py, '
                         'which runs every turn; anchors as Substack makes them (section_links.slug)')
        cpath.write_text(json.dumps(cat, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        for p, text in files.items():
            with open(p, 'w', encoding='utf-8', newline='') as f:
                f.write(text)
    print('%d headings, %d links in the catalog%s' % (len(heads), len(new_links), '' if changed else ' (nothing to change)'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
