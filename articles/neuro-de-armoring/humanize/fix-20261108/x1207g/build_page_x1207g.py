"""The cards page of 2026-12-07, after his "keep going until you need my help" of 22:38 UTC: the whole article as it
stands, with four cards where I need him. Scenario C, rewritten his Scenario A way, whose shower reasons change to what
holds (a science card); "The Fire", which the article never explains (a question); and the two timeline stretches whose
faithful versions still read AI, Weeks 1-2's lines after the supplement list and Weeks 3-7's PS stop with the UMP and
5-HTP lines (teaching cards, asked his way: the AI tells I fixed, no human tells of mine; lesson neuro-2026-12-07b).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1207g/build_page_x1207g.py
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
import texts_x1207g as T  # noqa: E402

BRANCH = 'claude/community-joel-1018'
BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/%s/' % BRANCH
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1207g/'
MD = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
PG = 'https://www.pangram.com/history/'
P = T.plain
ASK = ('I can\'t find any more AI tells here; these are the ones I fixed: %s. Can you help show me the tells I\'m '
       'missing?')


def main():
    bl = sr.blocks(MD, whole=True)

    def blk(start, after=0):
        (i,) = [b['i'] for b in bl if b['text'].startswith(start) and b['i'] > after]
        return i

    def run(starts, after=0):
        ids = []
        for s in starts:
            ids.append(blk(s, ids[-1] if ids else after))
        return ids

    def edits(ids, new_paras):
        return [{'block': i, 'before': bl[i]['text'], 'after': '\n\n'.join(P(x) for x in new_paras) if k == 0 else ''}
                for k, i in enumerate(ids)]

    def spans(ids):
        return [{'block': i, 'start': 0, 'end': len(bl[i]['text'])} for i in ids]

    # Scenario C: every block after its heading up to the D-Serine heading
    hc = blk('Scenario C: The "Void"')
    sc = run(['Symptoms: Numbness, Boredom', 'Mechanism: DeltaFosB is still', 'First-Line Void Add-Ons', 'Hot (3 Minutes)',
              'The Metabolic Red Line: If your resting', 'Cold (1 Minute)', 'Repeat: Do this 3 times', 'Fun with fungi',
              'Activate the "Inner Father"'], hc)
    k1 = {
        'id': 'W-SCEN-C', 'type': 'science', 'advice': 'approve', 'approve_label': 'use this Scenario C',
        'title': 'Scenario C, your Scenario A way, with the shower reasons changed to what holds',
        'spans': spans(sc), 'edits': edits(sc, [T.C1c, T.C2c, T.C3e, T.C4c, T.C5, T.C6g]),
        'what': ('Scenario C written the way your Scenario A fix shows: the labels gone ("Mechanism", "Hot (3 Minutes)", '
                 '"Fun with fungi"), each step said to the reader in plain words, and the two plant-medicine steps '
                 'merged and pointed to the Nuclear Option, which already gives the Hillbilly and Mazatapec strains at '
                 '100-300mg and male iboga for relapse (the Animus). The showers\' reasons change to what holds: cold '
                 'water raised people\'s dopamine 250% and noradrenaline 530% (Šrámek, et al, 2000), and 40°C baths '
                 'twice a week lowered depression within 2 weeks against a sham (Naumann, et al, 2017).'),
        'why': ('Checking the science first (8 November, SC-53): "repair proteins (HSPs/PI31)" and "transport motors (p38 '
                'MAPK)" don\'t hold for a shower. PI31 isn\'t a heat-shock protein and was raised by gene therapy in mice; '
                'nothing tests showers for it, and heat-shock protein studies keep people in hot water 40 to 60 minutes. '
                'The "vascular pump" goes with them. The "numb" receptors are said as the dopamine receptors the UMP '
                'section calls burned out.'),
        'reading': ('As it stands: AI High over the Mechanism and add-ons ([the check](%sbfcea88b-39bc-404e-81f4-4b4540f01f85)), '
                    'and AI over the cold, repeat and fungi lines ([the check](%s13152f08-9dde-4773-9bca-2ab924791bf6)).'
                    % (PG, PG)),
        'tested': ('The whole of it reads Human, High and Medium windows ([the check](%s70eedf77-e311-43f8-9625-99074e67ff6b)). '
                   'By themselves: the symptoms and fix Human High ([the check](%sd1b4b663-9553-40fa-8c3b-ac5c871e6890)); '
                   'the showers step and its red line Human High ([the check](%seafda49b-ce4b-48c2-8a48-783c7f3fd7f2)); '
                   'Step 2 Human High ([the check](%s4f783213-3e31-49e7-856f-4126748e6b1d)); the add-ons Human High, then '
                   'Medium over the cordyceps sentence ([the check](%s33941bcc-27cc-4a31-ad1a-8fc2efb57e30)).'
                   % (PG, PG, PG, PG, PG)),
        'stays': ('Every step and dose: 3 minutes hot, 1 minute cold, 3 times, ending on cold; the red line with both '
                  'conditions; UMP, 5-HTP and cordyceps for their kind of Void, not together, not to make a trip '
                  'stronger; 100-300mg of the two strains; 1 spray of male iboga (about 150mg of bark) in the morning, '
                  'and the interactions check; your iboga guide link.'),
        'deciding': ('Whether the shower reasons change as I have them (the old ones out, the two studies in), and the '
                     'rewrite with them.'),
        'advice_note': 'Approve if the new reasons hold for you; Revise with anything you\'d say differently.',
        'ask_because': 'a changed point (E348): the shower reasons don\'t hold as written, and two studies come in',
        'found_by': 'Scenario C, 7 December (x1207g)'}

    # Weeks 1-2: the rescue line, and the lines after the supplement list
    w12 = blk('Weeks 1–2: The Glutamate Storm')
    rescue = blk('Rescue: "The Fire"', w12)
    q = {
        'id': 'Q-FIRE', 'type': 'ask', 'advice': 'ask', 'title': '"The Fire" in the Weeks 1–2 rescue line',
        'spans': [{'block': rescue, 'start': 0, 'end': len(bl[rescue]['text'])}],
        'question': ('What is "The Fire"? The rescue line for acute attacks names it first, but the article never says '
                     'what it is, and your published post doesn\'t either. If you tell me, I\'ll say it in a few words '
                     'there (or link it), or it can come out.'),
        'why': 'a fact only you know: nothing in the article or your post explains it, so a reader can\'t use it',
        'stays': 'The line as it is until you answer.',
        'advice_note': 'Say what it is, or "cut it".'}
    w = run(['Optional add-on: agmatine, dosed as in', 'If PS leaves you flat OR more wired', 'Fuel: BHB Salts'], w12)
    k2 = {
        'id': 'W-W12', 'type': 'teach', 'advice': 'approve', 'approve_label': 'use my try anyway',
        'title': 'Weeks 1–2, the lines after the supplement list: my faithful try still reads AI',
        'whose': 'model text (the 87a line you picked, the post\'s PS and fuel lines)',
        'spans': spans(w), 'edits': edits(w, [T.ADDON_NEW] + T.T12c),
        'what': ('The 87a line said plainly, keeping every item; the PS line with its reason; "Fuel:" written out as what '
                 'the salts are for and when to start them.'),
        'why': ('The PS and fuel lines read Human High by themselves ([the check](%s6ab19bb4-0b05-498a-88c5-17e7148cfdf5)), '
                'but not after the 87a line, in either form (as it stands, [the check](%s27449da8-2855-40df-9a1f-70a4d8f522c4)). '
                'A fresh reader also found that my try drops "If agmatine gives you any of its stop signs ... drop it", '
                'which your Shield paragraph says, but the timeline doesn\'t point to.' % (PG, PG)),
        'reading': ('As it stands, AI 90%% ([the check](%s27449da8-2855-40df-9a1f-70a4d8f522c4)).' % PG),
        'tested': ('My try reads AI 88%%, Human Low only over its first words ([the check](%sb8241ca3-abe9-466d-a214-d5a0831c6ac8)).' % PG),
        'stays': 'Every item of the 87a line, the PS rule, the order of PS, salts and PQQ.',
        'deciding': ASK % ('the "Optional add-on:" and "Fuel:" labels, "OR" in capitals, the PS rule and the fuel line '
                           'said as orders with no reason, and the "Rescue:" line\'s "+" list (that line waits on '
                           '"The Fire")'),
        'advice_note': 'Revise with your version if you can; mine reads AI, so I wouldn\'t use it.',
        'ask_because': 'tries spent: two versions of the stretch read AI, and your fix teaches the most',
        'found_by': 'The timeline, 7 December (x1207g)'}

    # Weeks 3-7: the PS stop and the UMP and 5-HTP lines
    w37 = blk('Weeks 3–7: The Void')
    v = run(['Protocol: Reduce or stop phosphatidylserine', 'Also stop agmatine here', 'UMP trial if the Void looks like DAWS',
             '5-HTP trial if the bottleneck looks serotonergic'], w37)
    k3 = {
        'id': 'W-W37', 'type': 'teach', 'advice': 'approve', 'approve_label': 'use my try anyway',
        'title': 'Weeks 3–7, the PS stop and the UMP and 5-HTP trials: with UMP\'s trip-day warning kept, every try reads AI',
        'whose': 'model text (the post)',
        'spans': spans(v), 'edits': edits(v, [T.T37h_PS, T.UMP_FIX2, T.HTP_FIX2]),
        'what': ('The PS and agmatine stop as one sentence with its reason first; the UMP and 5-HTP lines with their '
                 'doses and best-fit lists pointed to their sections, which have them, keeping the trial length, the '
                 'order, and UMP\'s trip-day warning.'),
        'why': ('Without the trip-day warning, the UMP and 5-HTP lines read Human High ([the check](%sf2828064-0f61-49c6-8a81-fbbf55f58e9d)), '
                'but a fresh reader rightly found that version dropped it, along with the trial length and the signs of '
                'each kind of Void; every version with them back reads AI. The PS stop reads Human High in its own '
                'window ([the check](%sb1537afb-599b-4251-8328-337f74f35a7c)), and AI six times as a paragraph of its own.'
                % (PG, PG)),
        'reading': ('As it stands: the UMP line AI High by itself ([the check](%sbcc157a9-7126-4d6c-a7f4-4f1090ea08d0)), '
                    'the 5-HTP line AI High by itself ([the check](%s2a72f260-840e-4870-ad32-18cdb067eabe)).' % (PG, PG)),
        'tested': ('My try with the warning in reads AI 100%% ([the check](%s7b318bed-d953-4b6e-9ef7-0b918673f91f)); '
                   'with the signs listed back in too, AI 100%% ([the check](%sf88e6f8c-1bdc-4643-b24d-0ed8e89148d6)).'
                   % (PG, PG)),
        'stays': ('Reduce or stop PS and agmatine here; UMP first for DAWS, 3 to 7 days, choline and DHA/EPA up, never on '
                  'a trip day; 5-HTP next for a serotonin bottleneck, after checking what it can\'t be combined with.'),
        'deciding': ASK % ('the "Protocol:", "UMP trial if ...:", "Best fit:" and "Do not use with" labels and lists; the '
                           'doses and lists said again from their sections; the agmatine stop your Shield paragraph '
                           'already gives; "you do not want to keep blunting cortisol in an already-flattened system"; '
                           '"PS was for the anxiety phase; the Void phase needs the opposite"'),
        'advice_note': 'Revise with your version if you can; mine reads AI, so I wouldn\'t use it.',
        'ask_because': 'tries spent: the PS stop six times and the UMP and 5-HTP lines three times with the warning kept',
        'found_by': 'The timeline, 7 December (x1207g)'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261207-x1207g',
        'title': 'Neuro De-Armoring, 7 December: Scenario C and the timeline',
        'intro': ['The whole article as it stands. In since your last answers: the timeline from Weeks 3–7\'s hot showers to '
                  'Week 8+, written plainly (Human High). Four cards: Scenario C rewritten your Scenario A way, with its '
                  'shower reasons changed to what holds; a question about "The Fire"; and two timeline stretches where my '
                  'faithful versions still read AI.',
                  'No dose, unit or timing changes.'],
        'git_file': REL + 'REVIEW-X1207G.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1207G.md'},
        'types': {'science': {'label': 'A point that no longer holds',
                              'about': 'A supporting point checked against its sources, changed to what holds.'},
                  'ask': {'label': 'Your call', 'about': 'Something only you know.'},
                  'teach': {'label': 'For you to teach me',
                            'about': 'A text whose Pangram tries are spent below High: my best tested try, what it '
                                     'reads, and room for yours.'}},
        'suggestions': [k1, q, k2, k3],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1207G.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1207G.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1207G.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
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
    (HERE / 'REVIEW-X1207G.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok', len(review['suggestions']), 'cards')
    return 0


if __name__ == '__main__':
    sys.exit(main())
