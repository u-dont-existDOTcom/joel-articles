"""build_h88.py - turn 82 (2026-11-29, his message of 12:56 UTC, saved word for word in HIS-MESSAGE-20261129-1256.md): his
version of Shungite, Holy Water's B196 and B197, checked by him Human High (59a06cec), and his five points on mine (try 4,
f4a5e3ed): referents too far apart in the first sentence; passive voice for an experience he was having; an aside not
marked as one; a last line not both ways; "the water", which is vague, so he defined "holy water" here. His two paragraphs
are copied from his message, never retyped; the one change is the bold on "I made the mistake of directly smelling ozone
gas", which the guide's B197 had and a paste into the chat loses (his words are unchanged).
"""
import json, pathlib, re, subprocess
HERE = pathlib.Path(__file__).resolve().parent
ART = HERE.parents[1]
BL = json.loads(subprocess.run(['git', 'show', 'aaf9482a:articles/bad-trips/GUIDE-SO-FAR-blocks.json'], cwd=ART,
                               capture_output=True, text=True, check=True).stdout)
B = {x['id']: x['md'] for x in BL}
IDS = [x['id'] for x in BL]
msg = (HERE / 'HIS-MESSAGE-20261129-1256.md').read_text(encoding='utf-8').splitlines()
HIS_196, HIS_197 = msg[2], msg[3]
assert HIS_196.startswith('I have even watched the "holy water"') and HIS_197.startswith('Earlier in my experiments')
B196_HIS = HIS_196
B197_HIS = HIS_197.replace('I made the mistake of directly smelling ozone gas', '**I made the mistake of directly smelling ozone gas**', 1)


def page(ids, fix=None):
    fix = fix or {}
    parts = []
    for i in ids:
        t = re.sub(r'^- ', '', fix.get(i, B[i]), flags=re.M)
        parts.append(t.lstrip('# ').strip() if t.startswith('#') else t)
    return '\n\n'.join(parts)


TESTS = {'his-b196-b197': B196_HIS + '\n\n' + B197_HIS,
         'sec6-shungite': page(IDS[IDS.index('B189'):IDS.index('B198') + 1], {'B196': B196_HIS, 'B197': B197_HIS})}

if __name__ == '__main__':
    for k, v in TESTS.items():
        (HERE / ('TEST-%s.txt' % k)).write_text(v + '\n', encoding='utf-8')
        print(k, len(v.split()), 'words')
