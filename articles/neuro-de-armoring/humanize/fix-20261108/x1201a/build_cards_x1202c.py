"""The cards page of the turn of his message of 2026-12-02 21:07 UTC: two of his own paragraphs where a tested change
reads Human High and his version doesn't, so each goes to him (his words: AGENTS.md, a change to his own words goes on
a card). W-P66 is one phrase of his 5-HTP dosing line (Y-90); W-P71 is the opening of his Strategy A paragraph (SC-95).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/build_cards_x1202c.py
"""
import datetime
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
FIX = HERE.parent
H = FIX.parent
ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
import suggestion_review as sr  # noqa: E402

BRANCH = 'claude/community-joel-1018'
BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/%s/' % BRANCH
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1201a/'
MD = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
PG = 'https://www.pangram.com/history/'


def main():
    bl = sr.blocks(MD, whole=True)

    def blk(start):
        (i,) = [b['i'] for b in bl if b['text'].startswith(start)]
        return i, bl[i]['text']

    i66, now66 = blk('Scott took 100 mg 5-HTP sublingually')
    new66 = now66.replace('the enzyme that turns 5-HTP into serotonin', 'the enzyme that converts 5-HTP to serotonin')
    assert new66 != now66
    i71, now71 = blk('Your ketone strategy decides how you handle salt')
    op = ('Your ketone strategy decides how you handle salt, since the salts bring their own sodium while the diet drains '
          'it. If you\'re in a crisis and need the fog to lift fast, there\'s Strategy A, the "Crisis Mode". You drink BHB '
          '(beta-hydroxybutyrate) salts and keep eating a standard low-sugar diet.')
    assert now71.count(op) == 1
    new71 = now71.replace(op, 'There are two ketone strategies, and the one you use decides how you handle salt, since '
                              'Strategy A\'s BHB (beta-hydroxybutyrate) salts bring their own sodium, while Strategy B\'s '
                              'keto diet drains it. Strategy A, the "Crisis Mode", is for when you\'re in a crisis and need '
                              'the fog to lift fast: you drink the BHB salts and keep eating a standard low-sugar diet.')
    c66 = {
        'id': 'W-P66', 'type': 'yours', 'advice': 'approve', 'approve_label': 'use the change',
        'title': 'Your 5-HTP dosing line: one phrase changed',
        'whose': 'his own: his version on card Y-90 (2026-11-04 18:09 UTC)',
        'spans': [{'block': i66, 'start': now66.index('turns 5-HTP into serotonin'),
                   'end': now66.index('turns 5-HTP into serotonin') + len('turns 5-HTP into serotonin')}],
        'edits': [{'block': i66, 'before': now66, 'after': new66}],
        'what': 'Your paragraph word for word, but "turns 5-HTP into serotonin" becomes "converts 5-HTP to serotonin".',
        'why': ('Your version read fully Human when you checked it, but Pangram now reads its last sentence Medium (Human '
                'High 48 words, Medium 12). In a search of eight single edits, a fresh reader kept seven as making full '
                'sense; this one alone read Human High in one window, twice. I put it in by mistake before I had checked '
                'whose words these were, and took it out again: they\'re yours, so the change is yours to make.'),
        'reading': ('Yours now: [Human, High (48) / Medium (12)](%se26a3831-27a8-4447-9cbc-09cf5a7c58b2). With the '
                    'change: [Human High, one window](%s27d18fce-ad89-4828-b960-8d2bfcdbb8e2), and again '
                    '[the same](%se9bf6ac2-b25b-4648-8818-9df0ecbae95d).' % (PG, PG, PG)),
        'tested': ('Seven single edits: [this one, Human High](%s27d18fce-ad89-4828-b960-8d2bfcdbb8e2) and '
                   '[again](%se9bf6ac2-b25b-4648-8818-9df0ecbae95d); "at night and 10 to 20 mg" '
                   '[Medium / Low](%s13a40ec2-e24e-45cc-8708-22d06dcc6e7c); "not as a stimulant but" '
                   '[Medium / Low](%s63070990-ba97-47a2-8aeb-55f6124ad82f); "so he\'s sensitive" '
                   '[High / Medium](%sa1e5bc2d-c2e2-4bfc-b363-d4403dd311be); "excess P5P" '
                   '[High / Medium](%s7b724805-f310-43e6-81e9-c8327324bb59); "100 mg of 5-HTP" '
                   '[High / Medium](%s8302bba0-2657-4218-991d-b3c6d107585a); "isn\'t taken as" '
                   '[High / Medium](%s3d147120-89ed-4253-8c15-04e7f08ee9f4).' % ((PG,) * 8)),
        'stays': 'Every dose, timing and route, slow-COMT, the enzyme\'s name and what P5P is for.',
        'deciding': 'Whether "turns ... into" becomes "converts ... to".',
        'advice_note': 'Approve: it\'s the smallest change that reads High, and "converts" is the usual word for an enzyme.',
        'ask_because': 'his words: the paragraph is his version from card Y-90, and the change is to one of its phrases',
        'found_by': 'The edit search of 2 December on the paragraphs left below High (checks-1202y, checks-1202y2)'}
    c71 = {
        'id': 'W-P71', 'type': 'yours', 'advice': 'approve', 'approve_label': 'use the change',
        'title': 'Your Strategy A paragraph: its first two sentences',
        'whose': 'his own: his version on card SC-95 (2026-11-12), as it went in with card SC-95b',
        'spans': [{'block': i71, 'start': 0, 'end': len(op)}],
        'edits': [{'block': i71, 'before': now71, 'after': new71}],
        'what': ('Your paragraph, with its first three sentences said as two: there are two ketone strategies, which '
                 'decide how you handle salt because Strategy A\'s BHB salts bring sodium and Strategy B\'s keto diet '
                 'drains it; then Strategy A is for a crisis, when you need the fog to lift fast. Your trials sentence '
                 'and your Amazon sentence stay word for word.'),
        'why': ('Its opening (40 words) reads AI High in every check, with the rest Human. A reader meets "the salts" and '
                '"the diet" before knowing which salts and which diet; saying the two strategies first fixes that, and '
                'that version reads Human High in one window. Five single edits of your opening didn\'t move it, and '
                'saying it as "you can get ketones two ways" read AI High again.'),
        'reading': ('Yours now: [AI High (40) / Human Low (14) / Human High (31) / Human Low (11)](%sbb22a6d6-c95a-4ae2-'
                    'ab77-129dfac94f32). With the change: [Human High, one window](%s7a189a71-8236-4a6e-b0b9-'
                    'e84a8e69b6ec).' % (PG, PG)),
        'tested': ('Five single edits ("because" for "since", "the fog gone", "normal" for "standard", "compared with '
                   'placebo", "more mental clarity"), each AI High on the opening; '
                   '[the two ways to get ketones](%s7e700199-1d9c-407b-bd58-62281a62be4a), AI High.' % PG),
        'stays': 'What each strategy does to salt, when Strategy A is for, what you drink and eat, the trials and the '
                 'Amazon reviews.',
        'deciding': 'Whether the paragraph opens on the two strategies.',
        'advice_note': 'Approve, or revise if you\'d say the two strategies differently.',
        'ask_because': 'his words: the paragraph is his version from card SC-95, and the change rewrites its opening',
        'found_by': 'The edit search of 2 December on the paragraphs left below High (checks-1202y, checks-1202y2)'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261202-x1202c',
        'title': 'Neuro De-Armoring Cards, 2 December (3): two of your paragraphs',
        'intro': ['Two of your own paragraphs read below High in Pangram now, and a tested change reads Human High in one '
                  'window. They\'re your words, so each is here for you to decide.',
                  'No compound, dose, unit or timing changes.'],
        'git_file': REL + 'REVIEW-X1202C.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1202C.md'},
        'types': {'yours': {'label': 'Your words, a tested change',
                            'about': 'A paragraph of yours with a change that reads Human High where yours doesn\'t.'}},
        'suggestions': [c66, c71],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1202C.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1202C.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1202C.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    out = ['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]
    for c, i, now, best in ((c66, i66, now66, new66), (c71, i71, now71, new71)):
        out += ['## %s: %s' % (c['id'], c['title']), '', '*At %s*' % sr.where(bl, i), '', '**As it stands:**', '',
                '> ' + now, '', '**With the change:**', '', '> ' + best, '',
                '**What it says:** %s' % c['what'], '', '**Why I\'m asking:** %s' % c['why'], '',
                '**Where it reads:** %s' % c['reading'], '', '**Tried:** %s' % c['tested'], '',
                '**What stays:** %s' % c['stays'], '', '**You\'re deciding:** %s' % c['deciding'], '',
                '**My advice:** %s' % c['advice_note'], '']
    (HERE / 'REVIEW-X1202C.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok', i66, i71)
    return 0


if __name__ == '__main__':
    sys.exit(main())
