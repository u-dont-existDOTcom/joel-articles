"""The cards page of the turn of his answers of 2026-12-05 01:57 UTC: one card. His new P51 says how you feel can't tell
high cortisol from low, so P54 ("Either one means PS is the wrong tool") and P55 (the rule of thumb: go by how you
feel) no longer hold. They become one paragraph; the change is mine and changes what's said, so it asks
(AGENTS.md, E348). One best try and its reading first (lesson neuro-2026-12-03a). The try was written the new way
(lesson neuro-2026-12-05a): a reader taught with his 16 fixed pairs failed my first draft and wrote v2, and v5b came
from it.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/build_cards_x1205b.py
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
    Q = json.loads((HERE / 'checks-1205q' / 'IN.json').read_text(encoding='utf-8'))
    R = json.loads((HERE / 'checks-1205r' / 'IN.json').read_text(encoding='utf-8'))
    catch = Q['c4a']['text'].replace('(Hellhammer, et al, 2014)',
                                     '([Hellhammer, et al, 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4237891/))')
    nxt = (R['n5b']['text']
           .replace('the signs of very low cortisol', '[the signs of very low cortisol](https://pmc.ncbi.nlm.nih.gov/articles/PMC4880116/)')
           .replace('Signs of very high cortisol', '[Signs of very high cortisol](https://pmc.ncbi.nlm.nih.gov/articles/PMC2386281/)'))
    assert catch.count('](') == 1 and nxt.count('](') == 2
    best = catch + '\n\n' + nxt
    i51, now51 = blk('\u26a0\ufe0f The catch, again: what if')
    i54, now54 = blk('Either one means PS is the wrong tool')
    i55, now55 = blk('The rule of thumb if you can\'t test')
    c54 = {
        'id': 'W-P51b', 'type': 'science', 'advice': 'approve', 'approve_label': 'use the change',
        'title': 'Your catch, after question 75: what PS does if your cortisol isn\'t high',
        'whose': 'his own (his W-P51 version of 5 December), and model text after it',
        'spans': [{'block': i51, 'start': 0, 'end': len(now51)}, {'block': i54, 'start': 0, 'end': len(now54)},
                  {'block': i55, 'start': 0, 'end': len(now55)}],
        'edits': [{'block': i51, 'before': now51, 'after': catch}, {'block': i54, 'before': now54, 'after': nxt},
                  {'block': i55, 'before': now55, 'after': ''}],
        'what': ('Your catch keeps its question and answers it with the trial: if your cortisol isn\'t high, PS '
                 'probably won\'t do much, and nobody\'s went too low. Then the flat feeling your research says can\'t '
                 'be ruled out, and what to do. The next paragraph says only a test tells high from low, and keeps your '
                 'list of signs whole, as signs of adrenal disease: see a doctor.'),
        'why': ('Your answer to question 75. "PS could push it down too far" has no source: in the main trial PS did '
                'nothing to the cortisol of men who weren\'t very stressed. Your research adds that the trials mostly '
                'didn\'t measure flattening, and that in healthy people no symptom tells high cortisol from low. This '
                'replaces yesterday\'s card W-P54, whose paragraph rested on the old catch.'),
        'reading': 'As it stands: your catch Human High by itself; P54 after it AI High, AI Medium ([the check](%sc3063b96-a593-438d-a97a-44ea510eca2c)).' % PG,
        'tested': ('The suggestion is Human High: the catch in one window ([the check](%sdabd47ed-b2f1-44c8-bd60-f8f6f6ba7af0)), '
                   'the next paragraph in one window ([the check](%s91eeb9b8-8ea8-4a56-81cf-adb866b1a08c)), and both '
                   'together ([the check](%s2ec77244-4105-416a-aa9d-648baeed6b70)). It passed on the fifth round, and '
                   'a reader taught with your fixes passed it before you saw it.' % (PG, PG, PG)),
        'stays': 'Your question, your list of signs word for word with its two guideline links, the 4-point test, and not raising the dose.',
        'deciding': ('Whether your catch says this instead. I couldn\'t find the forum report your research mentions '
                     '(PS worsening anhedonia above about 200 mg), so the paragraph says only what the trials didn\'t '
                     'measure, with no anecdote.'),
        'advice_note': 'Approve. Revise if you\'d put the flat-feeling part your way.',
        'ask_because': 'his words and the meaning change: his catch is rewritten after his answer to question 75',
        'found_by': 'Question 75 (5 December)'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261205-x1205b',
        'title': 'Neuro De-Armoring Cards, 5 December (2): your catch after question 75',
        'intro': ['Your answer 74a is noted: six more cards made this way. After your answer to 75, this card rewrites your '
                  'catch and the paragraph after it, and replaces yesterday\'s card W-P54.',
                  'No compound, dose, unit or timing changes.'],
        'git_file': REL + 'REVIEW-X1205B.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1205B.md'},
        'types': {'science': {'label': 'A point that no longer holds',
                              'about': 'Model text your own change made wrong: my tested fix and what it reads.'}},
        'suggestions': [c54],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1205B.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1205B.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1205B.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    now = '\n\n'.join([now51, now54, now55])
    out = ['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]
    out += ['## %s: %s' % (c54['id'], c54['title']), '', '*At %s*' % sr.where(bl, i51), '', '**As it stands:**', '',
            '> ' + now.replace('\n\n', '\n>\n> '), '', '**Here\'s my best try:**', '', '> ' + best.replace('\n\n', '\n>\n> '), '',
            '**Pangram on the suggestion:** %s' % c54['tested'], '', '**What it says:** %s' % c54['what'], '',
            '**Why:** %s' % c54['why'], '', '**As it stands, Pangram:** %s' % c54['reading'], '',
            '**What stays:** %s' % c54['stays'], '', '**What you\'re deciding:** %s' % c54['deciding'], '', '**My advice:** %s' % c54['advice_note'], '']
    (HERE / 'REVIEW-X1205B.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok', i51, i54, i55)
    return 0


if __name__ == '__main__':
    sys.exit(main())
