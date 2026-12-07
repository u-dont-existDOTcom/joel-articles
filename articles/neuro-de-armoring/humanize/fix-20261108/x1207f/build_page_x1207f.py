"""The whole article as it stands after his answers of 2026-12-07 21:32 UTC, with each change of this round marked
where it went, for him to read in context. Joel, 2026-12-07 21:32 UTC: "i also don't know why you aren't showing me the
cards in context of the whole article, i was telling same thing to bad trips lane. it used to do that."

Every change here is his (85, 86, 87a and his Systema link), already in HUMANIZED-SO-FAR.md through the owner path
(apply_x1207f.py); the cards come marked as his approved answers, so nothing is waiting on him. The page is built on
the article as it was before this round (ARTICLE-BEFORE-X1207F.md), so each card can show the old text and the new.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1207f/build_page_x1207f.py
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
REL = LANE + 'fix-20261108/x1207f/'
OLD = (HERE / 'ARTICLE-BEFORE-X1207F.md').read_text(encoding='utf-8')
NOW = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
PG = 'https://www.pangram.com/history/'
AT = '2026-12-07T21:32:00Z'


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
    for a in json.load(open(HERE / 'APPLIED-X1207F.json'))['runs'][0]['applied']:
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
        card('IN-85', ['sa', 'p46'], 'Scenario A: your version (85)',
             'Your Scenario A as you sent it: the stuff that didn\'t belong taken out, merged, the cause of the '
             'symptoms said, both of Perry\'s approaches in one "The Fix" sentence, PS back as something that helps '
             'in the moment, and your Systema line. The jamming game\'s step number now matches your steps.',
             'You fixed it: Human High in one window.',
             'Every step, the 90 BPM line, Tetris and the Color-Path game.',
             'Your version reads Human High, one window ([the check](%sef829e3e-a4a0-4415-8eaa-0457d5b6a94f)).' % PG,
             'his, question 85 (ef829e3e)'),
        card('IN-86', ['agm'], 'Agmatine: your two paragraphs (86)',
             'Your agmatine paragraphs as you sent them: each instruction written out for the reader, the doubled '
             'instructions cut, split in two.',
             'You fixed it: Human High in one window.',
             'The dose, the 1g ceiling, the D-Serine and blood pressure warnings.',
             'Your version reads Human High, one window ([the check](%scc8635db-9123-48d4-87ae-755c493f1688)).' % PG,
             'his, question 86 (cc8635db)'),
        card('IN-87', ['t87'], 'The agmatine add-on line (87a)',
             'The add-on line in the form you picked in 87.', 'Your answer 87a.',
             'The link to the Glutamate Shield and the warning.', 'A one-line change, not checked alone.',
             'his choice, question 87 (87a)'),
        card('IN-SYS', ['sys'], 'Your Systema link where a reader needs to calm down',
             'A plain link to your Systema page in the four places the article asks a reader to slow down or calm '
             'down: the heart-rate step, the slow-breathing practice, the anxiety line, and the rescue line.',
             'You asked: "i\'d like to add that anywhere people need to relax (just a simple link is fine no need to '
             'explain it again)".',
             'Every sentence around each link.', 'Links only, not checked alone.',
             'his instruction, 7 December 21:32'),
    ]
    for c in cards[2:]:
        c.pop('tested')
    cards[3]['keep_ack'] = ('your instruction of 7 December 21:32 adds your Systema link to this line; your words '
                            '"something like 30 seconds" and "20 times a day" stay as they are')
    sha = hashlib.sha256(OLD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-article-20261207-x1207f',
        'title': 'Neuro De-Armoring, 7 December: the whole article with your answers in',
        'intro': ['The whole article, with what went in from your answers marked where it went: your Scenario A (85), '
                  'your agmatine paragraphs (86), 87a, and your Systema link in four places. Each card shows the old '
                  'text and yours, already approved, since they\'re your answers; nothing here waits on you.',
                  'No questions are open this round. From now on, every question comes to you as a card on this page, '
                  'in the whole article.'],
        'git_file': REL + 'REVIEW-X1207F.html',
        'article': {'file': REL + 'ARTICLE-BEFORE-X1207F.md', 'sha256': sha},
        'whole': {'file': REL + 'ARTICLE-BEFORE-X1207F.md', 'sha256': sha},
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
    (HERE / 'REVIEW-X1207F.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, OLD, bl)
    (HERE / 'REVIEW-X1207F.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1207F.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    print('ok', len(cards), 'cards', sum(len(c['edits']) for c in cards), 'edits')
    return 0


if __name__ == '__main__':
    sys.exit(main())
