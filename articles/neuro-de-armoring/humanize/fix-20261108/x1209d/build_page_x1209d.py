"""The page of 2026-12-09 (x1209d): the whole article as it stands, one card, W-AGM-NUMB (his agmatine numbness
paragraph with my best tested try, T9).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209d/build_page_x1209d.py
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
import texts_x1209d as T  # noqa: E402
PG = 'https://www.pangram.com/history/'
BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/main/'
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1209d/'
MD = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')


def L(u, label='the check'):
    return '[%s](%s%s)' % (label, PG, u)


def main():
    assert MD == T.A
    bl = sr.blocks(MD, whole=True)
    (i,) = [b['i'] for b in bl if b['text'].startswith('Agmatine can leave some folks flat and numb')]
    t = bl[i]['text']
    assert t == T.NUMB, 'the block is the paragraph as the article has it'
    k1 = {
        'id': 'W-AGM-NUMB', 'type': 'yours', 'advice': 'approve', 'approve_label': 'use this paragraph',
        'title': 'Your agmatine numbness paragraph, with the reader\'s first thought answered: the whole warnings stretch reads Human High',
        'whose': 'his own: his x1123c version of the agmatine stop-signs paragraph',
        'spans': [{'block': i, 'start': 0, 'end': len(t)}],
        'edits': [{'block': i, 'before': t, 'after': T.TRIES['T9']}],
        'what': ('Your second sentence, "I wouldn\'t push through that signal", said the first sentence\'s "stop it right '
                 'away" again; what it adds is the reason, and the reason answers a thought the paragraph never named: that '
                 'a side effect felt at first passes once your body gets used to a supplement. So the sentence now names '
                 'that thought and answers it with your "I wouldn\'t push through it" and your reason. Three words a reader '
                 'could take two ways are said plainly: "numb" as "emotionally ... numb" (not a body sensation), "after they '
                 'quit" as "after they stopped taking agmatine" (in a protocol on addiction, "quit" reads as quitting a '
                 'drug), and one word for the symptom ("the flatness" and "the numbness" read as two things). Dizziness gets '
                 'your own reason from the Glutamate Shield\'s agmatine paragraph ("it could lower that even more"), as "(it can lower your blood pressure)".'),
        'why': ('In the stretch from Boring Love through the agmatine warnings, your paragraph read AI Low 38 over "I '
                'wouldn\'t push through that signal ..." and Low 24 over "Also stop if ..." (%s). Each step above was '
                'checked in that same stretch: naming the reader\'s thought took the AI window off (%s, 0%% AI); '
                '"emotionally" and "stopped taking it" put your first sentence inside the High window (%s); one word for '
                'the symptom put the second there too (%s); the blood-pressure reason put the last (%s: one Human High '
                'window of 592 words from the Exciting Love sentence to the end of this paragraph). What made it worse: '
                'your last sentence said as "does the opposite" (%s, AI Low 28), or as "the opposite of the brake it\'s '
                'meant to be" (%s, AI High 35), and the order said once inside the if-sentence (%s, AI Medium 86).' % (
                    L('6e27e751-9acb-4bb2-8af4-991c01dcde52', '6e27e751'), L('03d901b9-fca7-4e37-a378-5166dc5e895d', '03d901b9'),
                    L('26bc9dff-6595-4c79-9bf7-b6af4364f9a3', '26bc9dff'), L('9dc46ece-5509-495c-ae4c-829d1a22ca01', '9dc46ece'),
                    L('d0abcb87-39e2-401c-bd3b-725fed6da344', 'd0abcb87'), L('8a984e34-821d-4d65-be34-1b37f815215e', '8a984e34'),
                    L('4917f4e9-b301-4beb-b3ca-b0ec4ff00aa9', '4917f4e9'), L('820a6f98-a5f5-4147-9394-e03c3563695a', '820a6f98'))),
        'reading': ('As it stands, after the paragraphs before it: AI Low 38 over your second sentence, Human Low 24 over '
                    'your last (%s).' % L('6e27e751-9acb-4bb2-8af4-991c01dcde52')),
        'tested': ('With this paragraph, the same stretch: Human 0%% AI, one Human High window of 592 words; below High only '
                   'its first sentence, "My rule for now ...", Medium 24, where the check starts with nothing before it '
                   '(%s).' % L('d0abcb87-39e2-401c-bd3b-725fed6da344')),
        'stays': ('every stop sign (flatter or more depressed, wound up, irritable, can\'t sleep, dizziness, palpitations, '
                  'nausea, loose stools, stronger cravings), "stop it right away", the online reports against the human '
                  'studies\' stomach problems, your "I wouldn\'t push through it" and "a few people say ... hung on for weeks".'),
        'deciding': ('Whether these words still say what you meant. Two things only you can say: whether "emotionally flat '
                     'and numb" is the numbness you meant, and whether the blood-pressure reason belongs beside dizziness '
                     'here as well as in the Glutamate Shield. "Stronger cravings" stays as you wrote it: "stronger drug cravings" read '
                     'worse (%s), and I don\'t know which cravings you meant.' % L('4e298a5e-06c6-44f1-a124-31e0d7f4e1ac', '4e298a5e')),
        'advice_note': 'Approve, or revise it.',
        'ask_because': 'it is your own paragraph (x1123c), and you asked me to ask before changing your lines (answer 94)',
        'found_by': 'The warnings part checked across its boundary, 9 December (x1209c and x1209d, checks-1209s to checks-1209w)'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261209-x1209d',
        'title': 'Neuro De-Armoring, 9 December: one card (your agmatine numbness paragraph)',
        'intro': ['The whole article as it stands, your lion\'s mane sentence in. One card: your agmatine numbness paragraph, '
                  'the last window below High in the warnings, with my best tested try. With it, the stretch from the '
                  'Boring Love paragraph through the agmatine warnings reads as one Human High window but for the first '
                  'sentence where the check starts (%s).' % L('d0abcb87-39e2-401c-bd3b-725fed6da344', 'd0abcb87')],
        'git_file': REL + 'REVIEW-X1209D.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1209D.md'},
        'types': {'yours': {'label': 'Written by you', 'about': 'A line you wrote yourself that reads below High in its part: my tested wording to approve, reject or revise.'}},
        'suggestions': [k1],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1209D.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1209D.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1209D.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    out = ['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]
    for c in review['suggestions']:
        now = '\n\n'.join(e['before'] for e in c['edits'])
        new = '\n\n'.join(e['after'] for e in c['edits'] if e['after'])
        out += ['## %s: %s' % (c['id'], c['title']), '', '**As it stands:**', '', '> ' + now, '', '**My best try:**', '', '> ' + new, '',
                '**Pangram on it:** %s' % c['tested'], '', '**What it says:** %s' % c['what'], '', '**Why:** %s' % c['why'], '',
                '**As it stands, Pangram:** %s' % c['reading'], '', '**What stays:** %s' % c['stays'], '',
                '**What you\'re deciding:** %s' % c['deciding'], '', '**My advice:** %s' % c['advice_note'], '']
    (HERE / 'REVIEW-X1209D.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok, 1 card')
    return 0


if __name__ == '__main__':
    sys.exit(main())
