"""build_h86.py - turn 80's texts (2026-11-29, his message of 02:28 UTC: "continue"), built from the guide's blocks at the
turn's start (commit 35ba6675). Shungite, Holy Water first: its section read AI twice (7bd5b77e, 436a91ce) though each
paragraph reads High by itself, and my rewrite of B196 and B197 read AI even alone (dae5f43d). So, from the paragraphs as
they stand, only:
- B196's meta line "I include that because it suggested the relaxing effect was not only adult expectation or
  psychedelic context." (AI High 17 in the section): the reasoning it hides said (a baby isn't expecting anything and
  isn't tripping), his inference kept as his ("to me that says").
- B197's meta line "The mistake suggested that DMSO and aged ozonated-charcoal water work on different kinds of overload,
  so if DMSO doesn't help, try the water, and the other way around." (AI High 30): what to do first, the reason after,
  still hedged ("seem").
- B194's list sentence (AI Medium 45 in both section checks): the causes said as a reader meets them ("being in the wrong
  place", "just an overloaded mind"), "crazy or too intense" for the feeling.
"""
import json, pathlib, subprocess
HERE = pathlib.Path(__file__).resolve().parent
ART = HERE.parents[1]
_T0 = subprocess.run(['git', 'show', '35ba6675:articles/bad-trips/GUIDE-SO-FAR-blocks.json'], cwd=ART, capture_output=True,
                     text=True, check=True).stdout
BL = json.loads(_T0)
B = {x['id']: x['md'] for x in BL}
IDS = [x['id'] for x in BL]


def swap(t, old, new):
    assert t.count(old) == 1, old
    return t.replace(old, new)


def page(ids, fix=None):
    import re
    fix = fix or {}
    parts = []
    for i in ids:
        t = re.sub(r'^- ', '', fix.get(i, B[i]), flags=re.M)
        parts.append(t.lstrip('# ').strip() if t.startswith('#') else t)
    return '\n\n'.join(parts)


B194_T3 = ('It works more on the mind: when a trip gets crazy or too intense, from too much psychedelic energy, being in the '
           'wrong place, anxiety, high EMF, or just an overloaded mind, it can calm that down without necessarily ending the '
           'trip.')
B196_T2 = swap(B['B196'], 'I include that because it suggested the relaxing effect was not only adult expectation or psychedelic '
               'context.', "A baby isn't expecting anything and isn't tripping, so to me that says the relaxing effect isn't only "
               'expectation or the psychedelic context.')
B197_T2 = swap(B['B197'], "The mistake suggested that DMSO and aged ozonated-charcoal water work on different kinds of overload, so "
               "if DMSO doesn't help, try the water, and the other way around.", "So if DMSO doesn't help, try the water, and "
               'the other way around, since they seem to work on different kinds of overload.')
SEC3 = page(IDS[IDS.index('B189'):IDS.index('B198') + 1], {'B194': B194_T3, 'B196': B196_T2, 'B197': B197_T2})
TESTS = {'t3-sh-b194-b195': B194_T3 + '\n\n' + B['B195'], 't2-sh-b196-b197': B196_T2 + '\n\n' + B197_T2, 'sec3-shungite': SEC3}

if __name__ == '__main__':
    for k, v in TESTS.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')
