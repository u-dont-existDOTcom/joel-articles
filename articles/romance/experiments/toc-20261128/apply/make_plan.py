#!/usr/bin/env python3
"""The plan for putting his contents picks and answers (../answers/JOEL-20261128-1804.json, saved 18:04 UTC) into the
post, in two phases, for apply_contents.js in the post's editor.

  python3 make_plan.py      # writes PLAN.json and prints what it does

Phase 1 changes no body words, so it needs no Pangram check (his extension leaves headings out): every heading's words
and level as he picked them (question 2: the ### straight under a # go up a level), the two new headings his answers
add (question 1 (a): "Who This Guide Is For" over the opening; question 4: "Exclusive or Poly?" where the section turns
from jealousy to choosing exclusivity), every link to a renamed section on its new anchor (the catalog's rename, so
none is missed), the link his own new sentence in "Things get tricky fast" needs (its words name "Don't Make Your
Partner Your Whole World", which he renamed "Keep a Life of Your Own"), and the typography swap of his own new text
(curly quotes straightened: his standing rule).

Phase 2 changes body text, so it goes to his whole-post check first (his extension on the two temporary drafts' secret
links; docs/FIXING-AN-ARTICLE.md section 3; rule R-contents-order: a section that moves gets its own check): question 5,
"The Missing Middle" (his "Begin at Puppy Love") moved to be the first section under "Starting on the Right Foot";
question 6, the crisis paragraph moved to the end of "Ending consciously" (his "Should You Leave?" pick); question 7,
"Slow & steady may win the race, but turtles have problems too!" as the first line of "What if the Sex Is Bad?"; and the
three sentences that name a renamed heading say its new name.

His own words are kept as he typed them, with two capital-letter fixes his title-case rule asks for ("Begin at Puppy
Love", "Babies Growing Up Again"); "Twin Flames Demystified💗" keeps his missing space (with it, it only just fits).
"""
import copy, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(RUN, '..', '..', '..', '..', 'tools', 'humanization'))
sys.path.insert(0, RUN)
import section_links as sl
import toc_sidebar as ts
from make_files import sections_of

LIVE = os.path.join(HERE, 'LIVE-BODY-20261128-1843.html')
ANS = os.path.join(RUN, 'answers', 'JOEL-20261128-1804.json')
CATALOG = os.path.join(RUN, '..', '..', 'SECTION-LINKS.json')
CASE_FIX = {'S019': 'Begin at Puppy Love', 'S039': 'Babies Growing Up Again'}
RAISE = {'S010': 2, 'S011': 2, 'S012': 2, 'S013': 3, 'S014': 3, 'S035': 2, 'S036': 2, 'S037': 2, 'S038': 3,
         'S039': 2, 'S040': 2, 'S041': 2, 'S068': 2}
LINKED_WORDS = {'S001': 'Interactive Guide (AI Chat)', 'S002': 'Couples Card Game'}   # the part of a link heading that links


def main():
    A = json.load(open(ANS, encoding='utf-8'))
    S = sections_of(open(LIVE, encoding='utf-8').read())
    heads = [s for s in S if s['level'] and 1 <= s['level'] <= 4]
    now = json.load(open(os.path.join(RUN, 'CONTENTS-NOW.json'), encoding='utf-8'))
    assert len(heads) == len(now) == 71, (len(heads), len(now))
    for h, e in zip(heads, now):
        assert (h['heading'], h['level']) == (e['heading'], e['level']), (h['heading'], e['heading'])
    new = {}
    for e in now:
        i = e['id']
        text = CASE_FIX.get(i, A['headings'][i])
        new[i] = {'text': text, 'level': RAISE.get(i, e['level'])}
    # the catalog: his own moves of today first (the college-friend paragraph is now in "Situationships"; the
    # Martin Winiecki mention now sits in the casual-sex section), then every rename
    cat = json.load(open(CATALOG, encoding='utf-8'))
    old_hrefs = {ln['text']: ln['href'] for ln in cat['links']}
    for ln in cat['links']:
        if ln['text'] == 'college friend with four girlfriends':
            ln['href'] = sl.anchor('Situationships')
    for u in cat['unlinked_on_purpose']:
        if u['text'] == 'after leaving':
            u['in'] = 'Can Casual Sex or a Situationship Actually Be Honest?'
    renamed = []
    for e in now:
        if new[e['id']]['text'] != e['heading']:
            for ln, o, n in sl.rename(cat, e['heading'], new[e['id']]['text']):
                renamed.append((ln['text'], o, n))
    href_map = {}
    for ln in cat['links']:
        if old_hrefs[ln['text']] != ln['href']:
            href_map[old_hrefs[ln['text']]] = ln['href']
    # his sentence in "Things get tricky fast" names S037 by its old words: phase 1 links them, phase 2 renames them
    s037 = sl.anchor(new['S037']['text'])
    plan = {
        'post': 197034035,
        'answers': os.path.relpath(ANS, RUN),
        'phase1': {
            'headings': [{'id': e['id'], 'old': e['heading'], 'old_level': e['level'], 'new': new[e['id']]['text'],
                          'level': new[e['id']]['level'], 'link_words': LINKED_WORDS.get(e['id'])} for e in now],
            'insert_headings': [
                {'before': 'I asked my dad about sex when I was five', 'level': 1, 'text': 'Who This Guide Is For',
                 'why': 'question 1 (a): the opening gets a heading of its own under the card-game link'},
                {'before': 'I do believe two people can choose sexual exclusivity honestly', 'level': 3,
                 'text': 'Exclusive or Poly?', 'why': 'question 4: yes'},
            ],
            'href_map': href_map,
            'add_links': [{'in_paragraph': 'I’ll expand on the topic of not closing down your outside world',
                           'words': 'Don’t Make Your Partner Your Whole World', 'href': s037}],
            'typography': 'straighten curly quotes and apostrophes in every text',
        },
        'phase2': {
            'move_section': {'heading': new['S019']['text'], 'after_heading': new['S020']['text'], 'level': 2,
                             'why': 'question 5: yes'},
            'move_paragraph': {'starts': "If you've been there for someone, don't abandon them in a crisis",
                               'before_heading': new['S068']['text'],
                               'why': 'question 6: "move it to end of ending consciusly"'},
            'insert_paragraph': {'after_heading': new['S032']['text'],
                                 'text': 'Slow & steady may win the race, but turtles have problems too!',
                                 'why': 'question 7: "move slow & steady to first line of waht if the sex is bad"'},
            'link_words': [
                {'old': "Two Pillars Don't Hold The Roof Up", 'new': new['S052']['text']},
                {'old': 'Seeing idealization right', 'new': new['S028']['text']},
                {'old': "Don't Make Your Partner Your Whole World", 'new': new['S037']['text']},
            ],
            'split_at_heading': new['S042']['text'],
        },
    }
    json.dump(plan, open(os.path.join(HERE, 'PLAN.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(cat, open(os.path.join(HERE, 'SECTION-LINKS-AFTER.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('headings changed:', sum(h['new'] != h['old'] or h['level'] != h['old_level'] for h in plan['phase1']['headings']))
    print('href changes:', json.dumps(href_map, ensure_ascii=False, indent=1))
    print('unchecked characters in new headings:',
          {h['new']: sl.unchecked(h['new']) for h in plan['phase1']['headings'] if sl.unchecked(h['new'])})
    tight = [(h['new'], h['level'], ts.status(h['new'], h['level'])) for h in plan['phase1']['headings']
             if ts.status(h['new'], h['level']) != 'fits']
    print('not fitting with room:', tight)


if __name__ == '__main__':
    main()
