"""build_h87.py - turn 81's guide texts (2026-11-29, his message of 02:54 UTC: "ok continue"), from the guide's blocks at
the turn's start (commit 48ee7044). Shungite, Holy Water's last AI spot is B196, his baby story: "No ozone gas was present,
only the water." read AI Low 8 and its last line AI in both wordings (AI High 17 as it stands, AI Medium 26 as "A baby
isn't expecting anything ..."). Try 3: the short middle sentence joined into the story (lesson bad-trips-2026-11-28j), and
the inference said in the plain word for "adult expectation", placebo, with the trip for "psychedelic context".
"""
import json, pathlib, subprocess
HERE = pathlib.Path(__file__).resolve().parent
ART = HERE.parents[1]
BL = json.loads(subprocess.run(['git', 'show', '48ee7044:articles/bad-trips/GUIDE-SO-FAR-blocks.json'], cwd=ART,
                               capture_output=True, text=True, check=True).stdout)
B = {x['id']: x['md'] for x in BL}
IDS = [x['id'] for x in BL]


def page(ids, fix=None):
    import re
    fix = fix or {}
    parts = []
    for i in ids:
        t = re.sub(r'^- ', '', fix.get(i, B[i]), flags=re.M)
        parts.append(t.lstrip('# ').strip() if t.startswith('#') else t)
    return '\n\n'.join(parts)


B196_T3 = ("I have even watched the water calm a crying baby through touch alone, with no ozone gas around, only the water, so "
           "it's not just placebo or the trip doing it.")
TESTS = {'t3-sh-b196-b197': B196_T3 + '\n\n' + B['B197'],
         'sec4-shungite': page(IDS[IDS.index('B189'):IDS.index('B198') + 1], {'B196': B196_T3})}

if __name__ == '__main__':
    for k, v in TESTS.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')

# After batch h87a (67bdc5bb: the pair AI Detected, its AI now in B197's last line as it stands, AI High 30; 2ea8c565: the
# section "Mostly Human Written", its AI windows "I don't recommend inhaling ozone." and B197's last line): try 4 joins
# B196's one sentence with B197's last line said as what to do, the reason after (turn 80's t2, which read Human Low 68
# in the section, 8397c965).
B197_T2 = B['B197'].replace("The mistake suggested that DMSO and aged ozonated-charcoal water work on different kinds of overload, "
                            "so if DMSO doesn't help, try the water, and the other way around.",
                            "So if DMSO doesn't help, try the water, and the other way around, since they seem to work on different "
                            "kinds of overload.")
assert B197_T2 != B['B197']
TESTS2 = {'t4-sh-b196-b197': B196_T3 + '\n\n' + B197_T2,
          'sec5-shungite': page(IDS[IDS.index('B189'):IDS.index('B198') + 1], {'B196': B196_T3, 'B197': B197_T2})}

if __name__ == '__main__':
    for k, v in TESTS2.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')
