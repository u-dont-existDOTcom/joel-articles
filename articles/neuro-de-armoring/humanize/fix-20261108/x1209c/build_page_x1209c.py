"""The page of 2026-12-09 (x1209c), after his answer of 01:45 UTC to card W-LMA-WHO: the whole article as it stands, his
version in; no open cards.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209c/build_page_x1209c.py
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
REL = LANE + 'fix-20261108/x1209c/'
MD = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')


def L(u, label):
    return '[%s](%s%s)' % (label, PG, u)


def main():
    bl = sr.blocks(MD, whole=True)
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261208-x1209c',
        'title': 'Neuro De-Armoring, 9 December: your lion\'s mane sentence is in; no open cards',
        'intro': ['The whole article as it stands, with your version of the lion\'s mane sentence in ("..., I need to pass '
                  'along a warning, because ..."). After the paragraph before it, your lion\'s mane paragraph and the '
                  'agmatine warnings read inside one Human High window of 518 words (%s). The one AI window left there is '
                  'Low, over your "I wouldn\'t push through that signal ..." in the agmatine numbness paragraph: that is '
                  'next, on a card with my best tested try.' % L('6e27e751-9acb-4bb2-8af4-991c01dcde52', '6e27e751'),
                  'You were right that I should have caught it: I sent the card on Pangram\'s reading without reading the '
                  'sentence as the reader it names. Your fix is now way 65 in your fixes brief ("A condition whose main '
                  'clause doesn\'t answer it"), and a blind writer given it rewrote my sentence so it makes sense (%s). '
                  'No cards are open.' % L('d2e6b42d-e5dc-4273-815c-eea8836b4ae0', 'd2e6b42d')],
        'git_file': REL + 'REVIEW-X1209C.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1209C.md'},
        'types': {'teach': {'label': 'For you to teach me',
                            'about': 'A text whose Pangram tries are spent below High: my best tested try, what it reads, and room for yours.'}},
        'suggestions': [],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1209C.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1209C.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1209C.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    (HERE / 'REVIEW-X1209C.md').write_text('\n'.join(['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]) + '\n', encoding='utf-8')
    print('ok, no cards')
    return 0


if __name__ == '__main__':
    sys.exit(main())
