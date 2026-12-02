"""The cards page of the turn of his message of 2026-12-02 18:50 UTC (his answers on W-P30 and W-P35): one teaching card,
for his Unlock paragraph (P39), whose tries are spent with none better than his version (R-stuck-paragraph). Its box
holds the paragraph as the article has it and my best tested try.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/build_cards_x1202b.py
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
sys.path.insert(0, str(HERE))
import suggestion_review as sr  # noqa: E402
import texts_x1201a as T  # noqa: E402

BRANCH = 'claude/community-joel-1018'
BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/%s/' % BRANCH
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1201a/'
MD = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
PG = 'https://www.pangram.com/history/'
P39 = [('yours as it stands, Human Medium / High / Medium', 'c93a5329-1a0e-4bd0-8348-b41f151cd825'),
       ('a, 28% AI', '3f1f488c-50f1-41df-892d-573a78a6ba01'), ('b, Human Low / High / Medium / Low', '2fb6a59b-7852-42e1-b598-f01951f5a2d6'),
       ('c, 33% AI', '998df707-e5dc-42a3-b35a-7ad0bff756cd'), ('m, my best: High / Medium / Low', 'c9496cdf-271e-4fb6-ab2e-ff9b759d8fc1'),
       ('n, 32% AI', 'c5944994-164e-4427-b255-9841bdce4371'), ('o, 64% AI', '495b0516-a357-4bb6-8f10-c7650d553ad5'),
       ('p, High / Low / Low', '94983d0d-d027-4db7-a318-14b68426bb93'), ('r, 31% AI', '1bb6728e-a441-4ff6-ae4a-7516b2708041'),
       ('writer A, 49% AI', 'e09700d0-1cac-49ab-9a8f-72344c51f41e'), ('writer B, 100% AI', 'f16eaf1c-827d-4fc5-9258-596b93f7872c'),
       ('writer C, 10% AI', '597b6241-1879-4a3f-9f09-312b3353845a'), ('your question first, Medium / Low', '2093980a-144b-466c-bd4f-9f1e6e0ac752')]


def links(lst):
    return ', '.join('[%s](%s%s)' % (n, PG, u) for n, u in lst)


def main():
    bl = sr.blocks(MD, whole=True)

    def blk(start):
        (i,) = [b['i'] for b in bl if b['text'].startswith(start)]
        return i, bl[i]['text']
    i39, now39 = blk('The Fix (The Unlock): DeltaFosB does fade on its own')
    best39 = now39.replace('keep making more. Along with', 'keep making more, so along with')
    assert best39 != now39
    c39 = {
        'id': 'W-P39', 'type': 'teach', 'advice': 'approve', 'approve_label': 'use my best try anyway',
        'title': 'Your Unlock paragraph: thirteen checks, none better than yours',
        'whose': 'his own: his version of the Unlock paragraph on card SC-50 (8 November), with my citation links',
        'spans': [{'block': i39, 'start': 0, 'end': len(now39)}],
        'edits': [{'block': i39, 'before': now39, 'after': best39}],
        'what': ('DeltaFosB fades on its own but slowly, and the same fears keep making more; so, along with therapy and '
                 'the supplements, we use psychedelics and iboga; what each did in animals (GDNF in rats, new connections '
                 'in mice for a month); and that nobody has tested whether they loosen DeltaFosB, though they help with '
                 'addictions, where DeltaFosB plays a role. My best try only joins your first two sentences with ", so".'),
        'why': ('Your version reads all Human, but its first sentence (19 words) and its last (26) read Medium, the middle '
                'High. Twelve tries didn\'t beat it. Joining your first two sentences made the first window High, but '
                'every change to your last sentence then read Low or AI, and the same untouched sentences flipped between '
                'High and AI from one try to the next. With your D-serine fix in its brief, a fresh writer\'s three '
                'versions read worse, and so did opening on the reader\'s question ("So what can we do about '
                'DeltaFosB?"). I don\'t know what the two Medium sentences need, and they\'re your words. A fresh read '
                'against your fixes found three things you may want to change while you\'re in it: the two animal '
                'findings aren\'t tied to DeltaFosB in words, so a reader can\'t tell why they\'re here (the tie would '
                'be a claim, so it\'s yours to make, something like new connections being what DeltaFosB keeps from '
                'forming); "either" and then "these" point at different sets (iboga and psilocybin, then all the System '
                'Reformats?); and "(Psychedelics and Iboga)" sets iboga beside the psychedelics as if it weren\'t one.'),
        'reading': ('Yours: [Human, Medium (19 words) / High (35) / Medium (26)](%s%s). My best: [Human, High (35) / '
                    'Medium (35) / Low (26)](%s%s).' % (PG, P39[0][1], PG, P39[4][1])),
        'tested': 'Thirteen checks: %s.' % links(P39),
        'stays': ('Every fact and link: slowly, therapy and the supplements, the System Reformats, He 2005, Shao 2021, '
                  'and the addiction link.'),
        'deciding': ('Your own edit of the two Medium sentences, or keeping it as it is (all Human), or my best try (its '
                     'first window High, but a Low one at the end).'),
        'advice_note': ('Revise if you can see what the first and last sentences need; it\'s what I could learn the most '
                        'from. If not, Reject keeps yours as it is, which I\'d do: my best has a Low window where yours has '
                        'Medium, so it isn\'t better, only different.'),
        'ask_because': 'his words: the paragraph is his version, and its tries are spent with none better',
        'found_by': 'The humanizing pass of Part 1, C. The "Hardened" Circuit; the checks in your Pangram account'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261202-x1202b',
        'title': 'Neuro De-Armoring Cards, 2 December (2): your Unlock paragraph',
        'intro': ['Your D-serine paragraph and your conflict warning are in. With them in its brief, a fresh writer\'s '
                  'Governor paragraph read Human High by itself and with your warning after it, so that one went in too. '
                  'One paragraph is left that I can\'t get to High: your Unlock paragraph in section C. It reads all '
                  'Human; two of its sentences read Medium.',
                  'Revise opens the paragraph for your version. No compound, dose, unit or timing changes.'],
        'git_file': REL + 'REVIEW-X1202B.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1202B.md'},
        'types': {'teach': {'label': 'For you to teach me',
                            'about': 'A text whose Pangram tries are spent below High: my best tested version, what each '
                                     'read, and room for yours.'}},
        'suggestions': [c39],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1202B.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1202B.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1202B.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    out = ['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]
    for c, i, now, best in ((c39, i39, now39, best39),):
        out += ['## %s: %s' % (c['id'], c['title']), '', '*At %s*' % sr.where(bl, i), '', '**As it stands:**', '',
                '> ' + now, '', '**My best try, as it would read:**', '', '> ' + best, '',
                '**What it says:** %s' % c['what'], '', '**Why I\'m asking:** %s' % c['why'], '',
                '**Where it reads:** %s' % c['reading'], '', '**Tried:** %s' % c['tested'], '',
                '**What stays:** %s' % c['stays'], '', '**You\'re deciding:** %s' % c['deciding'], '',
                '**My advice:** %s' % c['advice_note'], '']
    (HERE / 'REVIEW-X1202B.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok', i39)
    return 0


if __name__ == '__main__':
    sys.exit(main())
