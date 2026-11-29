#!/usr/bin/env python3
"""The five moves he approved, added to phase 2 of PLAN.json (apply_contents.js does them after phase 2's own steps).

  python3 make_reorder.py && python3 add_moves.py

His answer, 2026-11-28 19:21 UTC: "yes you can make the moves, just make sure it still flows correctly when you move
things around obviously." The moves are the five of REORDER-PROPOSAL.md; expect_outline is its "whole order with all five"
(REORDER-OUTLINE.json), which the script compares with the finished copy before anything is saved.

Flow fixes that go with the moves (his "make sure it still flows correctly"):
- Move 3: of the two lines under "Psychedelics & Other Tools", the first ("I learned most of this by screwing it up.")
  says again what the opening already says ("So I ended up learning most of it the hard way"), so only the second goes to
  "Who This Guide Is For", right after the sentence about where the guide comes from, where its "it" is the guide.
- Dividers: a moved section leaves its trailing divider where it was (a divider marks a break between parts, not the end
  of a section); "What \"Together\" Means" takes the divider before it along; afterwards no divider sits right under a
  heading and none twice in a row.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

FIRST_LINE = "I learned most of this by screwing it up. Some of it I just thought through, and I'm still not sure about all of it."

MOVES = [
    {'op': 'move', 'heading': 'Imagine the Hard Parts', 'scope': 'own', 'level': 2,
     'before_heading': 'Confer With Friends First', 'why': 'move 1'},
    {'op': 'move', 'heading': 'Why This Sounds Artificial', 'scope': 'own', 'level': 2,
     'after_part': 'A Couple Needs a Village', 'why': 'move 2'},
    {'op': 'rename', 'heading': 'Psychedelics & Other Tools', 'new': 'Psychedelics for Couples', 'why': 'move 3'},
    {'op': 'delete_paragraph', 'text': FIRST_LINE,
     'why': 'move 3: the line leaves this part; its first sentence repeats the opening'},
    {'op': 'insert_text', 'paragraph_starts': 'I asked my dad about sex when I was five',
     'after': "(including influences I've had from friends & research).",
     'text': " Some of it I just thought through, and I'm still not sure about all of it.",
     'why': 'move 3: the second sentence of the line, where its "it" is the guide'},
    {'op': 'move', 'heading': 'What "Together" Means', 'scope': 'tree', 'lead_hr': True, 'level': 1,
     'before_heading': 'The Relationship as Crucible', 'why': 'move 4'},
    {'op': 'level', 'heading': 'How to Find a Partner', 'level': 1, 'why': 'move 5'},
    {'op': 'level', 'heading': 'Long Distance', 'level': 2, 'why': 'move 5'},
    {'op': 'level', 'heading': 'Dating App Horror Show', 'level': 2, 'why': 'move 5'},
    {'op': 'level', 'heading': 'Meet in Community', 'level': 2, 'why': 'move 5'},
    {'op': 'tidy_dividers', 'why': 'no divider right under a heading, none twice in a row'},
    # From the fresh flow read (FLOW-READ.md): "this conversation" under "If Slow Isn't Realistic" has nothing near it to
    # point back to (so before the moves too); it is the flaws conversation, so its two words link there (rule
    # R-anchor-links: a mention of a section links to it). No word changes; the drafts of 19:35 UTC don't carry it.
    {'op': 'add_link', 'paragraph_starts': 'I pretty much always intend to wait long enough to have this conversation',
     'words': 'this conversation', 'href': '#§the-flaws-conversation',
     'why': 'flow read: the words point back to The Flaws Conversation, five sections up; unless he says no'},
    # From his whole-post check of the drafts (2026-11-29, humanize/fix-20261107/r52): of the seven Medium windows, six
    # were window edges (their paragraphs read Human High by themselves); the mold sentence in "Tough Love" read Medium
    # by itself too. Joined to the sentence it finishes (his way 8), the paragraph and the section read Human High.
    {'op': 'replace_text', 'paragraph_starts': 'It took me many decades to figure out what probably everyone else already knows',
     'old': 'and so on. Then it treats the predictable failure', 'new': 'and so on, then treats the predictable failure',
     'why': 'r52: the paragraph by itself one window Human High (#355), the section Human High (#356)'},
]


def main():
    path = os.path.join(HERE, 'PLAN.json')
    plan = json.load(open(path, encoding='utf-8'))
    p2 = plan['phase2']
    p2['move_section']['trailing_hr_stays'] = True
    p2['moves'] = MOVES
    p2['moves_answer'] = ('2026-11-28 19:21 UTC: "yes you can make the moves, just make sure it still flows correctly '
                          'when you move things around obviously."')
    p2['expect_outline'] = json.load(open(os.path.join(HERE, 'REORDER-OUTLINE.json'), encoding='utf-8'))
    # the two temporary drafts split where the halves come out even (61,858 and 59,287 characters of text); split at
    # "Primal Attraction & Polarity", the first half would grow to 74,270 with "What \"Together\" Means" moved into it
    p2['split_at_heading'] = 'The Relationship as Crucible'
    json.dump(plan, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('PLAN.json: phase 2 has', len(MOVES), 'move steps and an expected outline of', len(p2['expect_outline']), 'headings')


if __name__ == '__main__':
    main()
