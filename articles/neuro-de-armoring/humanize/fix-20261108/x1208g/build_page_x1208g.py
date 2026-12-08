"""The page of 2026-12-08 (x1208g), after his "continue" of 14:59 UTC: the whole article as it stands (my sulforaphane
paragraph v3 in), with three cards on the Shield (part 10 of the x1208e read): its headings, his agmatine dose sentence
and his corticosteroid sentence.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1208g/build_page_x1208g.py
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
import texts_x1208g as T  # noqa: E402

BRANCH = 'claude/community-joel-1018'
BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/%s/' % BRANCH
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1208g/'
MD = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
PG = 'https://www.pangram.com/history/'
P = T.plain


def L(uuid, label='the check'):
    return '[%s](%s%s)' % (label, PG, uuid)


def main():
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

    heads = [('Part 3: THE SHIELD (Flu-Proofing & Voltage Control)', 'Part 3: The Shield (Flu-Proofing & Voltage Control)'),
             ('1. Electrolytes (Choose Your Path)', 'Electrolytes (Choose Your Path)'),
             ('2. The Glutamate Shield (Anxiety):', 'The Glutamate Shield'),
             ('3. The "Nuclear Option" (Ethnobotanical)', 'The "Nuclear Option" (Ethnobotanical)')]
    hid = [blk(a) for a, _ in heads]
    k1 = {
        'id': 'W-SHIELD-HEADS', 'type': 'headings', 'advice': 'approve', 'approve_label': 'use these headings',
        'title': 'The Shield\'s headings: the section numbers and "(Anxiety)" turn the text under them AI',
        'whose': 'model text (the post\'s headings)',
        'spans': [span(i) for i in hid],
        'edits': [{'block': i, 'before': bl[i]['text'], 'after': new} for i, (_, new) in zip(hid, heads)],
        'what': ('The Part 3 heading in title case (your heading rule), and the three subheadings without their numbers, '
                 'with "(Anxiety):" off the Glutamate Shield. Nothing else changes; the five links to these sections '
                 'get their new anchors when the headings go in.'),
        'why': ('The lines under these headings read High by themselves and AI under them. The NAC and sprouts lines you '
                'wrote read AI 100%% under "2. The Glutamate Shield (Anxiety):" (%s), with or without its colon (%s), and Human '
                'High under "The Glutamate Shield" (%s); "(Anxiety)" or "for Anxiety" without the number still read AI '
                '(%s, %s). The part\'s opening (both headings, my salt line, the first sentence of your Science) read AI '
                '100%% (%s) and Human High without the headings (%s). In the whole part, these headings took it from AI '
                '19%% (%s) to AI 10%% (%s): your NAC and sprouts lines, my sulforaphane paragraph and your agmatine opener '
                'now sit in one Human High window of 675 words.' % (
                    L('e429e469-19d1-4f2b-8cd0-35c214dbaaa5'), L('4ff1fedb-f66c-4e35-9b3b-d2a31d4697a5', 'without'),
                    L('a1a11fe9-f637-4517-b00d-1a40658a3e66', 'High'), L('55235136-0c06-4996-ba23-d6f91efebfcd', 'bracket'),
                    L('b569a0f8-acf8-4559-b72a-3465d71c8d56', 'words'), L('d14486d7-8f6e-4bad-88f1-5003c7aadf2b'),
                    L('96397b8c-b3c9-40b0-8e54-23c3da5f0870', 'without'), L('8a75ad4f-7be0-49de-8b86-154c539debed', 'before'),
                    L('7493bf8b-56a4-4997-b0c5-443bee5e3ce2', 'after'))),
        'reading': ('As they stand, the whole part: AI 19%%, AI High over the opening, AI Low over the Glutamate Shield '
                    'heading with your NAC line (%s).' % L('8a75ad4f-7be0-49de-8b86-154c539debed')),
        'tested': ('With these headings, the whole part: AI 10%%, everything from Pariury to your agmatine opener one Human '
                   'High window (%s); the opening still AI High 41 over the headings and my salt line (%s).' % (
                       L('7493bf8b-56a4-4997-b0c5-443bee5e3ce2'), L('a4f42b8b-f227-41bc-8fad-7b64da4c3c9c'))),
        'stays': ('every word of the headings but the numbers and "(Anxiety):"; "The Shield", "Choose Your Path", '
                  '"Flu-Proofing & Voltage Control", "Nuclear Option" and "(Ethnobotanical)" (the number off that one '
                  'too, so the three match; its part reads Human already, not checked with this).'),
        'deciding': ('These four headings as written. The opening still reads AI with them: the same 89 words read High by '
                     'themselves, with the bracketed subtitles kept (no number) or with them off (number kept), so the '
                     'Part 3 heading may need its subtitle said in words, or none. If you\'d rather word the headings '
                     'yourself, for what a reader looks for in the contents, write them in the box. The other Parts\' '
                     'headings (THE SCIENCE, THE JAMMER, THE TIMELINE) have the same shape; I\'d do them the same way '
                     'after your answer here.'),
        'advice_note': 'Approve if the numbers and "(Anxiety)" can go; revise any heading with other words.',
        'ask_because': ('headings are what a reader scans in the contents, and changing them changes their anchors: '
                        'the five links to these sections in this article get fixed with them, but a link to them from '
                        'another post would break, and the wording of a heading is yours to pick by your heading rule'),
        'found_by': 'The Shield part, 8 December (x1208g: minimal pairs mpA to mpN, checks-1208y to checks-1208ac)'}
    agm = blk('Agmatine Sulfate (Optional Trial)')
    k2 = {
        'id': 'W-SHIELD-DOSE', 'type': 'yours', 'advice': 'approve', 'approve_label': 'use my wording',
        'title': 'Your agmatine dose sentence: Low in the part; said as your advice, it reads High',
        'whose': 'his own: the agmatine paragraph as he wrote it (his answer 86, 2026-12-07 21:32 UTC; his check cc8635db)',
        'spans': [span(agm, T.DOSE_OLD)],
        'edits': [{'block': agm, 'before': bl[agm]['text'], 'after': bl[agm]['text'].replace(T.DOSE_OLD, P(T.DOSE2))}],
        'what': ('The same doses, timing, trial and cap, said as your advice ("I\'d start with ..."), the way your zinc and '
                 'L-serine lines say theirs, instead of an order ("Start with") and a permission ("you can get more '
                 'benefit by going up to").'),
        'why': ('In the whole part this sentence reads by itself: AI Low 44 (%s), Human Low 44 with the heading cards '
                '(%s). It\'s your way 58 from the NAC line: a dose said as an order or a permission. With my wording your '
                'paragraph reads Human High in one window (%s), and in the part its window joins the Human High one '
                'before it (%s).' % (L('8a75ad4f-7be0-49de-8b86-154c539debed'), L('7493bf8b-56a4-4997-b0c5-443bee5e3ce2'),
                                     L('fa9ea817-f57a-4032-ae2a-f70e31b4b389'), L('a4f42b8b-f227-41bc-8fad-7b64da4c3c9c'))),
        'reading': 'As it stands, in the part: Human Low 44 (%s).' % L('7493bf8b-56a4-4997-b0c5-443bee5e3ce2'),
        'tested': 'Your paragraph with my wording: Human High 87 (%s).' % L('fa9ea817-f57a-4032-ae2a-f70e31b4b389'),
        'stays': 'every number, the morning-or-early-afternoon timing, the 3-day trial, the "if it clearly cools" condition and the cap.',
        'deciding': ('"don\'t go above that" becomes "I wouldn\'t go above that": still the cap, said as your advice. If you '
                     'want it as a rule, keep "but don\'t go above that" at the end (not checked that way).'),
        'advice_note': 'Approve, or revise it.',
        'ask_because': ('it is your own paragraph, and you asked me to ask before changing your lines (answer 94); '
                        'and the cap changes from an order to your advice'),
        'found_by': 'The Shield part, 8 December (x1208g, checks-1208ae and checks-1208af)'}
    sci = blk('The Science: When you')
    k3 = {
        'id': 'W-SHIELD-CORT', 'type': 'yours', 'advice': 'ask',
        'title': 'Your corticosteroid sentence: Medium in the part, and I can\'t find why',
        'whose': 'his own: the Science paragraph as he wrote it (his fix of 2026-12-06 22:58 UTC, f5a583af)',
        'spans': [span(sci, T.CORT_OLD)],
        'question': ('I can\'t find any more AI tells here; the one I tried to fix was its three clauses, one inside the '
                     'next (problems brought on by drugs, which act like the hormone, that we\'ve been trying to reduce), '
                     'split into two sentences with your tie kept word for word, and that read Medium too (%s). Can you '
                     'help show me the tells I\'m missing?' % L('b732baed-8990-4599-9c48-31c306661501')),
        'why': ('It reads Medium 31 in all three reads of the whole part (%s, %s, %s), though your paragraph reads High by '
                'itself (f5a583af). A Medium window over a whole sentence is work to do by your rule.' % (
                    L('8a75ad4f-7be0-49de-8b86-154c539debed', 'one'), L('7493bf8b-56a4-4997-b0c5-443bee5e3ce2', 'two'),
                    L('a4f42b8b-f227-41bc-8fad-7b64da4c3c9c', 'three'))),
        'found_by': 'The Shield part, 8 December (x1208g)'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261208-x1208g',
        'title': 'Neuro De-Armoring, 8 December: three cards on the Shield (its headings, your agmatine dose, your corticosteroid sentence)',
        'intro': ['The whole article as it stands. In since the last page: my sulforaphane paragraph, rewritten point first, '
                  'each step said with its reason (Human High by itself, %s; in the part, inside the Human High windows).' % L('4c15bd09-730b-46d1-982f-6158da109f72'),
                  'The Shield part (its heading to your agmatine dose, about 870 words) reads AI 19%% as the article stands '
                  '(%s). Most of that is the post\'s headings: under them your NAC and sprouts lines read AI, and without '
                  'them High (card 1). With the heading card and my wording of your agmatine dose (card 2), the only windows '
                  'below High left are the opening (the headings with my salt line, still mine to fix) and your '
                  'corticosteroid sentence (card 3).' % L('8a75ad4f-7be0-49de-8b86-154c539debed')],
        'git_file': REL + 'REVIEW-X1208G.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1208G.md'},
        'types': {'headings': {'label': 'Headings', 'about': 'The post\'s headings, what they do to the text under them, and my change.'},
                  'yours': {'label': 'Written by you', 'about': 'A line you wrote yourself that reads below High in its ~850-word part: my tested wording to approve, reject or revise, or a question.'}},
        'suggestions': [k1, k2, k3],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1208G.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1208G.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1208G.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    out = ['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]
    for c in review['suggestions']:
        out += ['## %s: %s' % (c['id'], c['title']), '']
        if c['advice'] == 'ask':
            out += ['**My question:** %s' % c['question'], '', '**Why I ask:** %s' % c['why'], '']
            continue
        now = '\n\n'.join(e['before'] for e in c['edits'])
        new = '\n\n'.join(e['after'] for e in c['edits'] if e['after'])
        out += ['**As it stands:**', '', '> ' + now.replace('\n\n', '\n>\n> '), '', '**My best try:**', '',
                '> ' + new.replace('\n\n', '\n>\n> '), '', '**Pangram on it:** %s' % c['tested'], '',
                '**What it says:** %s' % c['what'], '', '**Why:** %s' % c['why'], '',
                '**As it stands, Pangram:** %s' % c['reading'], '', '**What stays:** %s' % c['stays'], '',
                '**What you\'re deciding:** %s' % c['deciding'], '', '**My advice:** %s' % c['advice_note'], '']
    (HERE / 'REVIEW-X1208G.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok', len(review['suggestions']), 'cards')
    return 0


if __name__ == '__main__':
    sys.exit(main())
