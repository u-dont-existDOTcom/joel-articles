"""build_h85.py - turn 79's texts (2026-11-28, his message of 21:36 UTC on his second API key; the credits plan, part 1:
the guide), built from the guide's blocks in Git. First, three stretches of LEFT.md as they stand, each by itself
(lesson bad-trips-2026-11-19b: the near miss to start from): Shungite, Holy Water's B194 and B195 (AI in the
2026-11-11 section check), DMSO's B200, R39B-DMSO-1 and B201 (B200 AI there; the other two never checked), and
Remedies Needing Caution, B219 to B222 (B220 and B222 AI there; B219 and B221 never checked).
"""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
ART = HERE.parents[1]
import subprocess
# the guide's blocks as the turn found them (commit 62713711, before apply_h85.py), so the tries rebuild the same way
# after the apply
_T0 = subprocess.run(['git', 'show', '62713711:articles/bad-trips/GUIDE-SO-FAR-blocks.json'], cwd=ART, capture_output=True,
                     text=True, check=True).stdout
B = {x['id']: x['md'] for x in json.loads(_T0)}
TESTS = {'as-sh-b194-b195': B['B194'] + '\n\n' + B['B195'],
         'as-dmso-b200-b201': '\n\n'.join([B['B200'], B['R39B-DMSO-1'], B['B201']]),
         'as-caution-b219-b222': '\n\n'.join([B['B219'], B['B220'], B['B221'], B['B222']])}

if __name__ == '__main__':
    for k, v in TESTS.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')

# After batch h85a (80bfd42e: Shungite AI Detected, Human Medium 29, AI Low 13, Human Low 7, Human Medium 30; d62fa59f:
# DMSO's three Human High 180 in one window, done as they stand; b7b96806: the cautions AI Detected, eight windows), try 1
# of each by his ways (tools/humanization/his_fixes_brief.md), every fact and warning kept:
# - B194: "It" for the water B193 names; the list of causes kept, since the reader has to recognize each, said as where the
#   feeling comes from; "shift 'too much' into calm release" (AI Low) said plainly: calm that feeling down.
# - B195: "Zeolite usually feels subtle to sober people. Aged ozonated-charcoal water does not." (two short sentences built
#   the same way, Low and Medium) joined to what follows with ", but" (way 8), "barely feel" as B158 says it.
# - B219: what eating it does, then who it could destabilize, then what to do instead, in that order; "very beneficial for
#   brain health" plain.
# - B220: its closer "it is not a casual rescue tool" (AI Medium) said as what he'd do: not reach for it casually.
# - B221: "The later benefit did not make the crisis recommendable." (AI Medium, a closer built as "X did not make Y") said
#   as his recommendation; "before transforming into" plain.
# - B222: "potentiates" plain for this audience (R-gauge-audience), the two dose clauses joined with ", but", and its meta
#   line "I include that only as a warning." cut: the section is Remedies Needing Caution, and the sentence says the danger.
def swap(t, old, new):
    assert t.count(old) == 1, old
    return t.replace(old, new)
B194_T1 = ('It acts more on the mind, for the crazy or overly intense feeling that comes from too much psychedelic energy, '
           'the wrong environment, anxiety, high EMF, or a mind that\'s just overloaded. It can calm that feeling down '
           'without necessarily ending the trip.')
B195_T1 = ('Most sober people barely feel zeolite, but most people I have given this water to find it relaxing even while '
           'sober, whether they smell it, touch it, or drink the water portion.')
B219_T1 = swap(B['B219'], B['B219'], '[Humic acid](http://humicacid.u-dont-exist.com/) *when eaten* can put me in a '
               'hyperintelligent state, which from the outside may look manic, and it could destabilize somebody prone to mania '
               'or without meditation training, so I wouldn\'t eat it casually during a bad trip. I\'d start by smelling it: '
               'that doesn\'t bring on the hyperintelligent state, but it does feel relaxing and very good for brain health.')
B220_T1 = swap(B['B220'], 'That may be therapeutic in the right context, but it is not a casual rescue tool.',
               'That can be therapeutic in the right setting, but I wouldn\'t reach for it casually to rescue a bad trip.')
B221_T1 = swap(B['B221'], 'For me, that combination produced hellishly intense psychosis-like and autism-like states before '
               'transforming into a week of extraordinary creativity and joy. The later benefit did not make the crisis '
               'recommendable.',
               'For me, that combination brought on hellishly intense psychosis-like and autism-like states before it turned '
               'into a week of extraordinary creativity and joy, but I still wouldn\'t recommend going through that crisis to '
               'get there.')
B222_T1 = swap(B['B222'], 'potentiates many drugs and can be dangerous. A low amount combined well for me; doubling it became '
               'dangerously intense. I include that only as a warning.',
               'makes many drugs stronger and can be dangerous. A low amount combined well for me, but doubling it got '
               'dangerously intense.')
TESTS2 = {'t1-sh-b194-b195': B194_T1 + '\n\n' + B195_T1,
          't1-caution-b219-b222': '\n\n'.join([B219_T1, B220_T1, B221_T1, B222_T1])}

if __name__ == '__main__':
    for k, v in TESTS2.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')

# The ledger refused the stretch's second try (it read Mixed as it stood: narrow it to its paragraphs). Each paragraph with
# its neighbour, since two of the four are under 50 words: B219 with B220, B221 with B222.
TESTS3 = {'t1-caution-b219-b220': B219_T1 + '\n\n' + B220_T1, 't1-caution-b221-b222': B221_T1 + '\n\n' + B222_T1}

if __name__ == '__main__':
    for k, v in TESTS3.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')

# After batch h85b (b3e1b7be: High 33, Medium 11, High 32; 7383df8b: High 41, Medium 25, Low 22, AI Low 21; 64519437: B221
# and B222 Human High 76 in one window): try 2.
# - B194: its short last sentence (Medium 11) joined to the one before, which it pays off (lesson bad-trips-2026-11-28j).
# - B219: "that doesn't bring on ..., but it does ..." (Medium 25, way 3) said as why he'd start there.
# - B220: the point first, what he wouldn't do (R-payoff-first), and its short tail joined (lesson j); "that effect" so
#   the therapeutic part can't attach to the ayahuasca-like state.
B194_T2 = swap(B194_T1, "or a mind that's just overloaded. It can calm that feeling down", "or a mind that's just overloaded, and it can "
               'calm that feeling down')
B219_T2 = swap(B219_T1, "I'd start by smelling it: that doesn't bring on the hyperintelligent state, but it does feel relaxing and "
               'very good for brain health.', "Smelling it is where I'd start, since it feels relaxing and very good for brain "
               'health without bringing on the hyperintelligent state.')
B220_T2 = ('I wouldn\'t reach for [cinnamon](http://cinnamon.u-dont-exist.com/) casually to rescue a bad trip, since it can '
           'produce an intense "brain surgery" or "brain scraping" effect, especially the first time it combines with an '
           'ayahuasca-like state, and that effect can be therapeutic in the right setting.')
TESTS4 = {'t2-sh-b194-b195': B194_T2 + '\n\n' + B195_T1, 't2-caution-b219-b220': B219_T2 + '\n\n' + B220_T2}

if __name__ == '__main__':
    for k, v in TESTS4.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')

# After batch h85c (148800ec: Shungite's pair Human High 77 in one window; 8cb5425b: High 41, Low 23, AI-Assisted Medium 45,
# worse than try 1 for B220): try 3 starts from try 1 for B220 (R-start-from-near-miss), with its abstract first sentence
# ("combines with an ayahuasca-like state", Low 22) said as what you do, and B219's second sentence back toward the post's
# own ending ("so I'd start with that").
B219_T3 = swap(B219_T1, "I'd start by smelling it: that doesn't bring on the hyperintelligent state, but it does feel relaxing and "
               'very good for brain health.', "Smelling it doesn't make me hyperintelligent, though, and it feels relaxing and "
               "very good for brain health, so I'd start with that.")
B220_T3 = ('[Cinnamon](http://cinnamon.u-dont-exist.com/) can feel like intense "brain surgery" or "brain scraping", especially '
           'the first time you take it while on ayahuasca or something like it. That can be therapeutic in the right setting, '
           'but I wouldn\'t reach for it casually when a trip goes bad.')
TESTS5 = {'t3-caution-b219-b220': B219_T3 + '\n\n' + B220_T3}

if __name__ == '__main__':
    for k, v in TESTS5.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')

# Two section checks in the same batch: Shungite, Holy Water with B194 and B195 as try 2 has them (148800ec, High 77), and
# DMSO as the guide has it, now that its first three paragraphs read High as they stand (d62fa59f). Headings and list
# marks as the rendered page shows them (no "- "), as the niacin section was checked (690dbc50).
import re as _re
def _page(ids, fix=None):
    fix = fix or {}
    parts = []
    for i in ids:
        t = fix.get(i, B[i])
        t = _re.sub(r'^- ', '', t, flags=_re.M)
        parts.append(t.lstrip('# ').strip() if t.startswith('#') else t)
    return '\n\n'.join(parts)
_ids = [x['id'] for x in json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))]
SEC_SH = _page(_ids[_ids.index('B189'):_ids.index('B198') + 1], {'B194': B194_T2, 'B195': B195_T1})
SEC_DMSO = _page(_ids[_ids.index('B199'):_ids.index('B207') + 1])
TESTS6 = {'sec1-shungite': SEC_SH, 'sec1-dmso': SEC_DMSO}

if __name__ == '__main__':
    for k, v in TESTS6.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words', v.count('\n\n') + 1, 'blocks')

# After batch h85d (372016d4: B219 and B220 Human High 110 in one window; 73930f08: DMSO Human High 678, done; 7bd5b77e:
# Shungite, Holy Water AI Detected in the section, the paragraphs High by themselves): Remedies Needing Caution as a
# section, with its four paragraphs in (apply_h85.py).
B2 = {x['id']: x['md'] for x in json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))}
_ids2 = [x['id'] for x in json.loads((ART / 'GUIDE-SO-FAR-blocks.json').read_text(encoding='utf-8'))]
SEC_CAUTION = '\n\n'.join(B2[i].lstrip('# ').strip() if B2[i].startswith('#') else B2[i]
                          for i in _ids2[_ids2.index('B217'):_ids2.index('B223')])
TESTS7 = {'sec1-caution': SEC_CAUTION}

if __name__ == '__main__':
    for k, v in TESTS7.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words', v.count('\n\n') + 1, 'blocks')

# After batch h85e: the Shungite section (7bd5b77e) read AI in most windows after B190, though each paragraph read High by
# itself. Its paragraphs by his ways, the AI High windows first: B196's "I include that because it suggested ..." and B197's
# "The mistake suggested that ..." (meta lines a model adds), B197's short statements joined, its warning said as what to
# do; B192's definition of "aged" said plainly. Every fact and both warnings kept (don't inhale ozone; shungite only washed).
B192_T1 = ('What I usually use is the water part: water ozonated with activated charcoal in it, or with ordinary rock charcoal, '
           'then left to sit until the charcoal has settled to the bottom. By aged I mean the ozonating is over and the leftover '
           'ozone has gone out of the water.')
B196_T1 = ("I've even watched the water calm a crying baby through touch alone, with no ozone gas around, only the water, which "
           "made me think the relaxing effect isn't only an adult's expectation or the psychedelic context.")
B197_T1 = ('Earlier in my experiments, **I made the mistake of directly smelling ozone gas** while tripping, and it made the '
           "trip more intense and mentally alarming. DMSO didn't help with that, but the aged ozonated-charcoal water helped "
           "fast. So don't inhale ozone, and if DMSO doesn't help, try the water, or the other way around, since the two seem "
           'to work on different kinds of overload.')
SEC_SH2 = _page(_ids[_ids.index('B189'):_ids.index('B198') + 1], {'B192': B192_T1, 'B194': B194_T2, 'B195': B195_T1,
                                                                  'B196': B196_T1, 'B197': B197_T1})
TESTS8 = {'t1-sh-b192-b193': B192_T1 + '\n\n' + B['B193'], 't1-sh-b196-b197': B196_T1 + '\n\n' + B197_T1, 'sec2-shungite': SEC_SH2}

if __name__ == '__main__':
    for k, v in TESTS8.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')
