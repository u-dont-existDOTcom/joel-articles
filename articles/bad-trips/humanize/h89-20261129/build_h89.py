"""build_h89.py - turn 83 (2026-11-29, his message of 13:28 UTC: "1 yes 2 2nd one", and his new remedies), from the guide's
blocks at the turn's start (commit 8c212bdd):
- 1 yes: "holy water" through Shungite, Holy Water and in DMSO's B201, which links to it, with his definition ("the "holy
  water" (ozonated charcoal water, no ozone left)") at its first mention in the section (B190), and his B196 then "the holy
  water". "aged ozonated-charcoal water" goes, so B192's "By aged I mean ..." is joined into the sentence before it.
- 2 "2nd one", read as: his new line stands ("since they help different kinds of overload") and B201's "I don't yet know
  why" goes; his reason takes its place there.
- methyl B12, his words: "the main thing i'd put in right now is the smell methyl B-12 (even if it's in the capsule you can
  smell the capsule) for instant mental clarity. my only hesitation was it was like almost overwhelming clarity, hard to
  explain, like suddenly my eyes are so wide open. i have to check if it's reducing the trip also." A new entry after
  Creatine for Brain & Bliss, tagged as tried by him, with his hesitation and his open question in it.
"""
import json, pathlib, re, subprocess
HERE = pathlib.Path(__file__).resolve().parent
ART = HERE.parents[1]
BL = json.loads(subprocess.run(['git', 'show', '8c212bdd:articles/bad-trips/GUIDE-SO-FAR-blocks.json'], cwd=ART,
                               capture_output=True, text=True, check=True).stdout)
B = {x['id']: x['md'] for x in BL}
IDS = [x['id'] for x in BL]


def swap(t, old, new):
    assert t.count(old) == 1, old
    return t.replace(old, new)


DEF = 'the "holy water" (ozonated charcoal water, no ozone left)'
NEW = {
 'B190': swap(swap(B['B190'], 'while aged ozonated-charcoal water seems more peaceful', 'while %s seems more peaceful' % DEF),
              'Aged ozonated-charcoal water is different from zeolite', 'The holy water is different from zeolite'),
 'B192': swap(B['B192'], 'then left to sit until the charcoal has settled to the bottom. By aged I mean the ozonating is over and '
              'the leftover ozone has gone out of the water.', 'then left to sit until the charcoal has settled to the bottom, '
              'the ozonating is over and the leftover ozone has gone out of the water.'),
 'B193': swap(B['B193'], 'That water doesn\'t fix the gut', 'The holy water doesn\'t fix the gut'),
 'B195': swap(B['B195'], 'most people I have given this water to', 'most people I have given the holy water to'),
 'B196': swap(B['B196'], 'I have even watched the "holy water" (ozonated charcoal water, no ozone left) calm', 'I have even watched '
              'the holy water calm'),
 'B201': swap(swap(swap(B['B201'], '[aged ozonated-charcoal water](#§shungite-holy-water)', '[holy water](#§shungite-holy-water)'),
                   'Sometimes DMSO works better, and sometimes the water wins. I don\'t yet know why, but you can also just use both',
                   'Sometimes DMSO works better, and sometimes the holy water wins, since they help different kinds of overload, '
                   'but you can also just use both'),
              'Ozonated-charcoal water has what I consider', 'Holy water has what I consider'),
}
B12 = [('H89-B12-H', '### Methyl B12 for Clarity'), ('H89-B12-H-TAG', '**[Tried by Me]**'),
       ('H89-B12', "Smelling methyl B12 gives me instant mental clarity and dispels brain fog, and even if it's in a capsule, you "
                   "can smell the capsule. The clarity can be almost overwhelming, though, hard to explain, like suddenly my eyes "
                   "are so wide open, and I still have to check whether it's reducing the trip too.")]


def page(ids, fix=None, extra=None):
    fix = dict(B, **(fix or {}))
    out = []
    for i in ids:
        t = re.sub(r'^- ', '', fix[i], flags=re.M)
        out.append(t.lstrip('# ').strip() if t.startswith('#') else t)
        if extra and i in extra:
            out += [e.lstrip('# ').strip() if e.startswith('#') else e for e in extra[i]]
    return '\n\n'.join(out)


SH = IDS[IDS.index('B189'):IDS.index('B198') + 1]
DM = IDS[IDS.index('B199'):IDS.index('B207') + 1]
TESTS = {'q1-b190': NEW['B190'], 'q1-b192-b193': NEW['B192'] + '\n\n' + NEW['B193'],
         'q1-b194-b195': B['B194'] + '\n\n' + NEW['B195'], 'q1-b196-b197': NEW['B196'] + '\n\n' + B['B197'],
         'q1-dmso-b200-b201': '\n\n'.join([B['B200'], B['R39B-DMSO-1'], NEW['B201']]),
         'sec7-shungite': page(SH, NEW), 'sec2-dmso': page(DM, NEW),
         'new-creatine-b12': page(['H54-CREATINE-H', 'H54-CREATINE-H-TAG', 'H54-CREATINE'], None,
                                  {'H54-CREATINE': [t for _, t in B12]})}

if __name__ == '__main__':
    for k, v in TESTS.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')
