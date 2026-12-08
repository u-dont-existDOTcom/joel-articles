"""The cards page of 2026-12-08 (x1208b; built from the 2026-12-07 page, after his "keep going until you need my help" of 22:38 UTC: the whole article as it
stands, with four cards where I need him. Scenario C, rewritten his Scenario A way, whose shower reasons change to what
holds (a science card); "The Fire", which the article never explains (a question); and the two timeline stretches whose
faithful versions still read AI, Weeks 1-2's lines after the supplement list and Weeks 3-7's PS stop with the UMP and
5-HTP lines (teaching cards, asked his way: the AI tells I fixed, no human tells of mine; lesson neuro-2026-12-07b).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1208b/build_page_x1208b.py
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
import texts_x1208b as T  # noqa: E402

BRANCH = 'claude/community-joel-1018'
BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/%s/' % BRANCH
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1208b/'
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

    sb = run(['Sulforaphane from 1 cup of broccoli sprouts', 'NAC: 1.8–2.4g (divided doses)'])
    k = {
        'id': 'W-SHIELD-SN', 'type': 'teach', 'advice': 'approve', 'approve_label': 'use my try anyway',
        'title': 'The Glutamate Shield\'s sulforaphane and NAC lines: my tries still read AI',
        'whose': 'model text (the post)',
        'spans': spans(sb), 'edits': [
            {'block': sb[0], 'before': bl[sb[0]]['text'], 'after': P(T.SULF3)},
            {'block': sb[1], 'before': bl[sb[1]]['text'], 'after': P(T.NAC2)}],
        'what': ('The two list lines said to the reader: where the sulforaphane comes from and how much, and what NAC does and '
                 'its dose, split over the day.'),
        'why': ('The sulforaphane line reads Human High in its own window ([the check](%s30307fbb-679e-4a3e-9a3f-dfe58679a470)), '
                'but the Function paragraph after it, which reads well by itself, breaks into Medium and Low windows with '
                'it. The NAC line read AI in three wordings, and it turns your agmatine paragraph after it AI too '
                '([the check](%sef6fa855-aec7-49f0-add6-55bc4e8162c2)).' % (PG, PG)),
        'reading': ('As it stands: AI, inside a larger text ([the check](%sa60f535c-73f5-4636-9776-9f2c89fe952d)).' % PG),
        'tested': ('My NAC try with your agmatine paragraph: AI 100%% ([the check](%s54f069a0-0714-4b31-afa6-1e6054832fae)); '
                   'the sulforaphane try with its Function paragraph: Human, High, Medium and Low windows '
                   '([the check](%s30307fbb-679e-4a3e-9a3f-dfe58679a470)).' % (PG, PG)),
        'stays': '1 cup of broccoli sprouts with their myrosinase; NAC at 1.8–2.4g a day in divided doses; that it turns down glutamate release.',
        'deciding': ASK % ('the "Sulforaphane from ..." fragment; NAC as a label, a dose and a slogan ("NAC: 1.8–2.4g (divided '
                           'doses). Turns down glutamate release."); in my tries, "you can take" and "the dose is" orders, '
                           'and NAC said as one more item with no lead-in from the sulforaphane before it'),
        'advice_note': 'Revise with your version if you can; mine reads AI, so I wouldn\'t use it.',
        'ask_because': 'tries spent: the NAC line\'s last two tries missed and I can\'t say why (the ledger stops me there)',
        'found_by': 'The Glutamate Shield, 8 December (x1208b)'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261208-x1208b',
        'title': 'Neuro De-Armoring, 8 December: one card, the Shield\'s sulforaphane and NAC lines',
        'intro': ['The whole article as it stands. In since your last answers: the Aftermath, the magnesium and zinc lines and '
                  'Strategy B\'s line, written plainly (each Human High); the Shield\'s Goal line and the Jammer\'s '
                  'Instructions line are cut, since the heading and the scenarios say what they said. One card: the '
                  'sulforaphane and NAC lines, where my tries still read AI.'],
        'git_file': REL + 'REVIEW-X1208B.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1208B.md'},
        'types': {'teach': {'label': 'For you to teach me',
                            'about': 'A text whose Pangram tries are spent below High: my best tested try, what it '
                                     'reads, and room for yours.'}},
        'suggestions': [k],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1208B.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1208B.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1208B.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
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
    (HERE / 'REVIEW-X1208B.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok', len(review['suggestions']), 'cards')
    return 0


if __name__ == '__main__':
    sys.exit(main())
