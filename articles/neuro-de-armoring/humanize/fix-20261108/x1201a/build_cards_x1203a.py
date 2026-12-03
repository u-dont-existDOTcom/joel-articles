"""The cards page of the turn of his answers of 2026-12-03 00:08 UTC: two teaching cards in the PS section, whose tries
are spent (R-budget: ten versions each, all AI). Each card shows one best try and its reading first
(lesson neuro-2026-12-03a). Both paragraphs are model text from the post.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/build_cards_x1203a.py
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
SWEEP = 'https://www.pangram.com/feed/f481f824-5b0b-462f-96e4-237f0b2c057d'


def main():
    bl = sr.blocks(MD, whole=True)

    def blk(start):
        (i,) = [b['i'] for b in bl if b['text'].startswith(start)]
        return i, bl[i]['text']
    z3 = json.loads((HERE / 'checks-1202z3' / 'IN.json').read_text(encoding='utf-8'))
    i48, now48 = blk("Who it's for: People running")
    best48 = z3['ps-who-d']['text']
    i51, now51 = blk('⚠️ The catch, again')
    i52, now52 = blk('Flat / numb')
    i53, now53 = blk('More wired, not less')
    best51 = z3['ps-catch-d']['text']
    c48 = {
        'id': 'W-P48', 'type': 'teach', 'advice': 'approve', 'approve_label': 'use my try anyway',
        'title': 'The PS section\'s "Who it\'s for": ten tries, all AI',
        'whose': 'model text (the post)',
        'spans': [{'block': i48, 'start': 0, 'end': len(now48)}],
        'edits': [{'block': i48, 'before': now48, 'after': best48}],
        'what': ('My best try, which opens on the reader\'s question ("Is your cortisol running high?") and keeps every '
                 'fact: the wired-and-tired profile, slow COMT and why, Scott, and the two limits of the evidence.'),
        'why': ('This paragraph has read AI in ten versions, two fresh writers\' and eight of mine, including one cut to '
                'what the reader acts on. This one is the only one with a Human window.'),
        'reading': 'As it stands: AI, inside its section (%s).' % ('[the check](%s)' % SWEEP),
        'tested': ('My best try reads AI: its first sentence Human Low, the rest AI '
                   '([the check](%s8df086e9-ff41-4770-a3b9-36029b35a691)).' % PG),
        'stays': 'Every fact, the hedge on the evidence, and that the slow-COMT link is your observation.',
        'deciding': 'Whether to write it your way (Revise), which is what I could learn the most from.',
        'advice_note': 'Revise with your version if you can; my try reads AI, so I wouldn\'t use it.',
        'ask_because': 'tries spent: ten versions of this model text read AI, and your fix teaches the most',
        'found_by': 'The PS section\'s rewrite of 2 and 3 December (checks-1202x to 1203a)'}
    c51 = {
        'id': 'W-P51', 'type': 'teach', 'advice': 'approve', 'approve_label': 'use my try anyway',
        'title': 'The PS catch and its two signs: ten tries, all AI',
        'whose': 'model text (the post)',
        'spans': [{'block': i51, 'start': 0, 'end': len(now51)}, {'block': i52, 'start': 0, 'end': len(now52)},
                  {'block': i53, 'start': 0, 'end': len(now53)}],
        'edits': [{'block': i51, 'before': now51, 'after': best51}, {'block': i52, 'before': now52, 'after': ''},
                  {'block': i53, 'before': now53, 'after': ''}],
        'what': ('My best try, the catch and its two signs as one paragraph: it opens on the reader\'s question ("what '
                 'if your cortisol isn\'t actually high?"), then the two signs and why the second one happens.'),
        'why': ('This stretch has read AI in ten versions, two fresh writers\' and eight of mine, kept as three '
                'paragraphs, as two, and as one cut to what the reader acts on. This one is the only one with a Human '
                'window.'),
        'reading': 'As it stands: AI, inside its section (%s).' % ('[the check](%s)' % SWEEP),
        'tested': ('My best try reads AI: its first two sentences Human Low, the rest AI '
                   '([the check](%s14957289-8df1-40b1-9676-f57037bf8df3)).' % PG),
        'stays': 'Both signs with every symptom, why too little cortisol feels like too much, and the adrenaline reason.',
        'deciding': 'Whether to write it your way (Revise), as one paragraph or as three.',
        'advice_note': 'Revise with your version if you can; my try reads AI, so I wouldn\'t use it.',
        'ask_because': 'tries spent: ten versions of this model text read AI, and your fix teaches the most',
        'found_by': 'The PS section\'s rewrite of 2 and 3 December (checks-1202x to 1203a)'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261203-x1203a',
        'title': 'Neuro De-Armoring Cards, 3 December: two stretches of the PS section for you to teach me',
        'intro': ['Your three answers are in. These two stretches of the PS section are model text from the post; ten '
                  'versions of each read AI, so they\'re here for your fix. Each card shows my one best try and what '
                  'it reads.',
                  'No compound, dose, unit or timing changes.'],
        'git_file': REL + 'REVIEW-X1203A.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1203A.md'},
        'types': {'teach': {'label': 'For you to teach me',
                            'about': 'A text whose Pangram tries are spent below High: my best tested try, what it '
                                     'reads, and room for yours.'}},
        'suggestions': [c48, c51],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1203A.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1203A.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1203A.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    out = ['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]
    for c, i, now, best in ((c48, i48, now48, best48), (c51, i51, '\n\n'.join([now51, now52, now53]), best51)):
        out += ['## %s: %s' % (c['id'], c['title']), '', '*At %s*' % sr.where(bl, i), '', '**As it stands:**', '',
                '> ' + now.replace('\n\n', '\n>\n> '), '', '**My best try:**', '', '> ' + best.replace('\n\n', '\n>\n> '), '',
                '**Pangram on my best try:** %s' % c['tested'], '', '**What it says:** %s' % c['what'], '',
                '**Why I\'m asking:** %s' % c['why'], '', '**As it stands, Pangram:** %s' % c['reading'], '',
                '**What stays:** %s' % c['stays'], '', '**My advice:** %s' % c['advice_note'], '']
    (HERE / 'REVIEW-X1203A.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok', i48, i51)
    return 0


if __name__ == '__main__':
    sys.exit(main())
