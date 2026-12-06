"""The cards page of 2026-12-06, after his "continue, don't stop until you need help": one teaching card, the potassium
stretch of Strategy A (its science paragraph, target and source). Every version read AI: 8 of the evidence, 9 of the
target lines, 2 of the whole stretch, across x1206a and x1206c. The shortfall paragraph with his paleo point reads
Human High by itself (3652f552) and goes in with whatever he writes. The card shows my best try for the reader and
asks his help the way he asked to be asked.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1206c/build_cards_x1206c.py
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
import texts_x1206c as T  # noqa: E402

BRANCH = 'claude/community-joel-1018'
BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/%s/' % BRANCH
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1206c/'
MD = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
PG = 'https://www.pangram.com/history/'


def main():
    sys.path.insert(0, str(HERE.parent / 'x1206a'))
    import texts_x1206a as TA
    bl = sr.blocks(MD, whole=True)

    def blk(start):
        (i,) = [b['i'] for b in bl if b['text'].startswith(start)]
        return i, bl[i]['text']
    i_s, now_s = blk('The Science: Your nerves need potassium')
    i_t, now_t = blk('The Target: Aim for 4,700 mg')
    i_o, now_o = blk('The Source: Food Only.')
    tgt, doc, src = TA.P2A.split('\n\n')
    after_s = T.P1_CUT + '\n\n' + T.P2
    card = {
        'id': 'W-P73', 'type': 'teach', 'advice': 'approve', 'approve_label': 'use my try anyway',
        'title': 'Potassium on Strategy A: the evidence and the target, every try AI',
        'whose': 'model text (the post, with your paleo point and your view on mood and thinking from 11 November)',
        'spans': [{'block': i_s, 'start': 0, 'end': len(now_s)}, {'block': i_t, 'start': 0, 'end': len(now_t)},
                  {'block': i_o, 'start': 0, 'end': len(now_o)}],
        'edits': [{'block': i_s, 'before': now_s, 'after': after_s},
                  {'block': i_t, 'before': now_t, 'after': tgt + '\n\n' + doc},
                  {'block': i_o, 'before': now_o, 'after': src}],
        'what': ('The science paragraph split in two: what potassium seems to do for mood and memory, each study by '
                 'its detail (16 children with leukemia on steroid drugs, a diet trial), then your shortfall-and-paleo '
                 'paragraph, which reads Human High. The target then says what 4,700 mg is, the doctor step sits right '
                 'after it, and the source says why pills can\'t get there.'),
        'why': ('Checking the science first: "only about 3 in 10 Americans reach" the recommended amount is the 2019 '
                'Adequate Intake (2,600mg for women, 3,400mg for men), while 4,700mg is the Daily Value on US labels, '
                'the recommendation before 2019, so a reader took 4,700mg for the amount 3 in 10 reach. Every try says '
                'what 4,700 is; the target stays. The 99mg cap is the FDA\'s.'),
        'reading': ('As it stands: the science paragraph AI by itself ([the check](%s860c80d4-86d2-484b-a9b7-23049cbf716b)); '
                    'the whole stretch AI ([the check](%s7e0c09fe-2511-4247-9b37-1098497c1067)).' % (PG, PG)),
        'tested': ('Your shortfall paragraph reads Human High ([the check](%s3652f552-c1c4-4eda-9edd-5ffa26967de9)). '
                   'My evidence paragraph reads AI ([the check](%s09001f2d-eae7-49fa-a030-c46687bad226)), and so did 7 '
                   'other versions, grounded, cut, question-first, and from a writer shown every failed try. The target '
                   'lines read AI too; this version came closest, Human Medium and Low over the target and the doctor '
                   'step, then AI over the source ([the check](%scba7f39f-bfec-4e21-a41f-771c522e7837)); 8 others AI. '
                   'Every try: [RESULTS.md](%s).' % (PG, PG, PG, BLOB + REL + 'RESULTS.md')),
        'stays': ('Every study and link, your paleo point as you put it, the 4,700mg target, the menu and the strategy, '
                  'and the doctor step with both conditions.'),
        'deciding': ('I can\'t find any more AI tells here, and I see some human tells, like these: each study told by '
                     'its detail (16 children with leukemia on steroid drugs, 13 helped), your paleo point as you put it, '
                     '"folks", your "--", and the label\'s "% DV" as something a reader can use. Can you help show me '
                     'the tells I\'m missing? Your version of the evidence paragraph, or of the target lines, teaches '
                     'me the most.'),
        'advice_note': 'Revise with your version if you can; my tries read AI, so I wouldn\'t use them.',
        'ask_because': 'tries spent: 8 versions of the evidence and 9 of the target lines read AI, and your fix teaches the most',
        'found_by': 'The potassium stretch of 6 December (x1206a, x1206c)'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261206-x1206c',
        'title': 'Neuro De-Armoring Cards, 6 December: potassium on Strategy A, for you to teach me',
        'intro': ['The PS section is in at Human High. The potassium stretch of Strategy A is model text with your '
                  'points in it; every try of its evidence paragraph and its target lines read AI, so it\'s here for '
                  'your fix. The card shows my best try and what it reads.',
                  'No compound, dose, unit or timing changes.'],
        'git_file': REL + 'REVIEW-X1206C.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1206C.md'},
        'types': {'teach': {'label': 'For you to teach me',
                            'about': 'A text whose Pangram tries are spent below High: my best tested try, what it '
                                     'reads, and room for yours.'}},
        'suggestions': [card],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1206C.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1206C.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1206C.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    now = '\n\n'.join([now_s, now_t, now_o])
    best = after_s + '\n\n' + tgt + '\n\n' + doc + '\n\n' + src
    c = card
    out = ['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]
    out += ['## %s: %s' % (c['id'], c['title']), '', '*At %s*' % sr.where(bl, i_s), '', '**As it stands:**', '',
            '> ' + now.replace('\n\n', '\n>\n> '), '', '**Here\'s my best try:**', '', '> ' + best.replace('\n\n', '\n>\n> '), '',
            '**Pangram on the suggestion:** %s' % c['tested'], '', '**What it says:** %s' % c['what'], '',
            '**Why:** %s' % c['why'], '', '**As it stands, Pangram:** %s' % c['reading'], '',
            '**What stays:** %s' % c['stays'], '', '**What you\'re deciding:** %s' % c['deciding'], '', '**My advice:** %s' % c['advice_note'], '']
    (HERE / 'REVIEW-X1206C.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok', i_s, i_t, i_o)
    return 0


if __name__ == '__main__':
    sys.exit(main())
