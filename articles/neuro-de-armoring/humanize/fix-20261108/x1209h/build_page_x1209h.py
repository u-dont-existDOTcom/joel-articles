"""The page of 2026-12-09 (x1209h): the whole article as it stands after the word-for-sense read's fixes, one card,
W-PERRY (his Scenario A credits the visual distraction method to Perry).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209h/build_page_x1209h.py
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
import texts_x1209h as T  # noqa: E402
PG = 'https://www.pangram.com/history/'
BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/main/'
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1209h/'
MD = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')


def L(u, label='the check'):
    return '[%s](%s%s)' % (label, PG, u)


def main():
    assert MD == T.A5, 'the article is at the sense-read fixes'
    bl = sr.blocks(MD, whole=True)
    (i,) = [b['i'] for b in bl if T.PERRY_OLD in b['text']]
    t = bl[i]['text']
    k1 = {
        'id': 'W-PERRY', 'type': 'yours', 'advice': 'approve', 'approve_label': 'use "a"',
        'title': 'Your Scenario A Fix credits the Tetris-style visual method to Perry',
        'whose': 'his own: his Scenario A (x1207f, card 85)',
        'spans': [{'block': i, 'start': t.index('his visual distraction'), 'end': t.index('his visual distraction') + len('his visual distraction approach')}],
        'edits': [{'block': i, 'before': t, 'after': t.replace(T.PERRY_OLD, T.PERRY_NEW)}],
        'what': ('One word: "his visual distraction approach" becomes "a visual distraction approach". The "his" points '
                 'back to Perry, but the visual method (Tetris, or the Color-Path game) comes from the lab behind the '
                 'studies the "Save Button" section cites (James 2015, Holmes 2010); Perry\'s model is to regulate first '
                 'with patterned, rhythmic activity, then relate, then reason, which is your Step 1.'),
        'why': ('A fresh reader of the word-for-sense read flagged it (block 122). Perry\'s own materials and summaries of '
                'his model describe the sequence regulate, relate, reason, with rhythm for the first step, and nothing on '
                'visual interference with memory.'),
        'reading': ('As it stands it reads Human High in its part (%s).' % L('cb5225e9-2987-4872-8628-60579ae06003', 'cb5225e9')),
        'tested': ('With "a", the Symptoms line and this Fix line checked together: one Human High window of 82 words (%s).' % L('a1ef0a6b-7ec1-41ea-9739-16b6ac7f433c', 'a1ef0a6b')),
        'stays': 'every other word, Perry\'s heart rhythm and brainstem regulation approach for Step 1, the pointer to the "Save Button" section.',
        'deciding': 'Whether you meant to credit the visual method to Perry. If you know of Perry using it, reject this.',
        'advice_note': 'Approve.',
        'ask_because': 'it is your own paragraph, and the change takes a claim about a person out of it',
        'found_by': 'The word-for-sense read of 9 December (x1209h/sense-read)'}

    def slip(cid, start, old, new, title, tested, deciding, reading):
        (j,) = [b['i'] for b in bl if b['text'].startswith(start)]
        tx = bl[j]['text']
        assert tx.count(old) == 1, cid
        return {'id': cid, 'type': 'yours', 'advice': 'approve', 'approve_label': 'fix it',
                'title': title, 'whose': 'his own paragraph',
                'spans': [{'block': j, 'start': tx.index(old), 'end': tx.index(old) + len(old)}],
                'edits': [{'block': j, 'before': tx, 'after': tx.replace(old, new)}],
                'what': 'A slip the word-for-sense read found: "%s" for "%s".' % (new, old),
                'why': ('Your rule is that obvious corrections just go in, but the apply gate holds this one: checked by itself, '
                        'the paragraph with the fix reads High except for a line of yours that already read below High there.'),
                'reading': reading,
                'tested': tested, 'stays': 'every other word of the paragraph.', 'deciding': deciding,
                'advice_note': 'Approve.', 'ask_because': 'it is your own paragraph, and the gate needs your yes for it',
                'found_by': 'The word-for-sense read of 9 December (x1209h/sense-read)'}
    k2 = slip('W-SLIP-DCS', 'Why would D-serine make therapy work better?', 'improved outcomes to exposure therapy', 'improved outcomes of exposure therapy',
              'A preposition in your D-serine paragraph', 'With the fix: High 163, and your question "Why would D-serine make therapy work better?" Medium 8 (%s).' % L('81b08cbd-a7c9-42b7-bed1-4866f811d5b7', '81b08cbd'),
              'Only whether "of" says what you meant.',
              'As it stands, in its part: your "Because the learning ..." Medium 14, the rest High (%s).' % L('710633a0-e4be-47f4-a385-ef36e3cf270a', '710633a0'))
    k3 = slip('W-SLIP-NAC', 'NAC (N-acetylcysteine) helps glutamate storms', 'helps glutamate storms', 'helps with glutamate storms',
              'A missing "with" in your NAC line', 'With the fix and your sprouts lines after it: the NAC line High 36, your sprouts lines Medium 9 and Low 16 in this short check (%s; in the Shield part they read High).' % L('3647f5dd-c615-412e-8393-dc44ad574d81', '3647f5dd'),
              'Only whether "helps with" says what you meant ("helps glutamate storms" says it makes them worse).',
              'As it stands, the Shield part reads one Human High window (%s).' % L('465e9c37-6c03-4894-9d8b-a3626e3150fe', '465e9c37'))
    k4 = slip('W-SLIP-WHETHER', 'Agmatine with psychedelics is more complicated', "I can't say to take it with them or not", "I can't say whether to take it with them or not",
              'A missing "whether" in your agmatine-and-psychedelics paragraph', 'With the fix: High 116, your "Everyone\'s different." Medium 3 (%s).' % L('1b752c3d-26ce-4598-b0ec-d92b3121d98e', '1b752c3d'),
              'Only whether "whether" says what you meant.',
              'As it stands, in its part: your "Everyone\'s different." Medium 3, the rest High (%s).' % L('69bec4a8-da8b-4228-b548-fa2c09cc61b1', '69bec4a8'))
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261209-x1209h',
        'title': 'Neuro De-Armoring, 9 December: four cards (Perry in your Scenario A, three slips in your paragraphs)',
        'intro': ['The whole article as it stands: your UMP fix in, and the slips from the word-for-sense read fixed. '
                  'Four cards, all in your own words: who the visual distraction method comes from, and three slips the apply gate won\'t let in without your yes.'],
        'git_file': REL + 'REVIEW-X1209H.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1209H.md'},
        'types': {'yours': {'label': 'Written by you', 'about': 'A line you wrote yourself: my change to approve, reject or revise.'}},
        'suggestions': [k1, k2, k3, k4],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1209H.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1209H.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1209H.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    out = ['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]
    for c in review['suggestions']:
        now = '\n\n'.join(e['before'] for e in c['edits'])
        new = '\n\n'.join(e['after'] for e in c['edits'] if e['after'])
        out += ['## %s: %s' % (c['id'], c['title']), '', '**As it stands:**', '', '> ' + now, '', '**My change:**', '', '> ' + new, '',
                '**Pangram on it:** %s' % c['tested'], '', '**What it says:** %s' % c['what'], '', '**Why:** %s' % c['why'], '',
                '**As it stands, Pangram:** %s' % c['reading'], '', '**What stays:** %s' % c['stays'], '',
                '**What you\'re deciding:** %s' % c['deciding'], '', '**My advice:** %s' % c['advice_note'], '']
    (HERE / 'REVIEW-X1209H.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok, 4 cards')
    return 0


if __name__ == '__main__':
    sys.exit(main())
