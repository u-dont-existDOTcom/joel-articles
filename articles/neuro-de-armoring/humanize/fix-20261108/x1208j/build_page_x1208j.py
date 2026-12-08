"""The page of 2026-12-08 (x1208j), after his message of 22:37 UTC ("check the Shield part with the two headings without
their subtitles and my new salt line"): the whole article as it stands (92a3a3e9), with two cards on the Shield. With both,
the whole part reads Human High in one window of 896 words (465e9c37).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1208j/build_page_x1208j.py
"""
import datetime
import hashlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
import suggestion_review as sr  # noqa: E402

BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/main/'
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1208j/'
MD = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
PG = 'https://www.pangram.com/history/'

R1 = 'https://pubmed.ncbi.nlm.nih.gov/31538841/'
R2 = 'https://www.reddit.com/r/POTS/comments/1go5xl1/did_anybody_notice_how_potassium_makes_you/'
R3 = 'https://www.reddit.com/r/Anxietyhelp/comments/1d52hl6/low_potassium_an_issue_for_anyone/'
CORT_HIS = ("Potassium can even ease the mood and behavior problems brought on by corticosteroid drugs. Those drugs act like the "
            "stress hormone cortisol that we've been trying to reduce with this protocol. That was shown by [Pariury, et al, in "
            "2019](%s), in a study of children with leukemia (13 out of 16 showed improvement). This lines up with folks online "
            "saying potassium helped them [feel emotions again](%s) as well as [avoid panic attacks](%s)." % (R1, R2, R3))
CORT_C = ("Potassium can even ease the mood and behavior problems brought on by corticosteroid drugs, which act like the stress "
          "hormone cortisol that we've been trying to reduce with this protocol. That was shown by [Pariury, et al, in "
          "2019](%s), in a study of children with leukemia (13 out of 16 showed improvement). Folks online have noticed "
          "potassium's effect on mood too, saying it helped them [feel emotions again](%s) as well as [avoid panic "
          "attacks](%s)." % (R1, R2, R3))


def plain(s):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)


def L(uuid, label='the check'):
    return '[%s](%s%s)' % (label, PG, uuid)


def main():
    assert MD.count(CORT_HIS) == 1
    bl = sr.blocks(MD, whole=True)

    def blk(start):
        (i,) = [b['i'] for b in bl if b['text'].startswith(start)]
        return i

    def span(i, sub=None):
        t = bl[i]['text']
        if sub is None:
            return {'block': i, 'start': 0, 'end': len(t)}
        a = t.index(sub)
        return {'block': i, 'start': a, 'end': a + len(sub)}

    heads = [('Part 3: The Shield (Flu-Proofing & Voltage Control)', 'Part 3: The Shield'),
             ('Electrolytes (Choose Your Path)', 'Electrolytes')]
    hid = [blk(a) for a, _ in heads]
    k1 = {
        'id': 'W-SHIELD-BARE', 'type': 'headings', 'advice': 'approve', 'approve_label': 'use these headings',
        'title': 'The Shield\'s two headings without their bracketed subtitles: the part reads Human, 0% AI',
        'whose': 'the post\'s headings, in the form you approved on card 95',
        'spans': [span(i) for i in hid],
        'edits': [{'block': i, 'before': bl[i]['text'], 'after': new} for i, (_, new) in zip(hid, heads)],
        'what': ('"Part 3: The Shield" and "Electrolytes", with "(Flu-Proofing & Voltage Control)" and "(Choose Your Path)" '
                 'off. Nothing else changes, my salt line included. The one link to the Electrolytes section (in the '
                 'Strategy A paragraph near the top) moves to its new anchor, .../electrolytes, when the heading goes in.'),
        'why': ('With these two headings the whole part reads Human Written, 0%% AI, and its opening (the headings, my salt '
                'line, the first paragraph of your Science, your Torres sentence) is one Human High window of 117 words '
                '(%s). With the subtitles it read AI 10%%, AI Low over that opening (%s). My shorter salt line didn\'t help: '
                'with it the opening read High but your Science paragraph after it went Medium (%s), so the salt line '
                'stays as it is.' % (L('e925e52f-08d3-4c86-87b0-324286f1348d'), L('3e4ac631-2501-44f9-b518-10651a5372b5'), L('b04e3ddd-378d-47da-a540-1bc2c3a721af'))),
        'reading': 'As they stand, the whole part: AI 10.2%%, AI Low 89 over the opening (%s).' % L('3e4ac631-2501-44f9-b518-10651a5372b5'),
        'tested': ('Without the subtitles, the whole part: Human Written, 0%% AI; left below High only your two sentences '
                   'on card 2, Medium 14 and Medium 19 (%s).' % L('e925e52f-08d3-4c86-87b0-324286f1348d')),
        'stays': '"Part 3: The Shield" and "Electrolytes"; the Glutamate Shield and Nuclear Option headings as you approved them.',
        'deciding': ('Whether the contents can lose what the subtitles said: what the Shield protects against (keto flu and '
                     'your "voltage"), and that the Electrolytes section splits by strategy. The section itself still says '
                     'both. If you\'d rather keep that in the heading in other words, for what a reader looks for in the '
                     'contents, write it in the box and I\'ll check it in the part. If you approve, the other Parts\' '
                     'headings go the same way (THE JAMMER (Acute Symptom Management), THE TIMELINE (The 8-Week Path)), '
                     'each checked in its part.'),
        'advice_note': 'Approve; or revise if the contents should keep what the subtitles said.',
        'ask_because': ('you approved the card that kept these subtitles (95), and a heading\'s wording is yours to pick by '
                        'your heading rule; a link to these sections from another post would break'),
        'found_by': 'The Shield part, 8 December (x1208j, checks-1208ak)'}
    sci = blk('Potassium also helps your brain')
    k2 = {
        'id': 'W-SHIELD-CORT2', 'type': 'yours', 'advice': 'approve', 'approve_label': 'use this wording',
        'title': 'Your corticosteroid and folks-online sentences: Medium in the part; this way the whole part is one Human High window',
        'whose': 'his own: his answer to card 97 (2026-12-08 21:52 UTC, his check a34577f2)',
        'spans': [span(sci, plain(CORT_HIS))],
        'edits': [{'block': sci, 'before': bl[sci]['text'], 'after': bl[sci]['text'].replace(plain(CORT_HIS), plain(CORT_C))}],
        'what': ('Two changes. The cortisol tie goes back inside your first sentence as a clause ("..., which act like the '
                 'stress hormone cortisol ..."), so "That was shown by Pariury" points to potassium easing those problems, '
                 'not to the drugs acting like cortisol. And the folks-online sentence says what they noticed (potassium\'s '
                 'effect on mood) before what they say, in place of "This lines up with".'),
        'why': ('In the part, with card 1\'s headings, your short sentence "Potassium can even ease ... corticosteroid drugs." '
                'reads Medium 14 and your folks-online sentence Medium 19 (%s), though your paragraph reads High by itself '
                '(a34577f2). With this wording the whole part is one Human High window of 896 words (%s), and the paragraph '
                'by itself is High too (%s). Changing only the folks-online line leaves your short sentence Medium 14 (%s), '
                'so both changes are needed. Two other tries read worse: the cortisol point first, all in one long sentence '
                '(AI Low, %s), and the study in a sentence of its own with a colon before what folks say (AI Low, %s).' % (
                    L('e925e52f-08d3-4c86-87b0-324286f1348d'), L('465e9c37-6c03-4894-9d8b-a3626e3150fe'),
                    L('952b068e-3a33-4100-a13e-b322168fb0c0'), L('faeb3fe7-afac-4f4b-801b-db32ff863cc1'),
                    L('dccc5fef-bd1c-4225-a605-7e498750be20'), L('efc344fe-f361-4a1b-839e-b9ea646d66b9'))),
        'reading': 'As it stands, in the part with card 1\'s headings: Medium 14 and Medium 19 (%s).' % L('e925e52f-08d3-4c86-87b0-324286f1348d'),
        'tested': 'This wording in the part with card 1\'s headings: Human Written, 0%% AI, one window, High (%s).' % L('465e9c37-6c03-4894-9d8b-a3626e3150fe'),
        'stays': ('every fact and number, the Pariury, Reddit and Anxietyhelp links on the same words, "feel emotions again" '
                  'and "avoid panic attacks".'),
        'deciding': ('It puts back the clause you split in your answer to card 97, which read High in your own check of the '
                     'paragraph but Medium in the part. Checked only with card 1\'s headings; if you reject card 1, I check '
                     'it again with the subtitles.'),
        'advice_note': 'Approve, or revise it.',
        'ask_because': ('it is your own text from your answer to card 97, and you asked me to ask before changing your lines '
                        '(answer 94); it also undoes your split'),
        'found_by': 'The Shield part, 8 December (x1208j, checks-1208al to checks-1208ao)'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261208-x1208j',
        'title': 'Neuro De-Armoring, 8 December: two cards on the Shield (headings without subtitles; your corticosteroid sentences)',
        'intro': ['The whole article as it stands (nothing applied since the last page). With both cards the Shield part '
                  '(its heading to your agmatine dose, about 860 words) reads Human Written, 0%% AI, in one Human High '
                  'window (%s). As it stands it reads AI 10%% (%s).' % (L('465e9c37-6c03-4894-9d8b-a3626e3150fe'), L('3e4ac631-2501-44f9-b518-10651a5372b5')),
                  'My shorter salt line is not on a card: without the subtitles the opening reads High with the salt line '
                  'as it is (%s), and the shorter one turned your Science paragraph after it Medium (%s).' % (
                      L('e925e52f-08d3-4c86-87b0-324286f1348d'), L('b04e3ddd-378d-47da-a540-1bc2c3a721af'))],
        'git_file': REL + 'REVIEW-X1208J.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1208J.md'},
        'types': {'headings': {'label': 'Headings', 'about': 'The post\'s headings, what they do to the text under them, and my change.'},
                  'yours': {'label': 'Written by you', 'about': 'A line you wrote yourself that reads below High in its ~850-word part: my tested wording to approve, reject or revise.'}},
        'suggestions': [k1, k2],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1208J.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1208J.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1208J.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    out = ['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]
    for c in review['suggestions']:
        out += ['## %s: %s' % (c['id'], c['title']), '']
        now = '\n\n'.join(e['before'] for e in c['edits'])
        new = '\n\n'.join(e['after'] for e in c['edits'] if e['after'])
        out += ['**As it stands:**', '', '> ' + now.replace('\n\n', '\n>\n> '), '', '**My best try:**', '',
                '> ' + new.replace('\n\n', '\n>\n> '), '', '**Pangram on it:** %s' % c['tested'], '',
                '**What it says:** %s' % c['what'], '', '**Why:** %s' % c['why'], '',
                '**As it stands, Pangram:** %s' % c['reading'], '', '**What stays:** %s' % c['stays'], '',
                '**What you\'re deciding:** %s' % c['deciding'], '', '**My advice:** %s' % c['advice_note'], '']
    (HERE / 'REVIEW-X1208J.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok', len(review['suggestions']), 'cards')
    return 0


if __name__ == '__main__':
    sys.exit(main())
