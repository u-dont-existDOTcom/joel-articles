"""The page of 2026-12-08 (x1208k), after his answers of 23:31 UTC to cards W-SHIELD-BARE and W-SHIELD-CORT2: the whole
article as it stands, with both in and the other Parts' headings the same way; no open cards.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1208k/build_page_x1208k.py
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
REL = LANE + 'fix-20261108/x1208k/'
MD = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')


def L(u, label):
    return '[%s](%s%s)' % (label, PG, u)


def main():
    bl = sr.blocks(MD, whole=True)
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261208-x1208k',
        'title': 'Neuro De-Armoring, 8 December: your two Shield answers are in, and the other Parts\' headings; no open cards',
        'intro': ['The whole article as it stands. In since your answers: "Part 3: The Shield" and "Electrolytes" without their '
                  'subtitles, and your potassium paragraph in the wording you approved (the Shield part, one Human High '
                  'window: %s). As the card said, the other Parts\' headings went the same way, each checked in its part: '
                  '"Part 1: The Science" with its five subheadings without their letters A to E (and "(The Fog)" off the '
                  'fourth), "Part 4: The Jammer" and "Part 5: The Timeline"; every link to them is on its new anchor.' % L('465e9c37-6c03-4894-9d8b-a3626e3150fe', '465e9c37'),
                  'Three places in the text named the letters, so each now names its section, links unchanged: "(Part 1 '
                  'below)" for "(A to E below)", "see the "Save Button" section" for "see section E", "see the '
                  '"Hardened" Circuit section" for "see section C" (each Human High: %s, %s, %s).' % (
                      L('6af7b1d7-037a-4881-b123-0dd655387954', '6af7b1d7'), L('b48ca7a4-7a38-4d6e-800b-bc3529440591', 'b48ca7a4'),
                      L('6748fc72-e607-4e73-8333-b9b5becc894f', '6748fc72')),
                  'What the parts read now: Part 5 one Human High window (%s); the Lagging System opening went from AI to '
                  'Human Low (%s, was %s); Part 1\'s opening still reads AI 21%% with or without the old headings (%s), over '
                  'the Metabolic Red Line paragraphs, which is my next work. No cards are open.' % (
                      L('0007073d-19b7-4a18-ba1b-c656bea91048', '0007073d'), L('cc596546-44a6-4b04-8a94-eaea95f00265', 'cc596546'),
                      L('94d423bd-a785-4f94-87e4-cfb28463b873', '94d423bd'), L('07a5ba4b-4734-4324-8a7c-2e92d33dd819', '07a5ba4b'))],
        'git_file': REL + 'REVIEW-X1208K.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1208K.md'},
        'types': {'teach': {'label': 'For you to teach me',
                            'about': 'A text whose Pangram tries are spent below High: my best tested try, what it reads, and room for yours.'}},
        'suggestions': [],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1208K.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1208K.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1208K.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    (HERE / 'REVIEW-X1208K.md').write_text('\n'.join(['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]) + '\n', encoding='utf-8')
    print('ok, no cards')
    return 0


if __name__ == '__main__':
    sys.exit(main())
