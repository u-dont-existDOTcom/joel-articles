#!/usr/bin/env python3
"""fix_owner_edits_h92.py - turn 92: bring OWNER-EDITS.json back to a passing state.

check_owner_edits.py failed nine entries (2026-12-02 19:xx): three because the applied wording moved
or changed during this turn's work, six because I had written statuses the checker does not accept
(it takes applied, claim, pending, superseded only). Nothing here changes the guide; it corrects my
records of it, and says in each entry's own words what changed, so Joel can see it.
"""
import json, pathlib

P = pathlib.Path('articles/bad-trips/OWNER-EDITS.json')
d = json.loads(P.read_text(encoding='utf-8'))
E = {e['id']: e for e in d['entries']}

# 1. his round-13 first paragraph: the wording anchor-a1 left is gone, this turn's B254 carries the
#    same two points (alone is worse; a crowd explaining or panicking is worse), so the strings move.
e = E['r13-anchor-opposite']
e['what'] += (' | superseded again 2026-12-02 (turn 92; humanize/h91-20261201/apply_h92.py), which read '
              'Human High first try (https://www.pangram.com/history/e61e8087-5b9d-4d5a-bb65-e25c609fe0cf): '
              'the mirrored pair still gone, still said as what makes a trip worse - alone, and a crowd '
              'with somebody explaining while somebody else panics')
e['must_contain_exact'] = [
    'Alone, a frightened or dead-certain mind just circles the same thought',
    'a crowd can be worse than alone, with somebody explaining what it all means while somebody else panics along with you',
]

# 2. his holy-water gloss moved to the section's new first mention when shungite went first.
e = E['t83-holy-water']
e['what'] += (' | 2026-12-02 (turn 92): the gloss moved with the first mention when shungite went first '
              '(t85-shungite-first), so it now reads "which is charcoal water ozonated and then left until '
              'the ozone has gone out of it" in the opening paragraph, and B190 lost the duplicate '
              'parenthetical; the string here follows it')
e['must_contain_exact'] = [
    'which is charcoal water ozonated and then left until the ozone has gone out of it',
    "The holy water doesn't fix the gut the way zeolite does.",
    'It overlaps with [holy water](#§shungite-holy-water)',
]

# 3. the comparison and the boiling fallback are in, in the wording that passed Pangram.
e = E['t85-shungite-first']
e['what'] += (' | 2026-12-02 (turn 92): the strings here follow the wording that passed - "as well as or '
              'better than the holy water" for the comparison, and his boiling point as "boiling water with '
              'charcoal gives some of the benefit" (I had recorded "not quite as well as the holy water", '
              'which is not what went in)')
e['must_contain_exact'] = [
    'smelling shungite powder',
    "I haven't tried smelling the crystal yet",
    'as well as or better than the holy water',
    'boiling water with charcoal gives some of the benefit',
]

# 4. the CBD entry is all in now.
e = E['t85-cbd-isolate']
e['status'] = 'applied'
e['what'] = e['what'].replace(
    'Not in: where to buy it with the DMSO comparison, the liver enzymes, and iboga, all below Human High after four tries',
    'All in 2026-12-02 (turn 91): where to buy it and the liver enzymes in his own fixed wording '
    '(HIS-MESSAGE-20261202-1810.md, his checks), the iboga paragraph from a Fable draft with the '
    'near-miss rule (Human High), applied by humanize/h91-20261201/apply_h91e.py')
e['applied_by'] = 'humanize/h91-20261201/apply_h91b.py, apply_h91c.py, apply_h91d.py, apply_h91e.py'
e['must_contain_exact'] = [
    '50-300mg',
    'within a minute or so',
    "Eating it is the one way I wouldn't bother with",
    '(not a gas station)',
    'an iboga trip gone bad',
]

# 5. the preparation warning: he cut the paragraphs, one sentence is in.
e = E['t85-prep-interactions']
e['status'] = 'applied'
e['applied_by'] = 'humanize/h91-20261201/apply_h91e.py'
e['must_contain_exact'] = ['Supplements count too: berberine, for one,']
e['must_not_contain'] = ['Grapefruit juice', 'CYP2D6', 'two weeks']

# 6-9. the four records that are a cut, a standing rule, or something of his still to come.
e = E['t86-washout']
e['status'] = 'claim'
e['must_not_contain'] = ['wait a few days after berberine', 'days before a session', 'washout']

e = E['t87-datawrapper']
e['status'] = 'pending'
e['waits_for'] = ("the post: the 15 router rows go at the top of the guide when it is published, from "
                  'articles/bad-trips/TRIAGE-ROUTER.md (the same-post-anchor version), and the anchors '
                  'only resolve there (gate E323)')

e = E['t88-berberine-wait-is-his']
e['status'] = 'pending'
e['waits_for'] = 'his line for how long to wait after berberine, in his words; nothing of mine goes in its place'

e = E['t89-no-waiting-times']
e['status'] = 'claim'
e['must_not_contain'] = ['wait a few days after berberine', 'three times the oral ketamine',
                         'about four to five times']

P.write_text(json.dumps(d, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
print('OWNER-EDITS.json rewritten:', len(d['entries']), 'entries')
