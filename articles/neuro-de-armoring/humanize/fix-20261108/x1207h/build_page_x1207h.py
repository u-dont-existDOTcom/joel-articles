"""The whole article as it stands after his answers of 2026-12-07 21:32 UTC, with each change of this round marked
where it went, for him to read in context. Joel, 2026-12-07 21:32 UTC: "i also don't know why you aren't showing me the
cards in context of the whole article, i was telling same thing to bad trips lane. it used to do that."

Every change here is his (85, 86, 87a and his Systema link), already in HUMANIZED-SO-FAR.md through the owner path
(apply_x1207h.py); the cards come marked as his approved answers, so nothing is waiting on him. The page is built on
the article as it was before this round (ARTICLE-BEFORE-X1207H.md), so each card can show the old text and the new.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1207h/build_page_x1207h.py
"""
import datetime
import difflib
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
import suggestion_review as sr  # noqa: E402

BRANCH = 'claude/community-joel-1018'
BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/%s/' % BRANCH
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1207h/'
OLD = (HERE / 'ARTICLE-BEFORE-X1207H.md').read_text(encoding='utf-8')
NOW = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
PG = 'https://www.pangram.com/history/'
AT = '2026-12-08T00:52:00Z'


def edits_for(bl, old, new):
    """Each block the change touches: its text now, and as it reads after (the first takes the whole new text). The
    change is made in the raw Markdown and both versions go through the page's own block parser, so links and
    emphasis come out the way the page shows them."""
    raw = OLD.replace(old, new)
    assert OLD.count(old) == 1
    b2 = [b['text'] for b in sr.blocks(raw, whole=True)]
    b1 = [b['text'] for b in bl]
    ops = [o for o in difflib.SequenceMatcher(None, b1, b2, autojunk=False).get_opcodes() if o[0] != 'equal']
    assert len(ops) == 1, ops
    _, i1, i2, j1, j2 = ops[0]
    assert i2 > i1, 'a change that only adds blocks'
    new_t = '\n\n'.join(b2[j1:j2])
    return [{'block': bl[i]['i'], 'before': b1[i], 'after': new_t if i == i1 else ''} for i in range(i1, i2)]


def main():
    bl = sr.blocks(OLD, whole=True)
    applied = {}
    for a in json.load(open(HERE / 'APPLIED-X1207H.json'))['runs'][0]['applied']:
        applied.setdefault(a['key'], []).append(a)

    def card(cid, keys, title, what, why, stays, tested, owner):
        ed = []
        for k in keys:
            for a in applied[k]:
                ed += edits_for(bl, a['old'], a['new'])
        return {'id': cid, 'type': 'in', 'advice': 'approve', 'title': title, 'owner_text': owner,
                'spans': [{'block': e['block'], 'start': 0, 'end': len(e['before'])} for e in ed if e['after']],
                'edits': ed, 'what': what, 'why': why, 'stays': stays,
                'deciding': 'Nothing: this is your answer, already in. Undo or Revise if anything reads wrong.',
                'ask_because': ('your own words and choices (your answers of 7 December), shown where they went so you '
                                'can read them in the whole article; already in, nothing to decide'),
                'tested': tested, 'found_by': 'your answers of 7 December, 21:32',
                'decided': {'status': 'approved', 'by': 'Joel', 'at': AT, 'comment': 'from your message'}}

    cards = [
        card('IN-88', ['sc'], 'Scenario C: your version (88)',
             'Your Scenario C as you sent it: the symptoms as one sentence to the reader, the add-ons as Step 1 against '
             'the stimulant people reach for, the showers Step 2 with the changed reasons you kept, plant medicine Step 3. '
             '"The Fix:" sits on its own line, as you laid it out.',
             'You revised it: "reads better, clearer, and all human high".',
             'Every step, dose and link; the red line with both conditions.',
             'Human High, one window ([the check](%s15c82597-0323-41ab-a341-1a20e038f800)).' % PG,
             'his, question 88 (15c82597)'),
        card('IN-89', ['rescue'], '"The Fire" is now DMSO or niacin (89)',
             'The rescue line names DMSO (or niacin if you can handle the heat flush) where "The Fire" was.',
             'Your answer: "let\'s change the fire to: "DMSO (or niacin if you can handle the heat flush)"".',
             'The rest of the rescue line.',
             'Weeks 1–2 with it reads Human High ([the check](%s9a34286e-a9ab-4494-bf73-8171c5d82ce1)).' % PG,
             'his answer, question 89'),
        card('IN-90', ['w12'], 'Weeks 1–2: your three lines (90)',
             'Your Weeks 1–2 lines: the agmatine line without the list, the fuel line before the PS rule, and the PS rule '
             'said as what it means about the reader.',
             'You revised it: "your organization was wrong, you had unnecessary detailed listicle, and some lack of clarity".',
             'Agmatine dosed as in the Shield, one new thing at a time, the PS and salts order, PQQ.',
             'Human High, one window ([the check](%s414e1b6d-87d3-432b-920b-a5a996ea4cb5)).' % PG,
             'his, question 90 (414e1b6d)'),
        card('IN-91', ['w37'], 'Weeks 3–7: your PS, UMP and 5-HTP lines (91)',
             'Your Weeks 3–7 lines, with the advice you changed: PS and agmatine still as needed for acute emotional storms, '
             'and UMP\'s "be careful to start low at first". "your have" is now "you have".',
             'You revised it: "also fixed some of the advice, some of which i had already fixed elsewhere".',
             'The UMP and 5-HTP sections\' doses and lists, pointed to; the trip-day rule at the top of the article.',
             'Human High, one window ([the check](%sd92b65dd-29cb-4f5a-8586-f2656278d44d)).' % PG,
             'his, question 91 (d92b65dd)'),
    ]
    sha = hashlib.sha256(OLD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-article-20261207-x1207h',
        'title': 'Neuro De-Armoring, 8 December: the whole article with your answers in',
        'intro': ['The whole article, with your answers to 88 to 91 marked where they went: your Scenario C, "The Fire" as '
                  'DMSO or niacin, and your Weeks 1–2 and Weeks 3–7 lines. Each card shows the old text and yours, already '
                  'approved; nothing here waits on you.'],
        'git_file': REL + 'REVIEW-X1207H.html',
        'article': {'file': REL + 'ARTICLE-BEFORE-X1207H.md', 'sha256': sha},
        'whole': {'file': REL + 'ARTICLE-BEFORE-X1207H.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + LANE + 'HUMANIZED-SO-FAR.md'},
        'types': {'in': {'label': 'In now, from your answers',
                         'about': 'Your answer of 7 December, already in the article: the old text and yours.'}},
        'suggestions': cards,
    }
    # what the cards say goes in is what is in the article now, block for block
    want = [b['text'] for b in sr.blocks(NOW, whole=True)]
    got = {e['block']: e['after'] for c in cards for e in c['edits']}
    have = []
    for b in bl:
        t = got.get(b['i'], b['text'])
        have += [x for x in t.split('\n\n') if x] if t else []
    assert [x for x in want if x] == have, next((w[:80], h[:80]) for w, h in zip(want, have) if w != h)
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1207H.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, OLD, bl)
    (HERE / 'REVIEW-X1207H.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1207H.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    print('ok', len(cards), 'cards', sum(len(c['edits']) for c in cards), 'edits')
    return 0


if __name__ == '__main__':
    sys.exit(main())
