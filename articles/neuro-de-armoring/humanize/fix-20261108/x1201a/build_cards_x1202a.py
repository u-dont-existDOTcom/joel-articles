"""The cards page of the turn of his message of 2026-12-02 14:23 UTC ("logged in ..."): two teaching cards, for the
D-serine paragraph (P30) and his agmatine conflict warning (P35), whose tries are spent below High this turn (R-stuck-
paragraph; lesson bad-trips-2026-11-24w). Each box holds the paragraph as the article has it and my best tested try.
The Governor (P34) waits for what his P35 version teaches.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/build_cards_x1202a.py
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
P35 = [('try 1', '27bc425f-8cb9-4808-b5c1-aa34ae7cd615'), ('try 2', '426a899f-60b7-4b32-bf8d-5be153438ec5'),
       ('try 3, my best', '87edc51c-ec3e-49c3-bfa2-95b0671000e7'), ('writer A', '6e735948-31d7-47e1-bf86-bcb4e6c4de6c'),
       ('writer B', '964fa75b-9fbf-48a7-8a90-d211a5adfdd8'), ('writer C', 'b7d3d8c0-b4e6-4ed5-8c06-32e9df7f7234'),
       ('round 2 A', '92082b40-c5a7-4d8d-b64d-da67a7c25e3a'), ('round 2 B', 'c328cff4-4f51-430c-b085-405649803c3e'),
       ('round 2 C', 'a4c9503e-27d9-4c26-97b3-0d4f9479b6b9'), ('round 2 D', 'ec2d0a57-d781-4206-b6ae-63cb51487785'),
       ('no label', 'ba7d0b98-1fbc-4377-ba6b-983f5c0c15f8'), ('no section names', 'a79fb8ad-b1b7-44cd-9e95-c948ead4c449'),
       ('no section names 2', 'e07f52f8-3c3c-42c6-9d62-194982a17217'), ('first person', 'fa1b2742-8214-4f51-aed5-ab1ffc23ba3f')]
P30 = [('try 1, 82%', '9f441fa6-1ba9-4190-9bf4-e6c24f17dedb'), ('try 2, 81%', 'bed32ffc-92a3-4f10-a1ae-f8c96b38b844'),
       ('try 3, 100%', '8170e1f3-5b81-4050-8f34-ffb0141a9bdb'), ('writer A, 76%', 'd13935eb-f160-4e55-ac8f-91e76164818c'),
       ('writer B, 74%', '89b18750-8f1f-4776-b915-f0a5b3eaba61'), ('writer C, 61%, my best', 'bce28242-fb9b-4aaa-9d40-f342b692145e'),
       ('round 2 A, 88%', 'b173535a-0592-4b75-82f6-09e870e9dc23'), ('round 2 B, 74%', '5ad79021-3ede-426e-bbfa-285ed31ef3ea'),
       ('round 2 C, 74%', '448b681a-d868-4899-99a9-07febfad21d0'), ('no section name, 79%', 'e8236d53-fdc0-4c82-a532-625f603c6c3d'),
       ('first person, 100%', '07a8fe2e-2a5b-403f-84ba-0ea713058f53')]
BEST30 = ('Why would D-serine matter for therapy? The NMDA receptor only opens once D-serine (or glycine) fills a spot on it '
          '([Wolosker, et al, 1999](' + T.L_WOL + ')), and the learning that therapy depends on needs that receptor, so '
          'D-serine may help therapy work as well. We only have therapy trials for D-cycloserine (DCS) though, which is a '
          'different drug that works on the same spot. In 21 of those trials, with over 1,000 patients, DCS gave a small '
          'boost to exposure therapy, where you face what you fear a little at a time ([Mataix-Cols, et al, 2017]('
          + T.L_MAT + ')). It also seems that DCS strengthens whatever you learn in a session, good or bad, so if you end a '
          'session overwhelmed, the fear is what gets locked in, and if you end it with the fear down, then that\'s what '
          'DCS (and maybe D-serine) helps lock in ([Smits, et al, 2013](' + T.L_SMI + ')). That\'s the reason the '
          '[D-Serine Sessions](' + T.L_DSS + ') below wait until you can stay under [the red line](' + T.L_RED + ') '
          'through a whole session.')
BEST35 = T.NEW['p35']


def links(lst):
    return ', '.join('[%s](%s%s)' % (n, PG, u) for n, u in lst)


def main():
    bl = sr.blocks(MD, whole=True)

    def blk(start):
        (i,) = [b['i'] for b in bl if b['text'].startswith(start)]
        return i, bl[i]['text']
    i30, now30 = blk('D-serine may help therapy update old memories')
    i35, now35 = blk('Important conflict: do not use agmatine')
    c35 = {
        'id': 'W-P35', 'type': 'teach', 'advice': 'approve', 'approve_label': 'use my best try anyway',
        'title': 'Your agmatine conflict warning: fourteen builds, all AI High',
        'spans': [{'block': i35, 'start': 0, 'end': len(now35)}],
        'edits': [{'block': i35, 'before': now35, 'after': BEST35}],
        'what': ('Keep agmatine away from D-serine or DCS sessions of exposure or EMDR work and from any session that '
                 'reopens a memory on purpose to change it, because D-serine and DCS help the NMDA receptor do that '
                 'learning and agmatine partly brakes it; agmatine is for calming storms; the timing rule says how far '
                 'apart. My best says the rule first, then the reason, in plain words (the fresh reads found "D-Serine/'
                 'DCS-style exposure" hard to parse and "deliberate reconsolidation" jargon).'),
        'why': ('Every one of fourteen builds read AI High in one window over the whole paragraph: the rule first or the '
                'reason first, a question, the reader\'s day, your top warnings\' first person ("I wouldn\'t take '
                'agmatine anywhere near..."), and two tests that changed only one thing: without the "Important '
                'conflict:" label, and without the protocol\'s section names. None moved it. The fresh readers\' marks '
                '(a lead line, "Those two" read as agmatine and D-serine, the timing rule with no place) were fixed in '
                'the first try. I can\'t find the tell: my guess is that a rule, its mechanism and an alternative in '
                'three plain sentences is a model\'s warning shape however it\'s worded, and I don\'t know how you\'d '
                'say it so it reads like you without adding something it doesn\'t say. Your version would show me, and '
                'I\'d take its lesson to the Governor paragraph just above it, which reads AI High the same way.'),
        'reading': ('My best: [AI Generated, 100%%, High over all 71 words](%s%s).' % (PG, P35[2][1])),
        'tested': 'Fourteen checks: %s.' % links(P35),
        'stays': ('Every fact: the sessions it stays away from, the reason, calming storms, and the Glutamate Shield\'s '
                  'timing rule with its link.'),
        'deciding': ('Your version of the warning, or my best try (clearer than the post\'s, no better in Pangram), or '
                     'leaving the post\'s wording until one reads High.'),
        'advice_note': ('Revise with your version if you can; it\'s the one I could learn the most from. If not, I\'d '
                        'use my best anyway, since it reads clearer and is no worse in Pangram.'),
        'ask_because': 'downside: the paragraph\'s tries are spent with every one AI High, and the words are your warning',
        'found_by': 'The humanizing pass of Part 1, B. The "Overheating" CPU; the checks in your Pangram account'}
    c30 = {
        'id': 'W-P30', 'type': 'teach', 'advice': 'approve', 'approve_label': 'use my best try anyway',
        'title': 'The D-serine paragraph: eleven builds, the first half reads Human, the second never does',
        'spans': [{'block': i30, 'start': 0, 'end': len(now30)}],
        'edits': [{'block': i30, 'before': now30, 'after': BEST30}],
        'what': ('D-serine may help therapy, since the NMDA receptor needs it (or glycine) to open and therapy\'s learning '
                 'needs that receptor; the drug actually tested with therapy is DCS; across 21 trials it gave exposure '
                 'therapy a small boost; it strengthens whatever a session teaches, good or bad; so the D-Serine '
                 'Sessions wait until you can stay under the red line through a session (that last line is my added '
                 'link, from the turn before; say if it should go).'),
        'why': ('The opening ("Why would D-serine matter for therapy?" and the receptor sentence) reads Human Low in my '
                'best and in several others. From the DCS trials on, every build reads AI, Medium or High: the trials '
                'first or the sessions first, "The catch is", "How much did DCS help?", "I\'d be careful with it", and '
                'with the D-Serine Sessions named or not. The fresh readers\' sense marks were all fixed before the '
                'first check. I can\'t name the tell in the second half: it may be the good-or-bad pair, which every '
                'build has to say, and I haven\'t found a way to say it that isn\'t a balanced pair.'),
        'reading': ('My best: [AI Detected, 61%%](%s%s): Human Low over the question and the receptor sentence (45 '
                    'words), Human Low (21), then AI Low (34), AI Medium (54, the trials and the good-or-bad sentence), AI '
                    'Low (22, the last line).' % (PG, P30[5][1])),
        'tested': 'Eleven checks this turn: %s.' % links(P30),
        'stays': ('Wolosker, Mataix-Cols and Smits with their links, "(and maybe D-serine)", the 21 trials and the '
                  'patients, the good-or-bad point, and the link to the D-Serine Sessions and the red line.'),
        'deciding': ('Your version of the paragraph (the second half is what I need), or my best try as it reads, or the '
                     'article\'s present wording until one reads High.'),
        'advice_note': ('Revise with your version if you can, the second half most of all. If not, I\'d use my best: its '
                        'first half reads Human and it fixes the sense problems the reads found in the present one.'),
        'ask_because': 'downside: the paragraph\'s tries are spent and its second half reads AI in every build',
        'found_by': 'The humanizing pass of Part 1, B. The "Overheating" CPU; the checks in your Pangram account'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261202-x1202a',
        'title': 'Neuro De-Armoring Cards, 2 December: two of section B\'s paragraphs, for you to teach me',
        'intro': ['Section B is half in: The Problem, The Brake (NAC) and The Lock (zinc and magnesium) read Human High by '
                  'themselves and went in. Two paragraphs used up their tries this turn without a Human High reading, '
                  'so they come to you with my best tested try. It\'s the whole article, so you can read them where they '
                  'go.',
                  'Revise opens the paragraph for your version. No compound, dose, unit or timing changes.'],
        'git_file': REL + 'REVIEW-X1202A.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1202A.md'},
        'types': {'teach': {'label': 'For you to teach me',
                            'about': 'A text whose Pangram tries are spent below High: my best tested version, what each '
                                     'read, and room for yours.'}},
        'suggestions': [c30, c35],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1202A.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1202A.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1202A.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    out = ['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]
    for c, i, now, best in ((c30, i30, now30, BEST30), (c35, i35, now35, BEST35)):
        out += ['## %s: %s' % (c['id'], c['title']), '', '*At %s*' % sr.where(bl, i), '', '**As it stands:**', '',
                '> ' + now, '', '**My best try, as it would read:**', '', '> ' + best, '',
                '**What it says:** %s' % c['what'], '', '**Why I\'m asking:** %s' % c['why'], '',
                '**Where it reads:** %s' % c['reading'], '', '**Tried:** %s' % c['tested'], '',
                '**What stays:** %s' % c['stays'], '', '**You\'re deciding:** %s' % c['deciding'], '',
                '**My advice:** %s' % c['advice_note'], '']
    (HERE / 'REVIEW-X1202A.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok', i30, i35)
    return 0


if __name__ == '__main__':
    sys.exit(main())
