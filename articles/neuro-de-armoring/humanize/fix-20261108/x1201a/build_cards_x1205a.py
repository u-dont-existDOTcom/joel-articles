"""The cards page of the turn of his answers of 2026-12-05 01:57 UTC: one card. His new P51 says how you feel can't tell
high cortisol from low, so P54 ("Either one means PS is the wrong tool") and P55 (the rule of thumb: go by how you
feel) no longer hold. They become one paragraph; the change is mine and changes what's said, so it asks
(AGENTS.md, E348). One best try and its reading first (lesson neuro-2026-12-03a). The try was written the new way
(lesson neuro-2026-12-05a): a reader taught with his 16 fixed pairs failed my first draft and wrote v2, and v5b came
from it.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/build_cards_x1205a.py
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
    best = json.loads((HERE / 'checks-1205l' / 'IN.json').read_text(encoding='utf-8'))['p54-v9']['text']
    i54, now54 = blk('Either one means PS is the wrong tool')
    i55, now55 = blk('The rule of thumb if you can\'t test')
    c54 = {
        'id': 'W-P54', 'type': 'science', 'advice': 'approve', 'approve_label': 'use the change',
        'title': 'After your new catch: what to do, now that how you feel can\'t tell high from low',
        'whose': 'model text (the post)',
        'spans': [{'block': i54, 'start': 0, 'end': len(now54)}, {'block': i55, 'start': 0, 'end': len(now55)}],
        'edits': [{'block': i54, 'before': now54, 'after': best}, {'block': i55, 'before': now55, 'after': ''}],
        'what': ('The two paragraphs after your catch become one: test first if you can (that answers your catch\'s '
                 'question), and if you can\'t, try PS and stop at the low-cortisol signs, see a doctor if they stay, '
                 'and don\'t raise the dose to get past them.'),
        'why': ('Your new catch paragraph makes both of them wrong. "Either one means PS is the wrong tool" now points at '
                'both your lists, the high signs too. The rule of thumb says to go by how you feel (wired and tired '
                'means high, flat means low), which your research says doesn\'t work. The doctor line is new: the low '
                'signs are signs of a real adrenal problem, which PS is unlikely to cause by itself.'),
        'reading': 'As it stands: P54 AI High, AI Medium ([the check](%sc3063b96-a593-438d-a97a-44ea510eca2c)).' % PG,
        'tested': ('The suggestion is Human High, one window ([the check](%se8f988ea-2fc3-49ac-8f9f-2cf83114fa7b)), '
                   'and Human High after your catch too ([the check](%s2e6e8f09-9741-4756-89f4-8196ba74eeda)). It '
                   'passed on the eleventh of 22 versions and kept passing with its dose reason fixed.' % (PG, PG)),
        'stays': 'The 4-point salivary test, stopping at the low signs, and not raising the dose.',
        'deciding': ('Whether the rule of thumb goes and the doctor line comes in, and one question about your catch. '
                     'A blind writer checking the science found that in the main trial (Hellhammer 2014, '
                     'https://pmc.ncbi.nlm.nih.gov/articles/PMC4237891/) PS did nothing to the cortisol of men who '
                     'weren\'t very stressed, and no group went too low; I found no source that PS pushes normal '
                     'cortisol too low. So "PS could push it down too far" in your catch is speculation, and my '
                     'reason for not raising the dose now rests on P49 (the higher doses did nothing). If you\'d '
                     'rather the catch say "if your cortisol isn\'t high, PS probably won\'t do much", this '
                     'paragraph changes too. Also: a reader taught with your fixes flagged "Don\'t take them for '
                     'stress" (it can read as taking the pills) and the doctor step tucked onto the dose sentence; '
                     'every wording that fixed those read AI.'),
        'advice_note': 'Approve, or Revise if you\'d say the stress part your way; that\'s the part I\'d learn most from.',
        'ask_because': 'the meaning changes: the rule of thumb is cut and a doctor line is added, both mine',
        'found_by': 'Putting your W-P51 version in (5 December)'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261205-x1205a',
        'title': 'Neuro De-Armoring Cards, 5 December: the paragraph after your new catch',
        'intro': ['Your two versions are in, with your typo fixed ("can have") and the two Endocrine Society guidelines '
                  'linked on the words that carry those claims. Your catch makes the two paragraphs after it wrong, so this card fixes them.',
                  'No compound, dose, unit or timing changes.'],
        'git_file': REL + 'REVIEW-X1205A.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1205A.md'},
        'types': {'science': {'label': 'A point that no longer holds',
                              'about': 'Model text your own change made wrong: my tested fix and what it reads.'}},
        'suggestions': [c54],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1205A.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1205A.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1205A.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    now = '\n\n'.join([now54, now55])
    out = ['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]
    out += ['## %s: %s' % (c54['id'], c54['title']), '', '*At %s*' % sr.where(bl, i54), '', '**As it stands:**', '',
            '> ' + now.replace('\n\n', '\n>\n> '), '', '**Here\'s my best try:**', '', '> ' + best, '',
            '**Pangram on the suggestion:** %s' % c54['tested'], '', '**What it says:** %s' % c54['what'], '',
            '**Why:** %s' % c54['why'], '', '**As it stands, Pangram:** %s' % c54['reading'], '',
            '**What stays:** %s' % c54['stays'], '', '**What you\'re deciding:** %s' % c54['deciding'], '', '**My advice:** %s' % c54['advice_note'], '']
    (HERE / 'REVIEW-X1205A.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok', i54, i55)
    return 0


if __name__ == '__main__':
    sys.exit(main())
