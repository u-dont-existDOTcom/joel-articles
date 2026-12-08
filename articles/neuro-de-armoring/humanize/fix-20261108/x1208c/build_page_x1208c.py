"""The cards page of 2026-12-08 (x1208c), after his answer to card 92 of 12:10 UTC: the whole article as it stands, with
his NAC and sprouts lines in, and one card where I need him: the potassium source line, whose tries are spent below High
(asked his way: the AI tells I fixed, no human tells of mine).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1208c/build_page_x1208c.py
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
import texts_x1208c as T  # noqa: E402
sys.path.insert(0, str(HERE.parent / 'x1208b'))
import texts_x1208b as B  # noqa: E402

BRANCH = 'claude/community-joel-1018'
BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/%s/' % BRANCH
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1208c/'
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

    src = run(['The Source: Food. Without a prescription'])
    k = {
        'id': 'W-SHIELD-SOURCE', 'type': 'teach', 'advice': 'approve', 'approve_label': 'use my try anyway',
        'title': 'The potassium source line: my tries still read below High',
        'whose': 'model text (the post)',
        'spans': spans(src), 'edits': [{'block': src[0], 'before': bl[src[0]]['text'], 'after': P(B.SOURCE)}],
        'what': ('The line tells the reader to get potassium from food, since potassium pills without a prescription '
                 'in the US stop at 99mg, about 2% of the target, and why: the FDA tied bigger potassium chloride doses '
                 'to injuries of the small bowel.'),
        'why': ('As it stands, with The Target before it, it reads Human but Medium over "The Source: Food." '
                '([the check](%s90e90681-881f-49c9-a954-55421e95b182)). My best try reads High up to the 2%%, then Medium '
                'over the FDA sentence ([the check](%sb4ac6f7a-9c8f-4d3d-af7b-e0fd3cae1fad)); my two other wordings read '
                'worse, AI-Assisted Low ([the check](%sb652e90e-d225-49f9-9832-674581c455e3)) and Human Low '
                '([the check](%s90622d9e-2270-4cc0-9183-8e881e0a2b51)), and I can\'t say why.' % (PG, PG, PG, PG)),
        'reading': ('As it stands: Human, Medium over "The Source: Food." ([the check](%s90e90681-881f-49c9-a954-55421e95b182)).' % PG),
        'tested': ('My best try with The Target: Human, High then Medium over the FDA sentence '
                   '([the check](%sb4ac6f7a-9c8f-4d3d-af7b-e0fd3cae1fad)).' % PG),
        'stays': 'food as the source; the 99mg limit on pills without a prescription, about 2% of the target; the FDA and the small-bowel injuries.',
        'deciding': ASK % ('"The Source: Food." as a label and a one-word answer (said as "Food is the way to get it"); '
                           'the pill limit and the FDA\'s reason strung into one sentence (split in two)'),
        'advice_note': 'Revise with your version if you can; mine still has a Medium window.',
        'ask_because': 'tries spent: the line\'s last two tries missed and I can\'t say why (the ledger stops me there)',
        'found_by': 'The Shield, 8 December (x1208c and x1208c)'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261208-x1208c',
        'title': 'Neuro De-Armoring, 8 December: your NAC and sprouts lines are in; one card, the potassium source line',
        'intro': ['The whole article as it stands. In since your answer to card 92: your NAC and sprouts lines, as you wrote '
                  'them (Human High), with the Function paragraph after the sprouts line, since it says what sulforaphane does; '
                  'and Strategy A\'s salt line, written plainly: "don\'t add any extra salt, but you\'ll want to eat more '
                  'potassium" (Human High with the Science after it). One card: the potassium source line, where my tries '
                  'still read below High.'],
        'git_file': REL + 'REVIEW-X1208C.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1208C.md'},
        'types': {'teach': {'label': 'For you to teach me',
                            'about': 'A text whose Pangram tries are spent below High: my best tested try, what it '
                                     'reads, and room for yours.'}},
        'suggestions': [k],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1208C.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1208C.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1208C.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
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
    (HERE / 'REVIEW-X1208C.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok', len(review['suggestions']), 'cards')
    return 0


if __name__ == '__main__':
    sys.exit(main())
