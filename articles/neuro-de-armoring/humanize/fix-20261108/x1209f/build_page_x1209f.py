"""The page of 2026-12-09 (x1209f), after the potassium caution moved: the whole article as it stands, no
open cards.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209f/build_page_x1209f.py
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
import suggestion_review as sr  # noqa: E402
PG = 'https://www.pangram.com/history/'
BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/main/'
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1209f/'
MD = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')


def L(u, label):
    return '[%s](%s%s)' % (label, PG, u)


def main():
    bl = sr.blocks(MD, whole=True)
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261209-x1209f',
        'title': 'Neuro De-Armoring, 9 December: the potassium caution moved; no open cards',
        'intro': ['The whole article as it stands. In the critical medical disclaimer, my potassium caution now comes after '
                  'the plant medicines, its words unchanged: beside the DMSO caution the two read as a list and pulled each '
                  'other down, and apart they read Human High, as does everything from the start of the article through '
                  'agmatine\'s add-on paragraph (%s, one window of 980 words).' % L('e3c8a1a1-ba98-40e9-ae61-8bd8a484c3e5', 'e3c8a1a1'),
                  'Your agmatine numbness paragraph is in, as you approved it. No cards are open.'],
        'git_file': REL + 'REVIEW-X1209F.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1209F.md'},
        'types': {'teach': {'label': 'For you to teach me',
                            'about': 'A text whose Pangram tries are spent below High: my best tested try, what it reads, and room for yours.'}},
        'suggestions': [],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1209F.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1209F.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1209F.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    (HERE / 'REVIEW-X1209F.md').write_text('\n'.join(['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]) + '\n', encoding='utf-8')
    print('ok, no cards')
    return 0


if __name__ == '__main__':
    sys.exit(main())
