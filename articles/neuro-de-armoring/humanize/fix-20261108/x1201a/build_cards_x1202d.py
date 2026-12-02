"""The cards page of the turn of his answers of 2026-12-02 22:53 UTC: three of his own paragraphs in Part 2.

W-P59 is his UMP "Who this is for" (his version from his message of 2026-11-04 10:01 UTC): split at its two beats,
both halves read Human High, his DAWS sentence kept as he wrote it. W-P61 (his Scott UMP paragraph, card Y-83b) and
W-P69 (his serotonin syndrome paragraph, card Y-93) are teaching cards: three or four rounds of edits each and none
all High; W-P69's best try at least has no Low window left.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/build_cards_x1202d.py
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
import suggestion_review as sr  # noqa: E402

BRANCH = 'claude/community-joel-1018'
BLOB = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/%s/' % BRANCH
LANE = 'articles/neuro-de-armoring/humanize/'
REL = LANE + 'fix-20261108/x1201a/'
MD = (H / 'HUMANIZED-SO-FAR.md').read_text(encoding='utf-8')
PG = 'https://www.pangram.com/history/'


def L(name, uid):
    return '[%s](%s%s)' % (name, PG, uid)


def main():
    bl = sr.blocks(MD, whole=True)

    def blk(start):
        (i,) = [b['i'] for b in bl if b['text'].startswith(start)]
        return i, bl[i]['text']

    pairs = json.loads((HERE / 'read-1202s' / 'PAIRS.json').read_text(encoding='utf-8'))
    i59, now59 = blk('Who this is for: Uridine')
    new59 = sr.plain(pairs['new']['p59']) if hasattr(sr, 'plain') else pairs['new']['p59']
    import re
    new59 = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', pairs['new']['p59'])
    i61, now61 = blk('Scott added a standard dose of UMP')
    i69, now69 = blk('Serotonin syndrome usually comes from mixing 5-HTP')
    long_ = ("UMP can show you very clearly when the brain's system for rebuilding synaptic membranes and recovering "
             "dopamine receptors has been starved of building materials.")
    best61 = now61.replace(long_, "UMP can show very clearly when the brain has been starved of what it needs to rebuild "
                                  "synaptic membranes and recover dopamine receptors.")
    assert best61 != now61
    best69 = now69.replace('to relieve the pressure! Luckily he recovered.', 'to relieve the pressure! Luckily he did recover.')
    assert best69 != now69
    c59 = {
        'id': 'W-P59', 'type': 'yours', 'advice': 'approve', 'approve_label': 'use the change',
        'title': 'Your UMP "Who this is for": split at its two beats',
        'whose': 'his own: his version in his message of 2026-11-04 10:01 UTC',
        'spans': [{'block': i59, 'start': 0, 'end': len(now59)}],
        'edits': [{'block': i59, 'before': now59, 'after': new59}],
        'what': ('Your paragraph as two. The first is who it\'s for, nearly word for word ("their dreams"). The second '
                 'keeps your DAWS sentence as you wrote it, then says the taper first, glosses dysphoria ("a low, '
                 'uneasy mood"), and tells Scott\'s case in two sentences: his D2/D3 receptors turned down, and what '
                 'made that worse.'),
        'why': ('Your paragraph reads AI inside its section. A fresh writer split it at its two beats; the first half '
                'read Human High as it came, and the second did once your DAWS sentence went back in. The writer had '
                'written "has a name in the medical literature", and a comparison read caught that it would tell a '
                'reader who never took a dopamine agonist that their burnout is DAWS, which you didn\'t say.'),
        'reading': ('As it stands: AI inside its section. First half: %s. Second half: %s.'
                    % (L('Human High, one window', '72c30942-2df6-425d-a813-0dae036e5c13'),
                       L('Human High, one window', 'ada5fb4b-25b6-45ee-9a84-3fdb1c4cd882'))),
        'tested': ('First half: %s, %s. Second half: %s, %s, %s, %s, %s (the name read High, %s, but changed what you '
                   'said), and yours kept, %s.'
                   % (L('the writer\'s A, High', '72c30942-2df6-425d-a813-0dae036e5c13'),
                      L('B, AI Low', '0fd2dfa2-086a-4798-869d-0564cfe2c926'),
                      L('A, AI-Assisted', 'bb4971fe-bfdf-407a-ab05-d3110a933f7b'),
                      L('B, Medium / High / Medium', '9a02e8f8-92eb-4a3d-b094-4c9c1d968f0f'),
                      L('B joined, Medium / High / Medium', 'd6ef57b2-4a70-4457-83ca-6f96d3af064a'),
                      L('both, High', 'de84fcd1-31ae-4515-a805-b7d4e2b53a18'),
                      L('"comes up in", High / Medium', '3f361d90-295e-4bc3-b31c-bf671c8e682d'),
                      L('High', '15c18a5b-5978-4513-ba14-4d9b10bfa61d'),
                      L('High', 'ada5fb4b-25b6-45ee-9a84-3fdb1c4cd882'))),
        'stays': ('Who it\'s for, every symptom, the drugs named, the DAWS link, Scott\'s case and what made it worse.'),
        'deciding': 'Whether the paragraph becomes these two.',
        'advice_note': 'Approve. Revise if you\'d split it elsewhere or say a part your own way.',
        'ask_because': 'his words: the paragraph is his version from his message of 2026-11-04, and this splits and rewrites its second half',
        'found_by': 'A fresh writer on the paragraphs left below High in Part 2 (writer-1202h), then edits (checks-1202z9, z13)'}
    c61 = {
        'id': 'W-P61', 'type': 'teach', 'advice': 'approve', 'approve_label': 'use my try anyway',
        'title': 'Your Scott UMP paragraph: one short sentence reads Medium',
        'whose': 'his own: his version on card Y-83b (2026-11-04)',
        'spans': [{'block': i61, 'start': now61.index('His psychedelic tolerance seemed to drop too.'),
                   'end': now61.index('His psychedelic tolerance seemed to drop too.') + len('His psychedelic tolerance seemed to drop too.')}],
        'edits': [{'block': i61, 'before': now61, 'after': best61}],
        'what': ('My best try changes only the long sentence ("UMP can show very clearly when the brain has been starved '
                 'of what it needs to rebuild synaptic membranes and recover dopamine receptors"); it reads the same as '
                 'yours, with the tolerance sentence still Medium. It\'s here so you can see it; the sentence to teach me '
                 'is the tolerance one.'),
        'why': ('Your paragraph reads all Human, with "His psychedelic tolerance seemed to drop too." (7 words) Medium '
                'between two High windows. In four rounds, 14 checks, every edit of that sentence or around it left it '
                'Medium or made a longer stretch Medium: rewording it, joining it to the cravings sentence (your post '
                'has all of it within the day), moving it to the dreams, or saying the long "UMP can show you very '
                'clearly when ..." sentence plainly.'),
        'reading': 'As it stands: %s.' % L('Human High (31) / Medium (7) / High (59)', '54c76554-3b1f-4692-b158-b7dad48a3a6d'),
        'tested': ('%s, %s, %s, %s, %s, %s, %s, %s.'
                   % (L('"already got choline", High / Medium / High', '55fa7289-4430-46c9-83bf-dca9038d7cb2'),
                      L('"This can\'t prove", High / Medium / High', 'c7f637ed-fa6b-4a77-8557-5164cd67cf65'),
                      L('tolerance joined to the cravings, High / Medium / Low / Low', 'c9e4762c-17d4-4073-9335-95de4da54f92'),
                      L('joined, and the long sentence plain, High / Medium', '03cc7b4f-ca43-4966-88cf-deca484a95df'),
                      L('only the long sentence plain, High / Medium / High', 'f31d7ff4-8f1c-4b44-bf7a-94f29b454307'),
                      L('with "can" kept, High / Medium / High', '80bb2f6b-0dfa-4274-9e8c-ea7fdbb9d30d'),
                      L('"His tolerance to psychedelics", High / Medium / High', 'd1b0069f-60ca-45af-b9f3-060817ae0873'),
                      L('"as well", High / Medium / High', 'c459167a-0ca2-438a-ac1a-f6294cb63683'))),
        'stays': 'Every fact: the dose, the day, the choline and fish oil, the tolerance, the dreams, the hedge "can".',
        'deciding': 'Whether to write the tolerance sentence your way (Revise), keep yours (Reject), or take my try.',
        'advice_note': ('Revise if you can see what the tolerance sentence needs; last time a ", but" join was all it took '
                        '(Y-83b). Otherwise Reject keeps yours, which I\'d do: my try reads the same, not better.'),
        'ask_because': 'his words: the paragraph is his version from card Y-83b, and my tries are spent with none better',
        'found_by': 'The edit search of 2 December on the paragraphs left below High (checks-1202y to z5)'}
    c69 = {
        'id': 'W-P69', 'type': 'teach', 'advice': 'approve', 'approve_label': 'use my best try',
        'title': 'Your serotonin syndrome paragraph: two Low windows gone, three Medium left',
        'whose': 'his own: his version on card Y-93 (2026-11-04)',
        'spans': [{'block': i69, 'start': now69.index('Luckily he recovered.'),
                   'end': now69.index('Luckily he recovered.') + len('Luckily he recovered.')}],
        'edits': [{'block': i69, 'before': now69, 'after': best69}],
        'what': 'Your paragraph with "Luckily he recovered." as "Luckily he did recover." Nothing else changes.',
        'why': ('As it stands your paragraph reads all Human, but with two Low windows: the opening (19 words) and the '
                'flood-dose stretch (38 words), and Low windows are the ones that flip to AI first. With this one word '
                'both Lows read Medium instead, and three windows stay Medium: the first sentence, "Luckily he did '
                'recover.", and the flood-dose stretch. Three rounds of edits (saying the first sentence to "you", the '
                'flood-dose sentence with its point first, splitting the paragraph at its two beats) didn\'t get those '
                'three to High.'),
        'reading': ('As it stands: %s. With "did": %s.'
                    % (L('Human Low / Medium / High / Medium / Low / Medium', '0a7a0a92-edd9-4a3b-b4b8-35c957f7080a'),
                       L('Human Medium / High / Medium / High / Medium / High', '71e6aed3-331e-4a5e-979d-f6f610484e25'))),
        'tested': ('%s, %s, %s, %s, %s, %s, %s.'
                   % (L('the flood-dose point first, no Low', 'fb2d6ec5-7e67-4b11-aaaa-13640f5d93dc'),
                      L('both, no Low', 'c276c670-9856-46a0-ac5b-1950d37cf636'),
                      L('and the first sentence to "you", no Low', 'c9fdf2dd-caef-4903-af42-1eecfe6e0e4b'),
                      L('"such as this case report", Medium / Low', 'a54fa94d-39be-44cd-8cdf-fcd7882d5902'),
                      L('"but it\'s fine", Medium / Low', '8b00213d-da93-4e31-93c0-9cec95d2c65e'),
                      L('split, first half High / Medium', 'baaf6d75-4063-4f31-85f2-f79d98ccfe60'),
                      L('split, second half AI-Assisted Low', '97a3fb48-b294-4779-8771-f7e0f726dd61'))),
        'stays': 'Every rule about 5-HTP and the psychedelics, the case report and its link.',
        'deciding': 'Whether to take the one-word change, or write the Medium sentences your way.',
        'advice_note': ('Approve takes the Lows out. Revise if you can see what the first sentence, "Luckily ..." or the '
                        'flood-dose sentences need; that\'s what I could learn the most from.'),
        'ask_because': 'his words: the paragraph is his version from card Y-93, and my tries are spent without all High',
        'found_by': 'The edit search of 2 December on the paragraphs left below High (checks-1202y to z5)'}
    sha = hashlib.sha256(MD.encode('utf-8')).hexdigest()
    review = {
        'format': 'joel-suggestion-review-v1',
        'review_id': 'neuro-de-armoring-cards-20261202-x1202d',
        'title': 'Neuro De-Armoring Cards, 2 December (4): three of your paragraphs in Part 2',
        'intro': ['Your two approvals are in. These three are your own paragraphs in Part 2. One has a version that reads '
                  'Human High in both halves; two have short stretches that stay Medium whatever I try, so they\'re '
                  'here for you to teach me.',
                  'No compound, dose, unit or timing changes.'],
        'git_file': REL + 'REVIEW-X1202D.html',
        'article': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'whole': {'file': LANE + 'HUMANIZED-SO-FAR.md', 'sha256': sha},
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'links': {'guide': 'https://ibogaqueen.substack.com/p/trauma-and-addiction-why-neurological',
                  'guide_label': 'your live post', 'review': BLOB + REL + 'REVIEW-X1202D.md'},
        'types': {'yours': {'label': 'Your words, a tested change',
                            'about': 'A paragraph of yours with a change that reads Human High where yours doesn\'t.'},
                  'teach': {'label': 'For you to teach me',
                            'about': 'A text whose Pangram tries are spent below High: my best tested version, what each '
                                     'read, and room for yours.'}},
        'suggestions': [c59, c61, c69],
    }
    bad = ['PROBLEM ' + x for x in sr.check(review, bl)]
    (HERE / 'REVIEW-X1202D.json').write_text(json.dumps(review, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for x in bad:
        print(x)
    if bad:
        return 1
    page = sr.page(review, MD, bl)
    (HERE / 'REVIEW-X1202D.html').write_text(page, encoding='utf-8')
    (HERE / 'REVIEW-X1202D.artifact.html').write_text(sr.artifact_view(page), encoding='utf-8')
    out = ['# %s' % review['title'], ''] + [p + '\n' for p in review['intro']]
    for c, i, now, best in ((c59, i59, now59, new59), (c61, i61, now61, best61), (c69, i69, now69, best69)):
        out += ['## %s: %s' % (c['id'], c['title']), '', '*At %s*' % sr.where(bl, i), '', '**As it stands:**', '',
                '> ' + now.replace('\n\n', '\n>\n> '), '', '**With the change:**', '',
                '> ' + best.replace('\n\n', '\n>\n> '), '',
                '**What it says:** %s' % c['what'], '', '**Why I\'m asking:** %s' % c['why'], '',
                '**Where it reads:** %s' % c['reading'], '', '**Tried:** %s' % c['tested'], '',
                '**What stays:** %s' % c['stays'], '', '**You\'re deciding:** %s' % c['deciding'], '',
                '**My advice:** %s' % c['advice_note'], '']
    (HERE / 'REVIEW-X1202D.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('ok', i59, i61, i69)
    return 0


if __name__ == '__main__':
    sys.exit(main())
