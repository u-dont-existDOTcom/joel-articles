#!/usr/bin/env python3
"""The whole proposed order of the romance guide, once (rule R-contents-order), for his question of 2026-11-28 18:43 UTC:
"i wonder if the article needs to be re-organized, do you see sections that should be moved?"

  python3 make_reorder.py     # writes REORDER-PROPOSAL.md

It starts from the post as it will be after phase 2 (his picks and answers: PLAN.json) and applies the five moves below,
each with the reason a reader would recognize, what it touches in the text, and my pick. Nothing here changes the post;
his answers decide, and a section that moves gets its own Pangram check (the whole post, the free way).
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', '..', '..', 'tools', 'humanization'))
import section_links as sl

GIT = 'https://github.com/u-dont-existDOTcom/joel-articles/blob/main/articles/romance/experiments/toc-20261128/'
POST = 'https://ibogaqueen.substack.com/i/197034035/'

MOVES = [
    {'n': 1, 'what': 'Imagine the Hard Parts', 'to': 'into "Starting on the Right Foot", after "My Flaws"', 'level': 2,
     'why': "It's the exercise for someone you've just met (it opens: \"We all fantasize about a new exciting person we just met\"), "
            "the stage that part is about. Readers of two of the proposals said it sits far from the early-relationship sections, filed under psychedelics.",
     'touches': '"Children" says "sit down for an imagination session": the session would come earlier still, so it holds.',
     'pick': 'yes, fairly sure'},
    {'n': 2, 'what': 'Why This Sounds Artificial', 'to': 'right after "A Couple Needs a Village", as a ## under it', 'level': 2,
     'why': "Its answer is the village section's point (\"in a healthy communal society, the couple would have access to "
            "witnesses, elders, friends\"), and it's about the whole guide's advice, not psychedelics, as readers of every "
            "version said.",
     'touches': '"By now you\'re probably thinking all of this sounds terribly artificial" still holds there, with move 1: waiting to '
                'move in and the imagination exercise both come before it.',
     'pick': 'yes, fairly sure'},
    {'n': 3, 'what': 'Psychedelics & Other Tools', 'to': 'renamed "Psychedelics for Couples", with "Psychedelic Timing", "Getting '
     'Unstuck" and "Did the Therapy Work?" under it; its one-line text goes to the end of "Who This Guide Is For"', 'level': 1,
     'why': "With moves 1 and 2 only the psychedelic sections are left under it. Its own two lines (\"I learned most of this by "
            "screwing it up. Some of it I just thought through, and I'm still not sure about all of it.\") are about the "
            "whole guide: no reader looking for how sure you are of the advice looked there (0 of 11).",
     'touches': 'Your opening already says "I ended up learning most of it the hard way", so the first of the two lines '
                'would say it twice there: keep only "Some of it I just thought through, and I\'m still not sure about all of '
                'it."? That is a change in your words, so it is yours to say.',
     'pick': 'yes to the move, not sure about the name'},
    {'n': 4, 'what': 'What "Together" Means', 'to': 'with its four sections, before "The Relationship as Crucible"', 'level': 1,
     'why': "It's about agreeing what you're choosing when you get together (\"When we say, 'We're together,' what does that "
            "mean exactly?\"), the step after starting on the right foot and before living with it. Readers found it where it "
            "is, so this is about the order a reader goes through it, not about finding it.",
     'touches': '"the college friend with four girlfriends I mentioned earlier" (in "Jealousy on Trial") still points back to '
                '"Situationships", which comes before it either way.',
     'pick': 'not sure: it also covers marriage vows, which come later in life'},
    {'n': 5, 'what': 'How to Find a Partner', 'to': 'its own # part, between "Should You Date at All?" and "Starting on the Right '
     'Foot"; "Long Distance", "Dating App Horror Show" and "Meet in Community" go up to ##', 'level': 1,
     'why': "Finding someone is its own step on the path, not part of whether to date at all; readers said it sits under the "
            "wrong parent.",
     'touches': 'Nothing in the text points to it.',
     'pick': 'yes, sure'},
]


def outline(heads):
    return '\n'.join('%s%s %s' % ('    ' * (l - 1), '#' * l, t) for l, t, _ in heads)


def main():
    P = json.load(open(os.path.join(HERE, 'PLAN.json'), encoding='utf-8'))
    heads = [(h['level'], h['new'], '') for h in P['phase1']['headings']]
    # the two new headings of phase 1
    def insert_before(heads, before_text, item):
        i = next(k for k, h in enumerate(heads) if h[1] == before_text)
        heads.insert(i, item)
    insert_before(heads, 'What We Mean by "Love" ❤️', (1, 'Who This Guide Is For', ''))
    insert_before(heads, 'Psychedelics & Other Tools', (3, 'Exclusive or Poly?', ''))
    # phase 2: "Begin at Puppy Love" to the first section under "Starting on the Right Foot"
    k = next(k for k, h in enumerate(heads) if h[1] == 'Begin at Puppy Love')
    item = heads.pop(k)
    j = next(j for j, h in enumerate(heads) if h[1] == 'Starting on the Right Foot')
    heads.insert(j + 1, (2, item[1], ''))
    after_phase2 = list(heads)

    def take(name):
        k = next(k for k, h in enumerate(heads) if h[1] == name)
        return k, heads.pop(k)

    def block(name):   # a heading and every heading under it
        k = next(k for k, h in enumerate(heads) if h[1] == name)
        lvl = heads[k][0]
        e = k + 1
        while e < len(heads) and heads[e][0] > lvl:
            e += 1
        out = heads[k:e]
        del heads[k:e]
        return out

    # move 1
    _, h = take('Imagine the Hard Parts')
    j = next(j for j, x in enumerate(heads) if x[1] == 'My Flaws')
    heads.insert(j + 1, (2, h[1], '← move 1'))
    # move 2
    _, h = take('Why This Sounds Artificial')
    j = next(j for j, x in enumerate(heads) if x[1] == 'A Couple Needs a Village')
    heads.insert(j + 1, (2, h[1], '← move 2'))
    # move 3
    j = next(j for j, x in enumerate(heads) if x[1] == 'Psychedelics & Other Tools')
    heads[j] = (1, 'Psychedelics for Couples', '← move 3 (renamed)')
    # move 4
    b = block('What "Together" Means')
    j = next(j for j, x in enumerate(heads) if x[1] == 'The Relationship as Crucible')
    heads[j:j] = [(l, t, '← move 4' if k == 0 else '') for k, (l, t, _) in enumerate(b)]
    # move 5
    j = next(j for j, x in enumerate(heads) if x[1] == 'How to Find a Partner')
    heads[j] = (1, heads[j][1], '← move 5 (up a level)')
    e = j + 1
    while heads[e][0] > 2:
        heads[e] = (heads[e][0] - 1, heads[e][1], '')
        e += 1

    md = ['# Romance guide: the whole order, proposed once', '',
          'For his question of 2026-11-28 18:43 UTC: "i wonder if the article needs to be re-organized, do you see sections that '
          'should be moved?" (rule R-contents-order: the whole proposed order once, with a reason for each move and a pick). '
          'It starts from the post as it will be once his answers of 18:04 UTC are all in (his headings, the levels, the '
          'two new headings, "Begin at Puppy Love" under "Starting on the Right Foot"). Nothing here is in the post; each '
          'move is his to take or leave, and a section that moves gets a Pangram check in the whole post, the free way.', '',
          '## The reader\'s path, as I read the guide', '',
          'What "love" means → talking before sex (casual sex, situationships, labels) → whether to date at all → finding '
          'someone → starting on the right foot (the clarity window, compatibility, flaws, friends, idealizing, going slow) '
          '→ living it (the crucible) → attraction and polarity → twin flames → why a couple needs others → what you commit '
          'to (vows, exclusivity, jealousy) → psychedelics → when you are already in it → children → leaving → the close.', '',
          '## The five moves', '']
    for m in MOVES:
        md += ['**%d. %s**: %s.' % (m['n'], m['what'], m['to']), '',
               '- Why: %s' % m['why'], '- What it touches: %s' % m['touches'], '- My pick: %s.' % m['pick'], '']
    md += ['## The whole order with all five', '', '```', outline(heads), '```', '',
           'Each "←" marks a move; everything else stays where it will be after your answers.', '',
           '## The order without them (after your answers)', '', '```', outline(after_phase2), '```', '']
    open(os.path.join(HERE, 'REORDER-PROPOSAL.md'), 'w', encoding='utf-8').write('\n'.join(md))
    # the order he approved (2026-11-28 19:21 UTC: "yes you can make the moves"), for add_moves.py to check against
    json.dump([[l, t] for l, t, _ in heads], open(os.path.join(HERE, 'REORDER-OUTLINE.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=0)
    print('REORDER-PROPOSAL.md:', len(heads), 'headings')


if __name__ == '__main__':
    main()
