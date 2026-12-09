#!/usr/bin/env python3
"""make_update.py: UPDATE-PLAN.json, what his post's editor must hold once the article goes in (round x1209j; round
x1209k adds the contents hint on top, rule R-toc-hint, and swaps three pictures for their new files, rule
R-section-pictures, UPLOADED.json; round x1209m, after his "yes to both" of 20:35 UTC: Strategy B with his keto
observation, apply_x1209m.py, and the keto table with his sentence in its Social Friction row, UPLOADED.json here).

Joel, 2026-12-09 17:13 UTC: "yes" to "Do you want me to update the live post? If yes, I'll first make a temporary
Substack draft and give you its preview link so you can check the whole article with your extension. Then I'll update
the post and its 'Last update' date." Post 181671197 ("Bottom-up Healing for Trauma & Addiction: ...").

The update is one transaction in the post's editor (update.js), never a paste, built the way the romance lane's r51 and
the inner child lane's t127 built theirs. The editor's document becomes the article (HUMANIZED-SO-FAR.md), block for
block, in its order:
- each heading and paragraph is the article's, its links, bold and italics as the Markdown has them, its quote marks
  curled as the temporary draft showed them (make_payload.py's curl(), so the post reads what his check read);
- a link to a section of this same post takes the same-post form "#§<slug>" (section_links.anchor(); lesson
  toc-2026-11-25c), and every one has to land on a heading of the article;
- the pictures are the post's own picture blocks, each where the article has its "[image N](...)" line (matched by the
  picture's file name), and the video is the post's own YouTube block, where the article has the editor's placeholder
  line for it ("Double click to interact with video");
- the eight dividers stay before the headings they come before in the post now (HR_BEFORE);
- a paragraph that starts with a label the post shows in bold (LIVE-LEADS-20261209.json, read from the editor) keeps
  that label bold; the two week labels of Part 5 the article renamed keep their bold too (BOLD_WHOLE);
- his line break in the dynorphin paragraph is a space, as the temporary draft he checked showed it.
The post's lists become the article's paragraphs, as the article has them (the humanized text took the lists apart; his
words of 2026-12-07: the AI tell is "a condensed instruction manual and has lots of lists").
The title's date "(Sept 10, 2026)" becomes the update's (his rule R-update-date), and so does the social title's.

The plan holds the editor document it was made from (its node count and the SHA-256 of its JSON), which update.js
checks before anything changes, and each block's text, which the built document must match.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209j/live/make_update.py
"""
import hashlib
import html
import json
import pathlib
import re
import sys
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
sys.path.insert(0, str(HERE.parent / 'x1209j' / 'substack'))
import section_links as sl  # noqa: E402
from make_payload import curl  # noqa: E402

SRC = ROOT / 'articles/neuro-de-armoring/humanize/HUMANIZED-SO-FAR.md'
# round x1209m: 18323259 (the post since 20:15 UTC) with Strategy B and his keto observation (apply_x1209m.py) and the
# keto table's new address (UPLOADED.json here); the other pictures are already the post's own files and carry over
SRC_SHA = json.loads((HERE / 'LIVE-BASE.json').read_text(encoding='utf-8'))['article_sha256']
UPLOADED = json.loads((HERE / 'UPLOADED.json').read_text(encoding='utf-8'))['replaced']
NEW_TO_OLD = {v['new_file']: (k, v) for k, v in UPLOADED.items()}
HINT = '**Mouse over to the left of this article to see the Table of Contents menu.**'
CHECKED = HERE.parent / 'x1209j' / 'whole' / 'TEXT-RENDERED.txt'   # the text his check reads, from the temporary draft
POST = 181671197
SAME = 'https://ibogaqueen.substack.com/i/%d/' % POST
BASE = {k: v for k, v in json.loads((HERE / 'LIVE-BASE.json').read_text(encoding='utf-8')).items() if k in ('nodes', 'doc_json_sha256', 'read')}
TITLE_FROM = 'Bottom-up Healing for Trauma & Addiction: "Neurological De-Armoring" + Brainstem Relaxation v5.1 (Dec 9, 2026)'
DATE_TO = 'Dec 9, 2026'
VIDEO_LINE = 'Double click to interact with video'
VIDEO_ID = 'SUG86HkmICQ'
IMAGE = re.compile(r'^\[image \d+\]\((\S+)\)$')
# the post's dividers, each before the heading it comes before now (the editor, 2026-12-09), by the article's heading
HR_BEFORE = ['The "Biological Resilience" Protocol', 'Psychology is the Software; Biology is the Hardware.',
             'Part 2: Reducing Anxiety & Depression', 'Dopamine Receptor Burnout / DAWS Pattern: Uridine Monophosphate',
             'Part 3: The Shield', 'Part 4: The Jammer', 'Part 5: The Timeline', 'The Aftermath: The Relational Vacuum']
# Part 5's week labels the article renamed; the post shows its week labels in bold ("Weeks 3–5: The Dynorphin Void
# (Depression Phase)", "Week 8+: The Baseline")
BOLD_WHOLE = ['Weeks 3–7: The Void (Depression Phase)', 'Week 8+: The Baseline State']
LINK = re.compile(r'\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)')
STRAIGHT = str.maketrans({'‘': "'", '’': "'", '“': '"', '”': '"'})


def blocks(md):
    out = []
    for b in re.split(r'\n\s*\n', re.sub(r'<!--.*?-->', '', md, flags=re.S)):
        b = b.strip()
        if b:
            out.append(b)
    return out


def headings_of(bs):
    return {sl.slug(b.split(' ', 1)[1]) for b in bs if b.startswith('#')}


def inline(s, urls):
    """HTML of a stretch of the article's Markdown whose link addresses are placeholders (\\x00N\\x00) in URLS."""
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]+)\]\(\x00(\d+)\x00\)',
               lambda m: '<a href="%s">%s</a>' % (html.escape(urls[int(m.group(2))], quote=True), m.group(1)), s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![*\w])\*([^*\n]+)\*(?!\*)', r'<em>\1</em>', s)
    return s


def plain_of(h):
    return html.unescape(re.sub(r'<[^>]+>', '', h))


def main():
    raw = SRC.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SRC_SHA, 'HUMANIZED-SO-FAR.md is not the article of round x1209m'
    bs = blocks(raw.decode('utf-8'))
    slugs = headings_of(bs)
    leads = [l.translate(STRAIGHT).rstrip() for l in
             json.loads((HERE.parent / 'x1209l' / 'LIVE-LEADS-20261209.json').read_text(encoding='utf-8'))['leads']]
    items, expect, notes, bolded = [], [], [], []
    hr_left = list(HR_BEFORE)
    same_links = []
    for b in bs:
        m = IMAGE.match(b)
        if m:
            name = re.search(r'/images/([0-9a-f-]{36}_\d+x\d+\.png)', urllib.parse.unquote(m.group(1)))
            assert name, b
            if name.group(1) in NEW_TO_OLD:
                old, v = NEW_TO_OLD[name.group(1)]
                # the post's own picture block, with the new file in it (R-section-pictures)
                items.append({'k': 'native', 'type': 'captionedImage', 'file': old.split('_')[0],
                              'swap': {'src': v['new_url'], 'width': v['width'], 'height': v['height'],
                                       'bytes': v['bytes'], 'type': v['type']}})
            else:
                items.append({'k': 'native', 'type': 'captionedImage', 'file': name.group(1).split('_')[0]})
            expect.append(['captionedImage', ''])
            continue
        if b == VIDEO_LINE:
            items.append({'k': 'native', 'type': 'youtube2', 'videoId': VIDEO_ID})
            expect.append(['youtube2', ''])
            continue
        # his line break in the dynorphin paragraph, and a double space in it, read as one space, as the draft he
        # checked shows them (and as the editor's parser reads them)
        b = re.sub(r'\s+', ' ', b)
        urls = []

        def keep(m):
            u = m.group(2)
            if u.startswith(SAME):
                s = u[len(SAME):]
                assert s in slugs, ('a section link lands on no heading of the article', u)
                same_links.append(s)
                u = '#§' + s   # section_links.anchor()'s form, from the slug the link already names
            elif u.startswith('#') and not u.startswith('#§'):
                # "#the-glutamate-shield" (the agmatine conflict line): Substack's headings carry id="§<slug>", so a bare
                # "#<slug>" lands nowhere; it takes the same-post form
                assert u[1:] in slugs, ('a section link lands on no heading of the article', u)
                same_links.append(u[1:])
                u = '#§' + u[1:]
            urls.append(u)
            return '[%s](\x00%d\x00)' % (m.group(1), len(urls) - 1)

        prot = LINK.sub(keep, b)
        assert '](' not in prot.replace('](\x00', ''), ('a link the pattern missed', b[:80])
        if prot.startswith('#'):
            hashes, text = prot.split(' ', 1)
            if text.translate(STRAIGHT) in hr_left:
                hr_left.remove(text.translate(STRAIGHT))
                items.append({'k': 'hr'})
                expect.append(['horizontalRule', ''])
            c = curl(text)
            h = '<h%d>%s</h%d>' % (len(hashes), inline(c, urls), len(hashes))
            items.append({'k': 'html', 'html': h, 'n': 1})
            expect.append(['heading', plain_of(h)])
            continue
        c = curl(prot)
        st = prot.translate(STRAIGHT)
        lead = ''
        if st in BOLD_WHOLE:
            lead = st
        else:
            for l in leads:
                ll = l.rstrip()
                if (ll.endswith(':') and st.startswith(ll)) or st == ll or st == ll.rstrip(':'):
                    if len(ll) > len(lead) and not any(ch in prot[:len(ll)] for ch in '[*\x00'):
                        lead = ll
        if lead:
            k = len(lead)
            h = '<p><strong>%s</strong>%s</p>' % (inline(c[:k], urls), inline(c[k:], urls))
            bolded.append(lead)
        else:
            h = '<p>%s</p>' % inline(c, urls)
        items.append({'k': 'html', 'html': h, 'n': 1})
        expect.append(['paragraph', plain_of(h)])
    assert not hr_left, ('dividers with no heading to go before', hr_left)
    # the paragraphs must read exactly as the temporary draft did (the text his check reads)
    checked = CHECKED.read_text(encoding='utf-8').split('\n')
    # the contents hint is new this round and not in the text his check read; every other paragraph is
    assert expect[0] == ['paragraph', 'Mouse over to the left of this article to see the Table of Contents menu.'], expect[0]
    mine = [t for k, t in expect[1:] if k == 'paragraph']
    # Strategy A is the one paragraph this round changes (apply_x1209l.py): its line in the checked text is the old one
    (sa,) = [i for i, x in enumerate(checked) if x.startswith('You can get those ketones two ways')]
    assert mine[sa].startswith('You can get those ketones two ways, and the two are opposites') and 'Stubbs' in mine[sa]
    checked[sa] = mine[sa]
    # round x1209m: Strategy B is the paragraph this round changes (apply_x1209m.py), its line in the checked text the old one
    (sb,) = [i for i, x in enumerate(checked) if x.startswith('For the repair weeks')]
    assert mine[sb].startswith('For the repair weeks') and 'calling people out on their BS' in mine[sb], mine[sb][:80]
    checked[sb] = mine[sb]
    assert len(mine) == len(checked), (len(mine), len(checked))
    fe = lambda s: s.replace("\ufe0f", "")   # the rendered check drops emoji presentation selectors
    diff = [(i, next(j for j in range(min(len(a), len(b)) + 1) if a[j:j + 1] != b[j:j + 1]), a, b)
            for i, (a, b) in enumerate(zip(mine, checked)) if fe(a) != b]
    diff = [(i, j, a[max(0, j - 40):j + 40], b[max(0, j - 40):j + 40]) for i, j, a, b in diff]
    assert not diff, diff[:5]
    title_to = TITLE_FROM   # the post's date is already today's (round x1209k, 19:00 UTC)
    plan = {'post': POST, 'source': {'path': str(SRC.relative_to(ROOT)), 'sha256': SRC_SHA}, 'base': BASE,
            'title': {'from': TITLE_FROM, 'to': title_to}, 'items': items, 'expect': expect,
            'counts': {'blocks': len(items), 'paragraphs': len(mine),
                       'headings': sum(1 for k, _ in expect if k == 'heading'),
                       'pictures': sum(1 for i in items if i.get('type') == 'captionedImage'),
                       'videos': sum(1 for i in items if i.get('type') == 'youtube2'),
                       'dividers': sum(1 for i in items if i['k'] == 'hr'),
                       'links': sum(i.get('html', '').count('<a href=') for i in items),
                       'same_post_links': len(same_links), 'bold_labels': len(bolded)},
            'bold_labels': bolded}
    out = HERE / 'UPDATE-PLAN.json'
    out.write_text(json.dumps(plan, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(json.dumps(plan['counts']), hashlib.sha256(out.read_bytes()).hexdigest())


if __name__ == '__main__':
    main()
