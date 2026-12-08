"""The page of 2026-12-08 (x1208f), after his answer to question 94 (every ~850-word part High): the whole article
as it stands, with three of my Shield lines rewritten; no open cards.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1208f/build_page_x1208f.py
"""
import datetime
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
sys.path.insert(0, str(HERE))
import suggestion_review as sr  # noqa: E402
import texts_x1208f as T  # noqa: E402

BRANCH = 'claude/community-joel-1018'
BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/%s/' % BRANCH
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1208f/'
MD = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
PG = 'https://www.pangram.com/history/'
P = T.plain
ASK = ('I can\'t find any more AI tells here; these are the ones I fixed: %s. Can you help show me the tells I\'m '
       'missing?')


def main():
    bl = sr.blocks(MD, whole=True)

    def blk(start, after=0):
        (i,) = [b['i'] for b in bl if b['text'].startswith(start) and b['i'] > after]
        return i

    def run(starts, after=0):
        ids = []
        for s in starts:
            ids.append(blk(s, ids[-1] if ids else after))
        return ids

    def edits(ids, new_paras):
        return [{'block': i, 'before': bl[i]['text'], 'after': '\n\n'.join(P(x) for x in new_paras) if k == 0 else ''}
                for k, i in enumerate(ids)]

    def spans(ids):
        return [{'block': i, 'start': 0, 'end': len(bl[i]['text'])} for i in ids]

    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261208-x1208f',
        'title': 'Neuro De-Armoring, 8 December: the Shield, first pass at the 850-word bar',
        'intro': ['The whole article as it stands. After your answer to question 94 (every part of about 850 words to read '
                  'Human High), three of my Shield lines are rewritten, each Human High: The Target says who needs more '
                  'first; The Menu says which foods have the most in plain sentences; and the Strategy B line says what it '
                  'means for you, that the keto diet drains your salt so you add some. With them, the Target to the '
                  'Strategy read as one High window inside the Shield. No cards are open yet.'],
        'git_file': REL + 'REVIEW-X1208F.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1208F.md'},
        'types': {'teach': {'label': 'For you to teach me',
                            'about': 'A text whose Pangram tries are spent below High: my best tested try, what it '
                                     'reads, and room for yours.'}},
        'suggestions': [],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1208F.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1208F.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1208F.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    out = ['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]
    for c in review['suggestions']:
        out += ['## %s: %s' % (c['id'], c['title']), '']
        if c['advice'] == 'ask':
            out += ['**My question:** %s' % c['question'], '', '**Why I ask:** %s' % c['why'], '']
            continue
        now = '\n\n'.join(e['before'] for e in c['edits'])
        new = '\n\n'.join(e['after'] for e in c['edits'] if e['after'])
        out += ['**As it stands:**', '', '> ' + now.replace('\n\n', '\n>\n> '), '', '**My best try:**', '',
                '> ' + new.replace('\n\n', '\n>\n> '), '', '**Pangram on it:** %s' % c['tested'], '',
                '**What it says:** %s' % c['what'], '', '**Why:** %s' % c['why'], '',
                '**As it stands, Pangram:** %s' % c['reading'], '', '**What stays:** %s' % c['stays'], '',
                '**What you\'re deciding:** %s' % c['deciding'], '', '**My advice:** %s' % c['advice_note'], '']
    (HERE / 'REVIEW-X1208F.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok', len(review['suggestions']), 'cards')
    return 0


if __name__ == '__main__':
    sys.exit(main())
