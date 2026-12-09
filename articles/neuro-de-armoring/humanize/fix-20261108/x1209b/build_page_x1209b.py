"""The page of 2026-12-09 (x1209b), after his "continue until you need me" of 00:31 UTC: the whole article as it stands
(6d14f286, my Red Line paragraph R6 in), with one card: his lion's mane first sentence opened on whom it's for (L2).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209b/build_page_x1209b.py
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
import texts_x1209b as T  # noqa: E402

BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/main/'
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1209b/'
MD = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
PG = 'https://www.pangram.com/history/'


def L(u, label='the check'):
    return '[%s](%s%s)' % (label, PG, u)


def main():
    assert MD == T.A
    bl = sr.blocks(MD, whole=True)
    (i,) = [b['i'] for b in bl if b['text'].startswith("I'm not advising lion's mane")]
    t = bl[i]['text']
    a = t.index(T.LMA_S1)
    k1 = {
        'id': 'W-LMA-WHO', 'type': 'yours', 'advice': 'approve', 'approve_label': 'use this sentence',
        'title': 'Your lion\'s mane sentence, opened on whom it\'s for: the warnings around it read Human High',
        'whose': 'his own: his W-LMA-73A version (2026-11-27 19:16 UTC)',
        'spans': [{'block': i, 'start': a, 'end': a + len(T.LMA_S1)}],
        'edits': [{'block': i, 'before': t, 'after': t.replace(T.LMA_S1, T.LMA_S1_L2)}],
        'what': ('The first sentence says first whom it\'s for, anyone taking these herbs for focus or stress or thinking '
                 'about it, then the advice and the reason, the way your fixes brief\'s way 9 goes: what decides whether it '
                 'applies before the finding. "here" says it\'s this protocol I\'m not advising them for. Your second '
                 'sentence stays word for word.'),
        'why': ('After the social-intuition paragraph, your first sentence reads AI Low 37 (%s), and it is the only AI '
                'window in that stretch but one. With this opening, the same stretch reads Human 0%% AI, with one Human '
                'High window of 393 words from the social-intuition paragraph through the agmatine warnings (%s). '
                'Two ties I tried first made it worse: "As for supplements," before your sentence, and a "why it clashes '
                'with the drugs below" on your agmatine intro (%s, %s: about 50%% AI each).' % (
                    L('dc1880f0-ca4c-4bf9-9292-a40a7b8936fd'), L('3b48d1c3-d4ac-48e9-971f-891e02ffb3a7'),
                    L('ff8733f5-c675-4860-903f-5b98a3b0a9e8', 'one'), L('3faa8b75-68c0-4dd3-b9ee-d4822ba9ff9b', 'two'))),
        'reading': 'As it stands, after the paragraph before it: AI Low 37 (%s).' % L('dc1880f0-ca4c-4bf9-9292-a40a7b8936fd'),
        'tested': ('With this sentence, the same stretch: Human 0%% AI; below High only your "I wouldn\'t push through that '
                   'signal ..." (Low 38) and "Also stop if ..." (Medium 24) (%s).' % L('3b48d1c3-d4ac-48e9-971f-891e02ffb3a7')),
        'stays': 'both herbs, "popular herbs for focus and stress", anhedonia with its gloss, sexual dysfunction, "long after they stop taking them", and your whole second sentence.',
        'deciding': ('Whether the advice can be said to the reader who takes or is thinking of taking these herbs. It no '
                     'longer says "even though they\'re popular": "for focus or stress, or you\'re thinking about it" '
                     'carries that. The sweep\'s own part, which starts on this sentence with nothing before it, still '
                     'reads AI 21%% with it (%s): Pangram reads a text\'s first lines without context; in the article it '
                     'follows the social-intuition paragraph, as in the check above.' % L('9356d2a8-de54-4bbc-a706-571aaf78aa65')),
        'advice_note': 'Approve, or revise it.',
        'ask_because': 'it is your own sentence from your W-LMA-73A fix, and you asked me to ask before changing your lines (answer 94)',
        'found_by': 'The article swept again, 9 December (x1209b, checks-1209n to checks-1209q)'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261209-x1209b',
        'title': 'Neuro De-Armoring, 9 December: the whole article reads Human but two parts; one card (your lion\'s mane sentence)',
        'intro': ['The whole article as it stands. In since your last answers: my Red Line paragraph, whose first sentence '
                  'now ties it to the few seconds at a time just before it. Part 1\'s opening went from AI 21%% to Human '
                  '0%% AI with it (%s); your next two sentences read High as you wrote them.' % L('5d67f1f5-d045-41d6-8227-2634ef2fd52b'),
                  'The article swept again in the same fourteen parts: twelve read Human 0% AI (eleven of them in this '
                  'sweep, the Shield last night), the introduction 2.9% (one AI Low window over the DMSO "solvent" '
                  'sentence), and the warnings part 26%, over your lion\'s mane and agmatine paragraphs, which the card '
                  'below lifts when they are read after the paragraph before them. Every part\'s link is in the record '
                  '(x1209b RESULTS).'],
        'git_file': REL + 'REVIEW-X1209B.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1209B.md'},
        'types': {'yours': {'label': 'Written by you', 'about': 'A line you wrote yourself that reads below High in its part: my tested wording to approve, reject or revise.'}},
        'suggestions': [k1],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1209B.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1209B.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1209B.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    out = ['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]
    for c in review['suggestions']:
        now = '\n\n'.join(e['before'] for e in c['edits'])
        new = '\n\n'.join(e['after'] for e in c['edits'] if e['after'])
        out += ['## %s: %s' % (c['id'], c['title']), '', '**As it stands:**', '', '> ' + now, '', '**My best try:**', '', '> ' + new, '',
                '**Pangram on it:** %s' % c['tested'], '', '**What it says:** %s' % c['what'], '', '**Why:** %s' % c['why'], '',
                '**As it stands, Pangram:** %s' % c['reading'], '', '**What stays:** %s' % c['stays'], '',
                '**What you\'re deciding:** %s' % c['deciding'], '', '**My advice:** %s' % c['advice_note'], '']
    (HERE / 'REVIEW-X1209B.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok, 1 card')
    return 0


if __name__ == '__main__':
    sys.exit(main())
