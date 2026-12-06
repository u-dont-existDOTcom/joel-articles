#!/usr/bin/env python3
"""Put round x1206b's PS changes into HUMANIZED-SO-FAR.md, after his answers to questions 76 and 77 and his dose pick
(plain PS, 800 mg a day): the dose paragraph, the food paragraph, the catch, the opening of "How you feel ...", and the
weeks 1-2 protocol line. Each through the apply gate (a check by itself read Human High in every window; the protocol
line in its stretch), then the comparison gate and the fidelity check.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1206b/apply_x1206b.py [--write]
"""
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1206b as T  # noqa: E402

ARTICLE = H / 'HUMANIZED-SO-FAR.md'
LEDGER = H / 'pangram-ledger.jsonl'
GATE = H / 'COMPARE-GATE.json'
KEYS = H / 'FIDELITY-KEYS.json'
REC = HERE / 'APPLIED-X1206B.json'
CATCH_NEW = T.CATCH.replace(T.HOOK_OLD, T.HOOK_NEW2).replace(T.LAST_OLD, T.LAST_NEW)
WHY77 = "his answer to 77 ('i'm recommending PS itself') and his dose pick in the chat (800 mg/day)"


def main(write):
    text = ARTICLE.read_text(encoding='utf-8')
    before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    paras = text.split('\n\n')

    def one(prefix):
        hits = [i for i, p in enumerate(paras) if p.startswith(prefix)]
        assert len(hits) == 1, prefix
        return hits[0]
    i_dose, i_food, i_catch, i_feel = one('Dose: Take about 400 mg'), one('Food instead of capsules'), \
        one('⚠️ The catch, again'), one('How you feel can')
    feel_new = paras[i_feel].replace(T.FEEL_OLD_OPEN, T.FEEL_NEW_OPEN)
    assert feel_new != paras[i_feel]
    changes = [
        ('dose', paras[i_dose], T.DOSE2, 'checks-1206h10 d2, Human High in one window (513993d4)', WHY77 + '; why 800 mg with Monteleone 1992 and Starks 2008, why not the PS-and-PA mix in his words'),
        ('food', paras[i_food], T.FOOD, 'checks-1206h2 food, Human High in one window (b65fcb64)', 'about 170g of mackerel for the 800 mg dose'),
        ('catch', paras[i_catch], CATCH_NEW, 'checks-1206h7 c6, Human High in one window (f59ce019)', "the main trial named as the mix at 400 mg; the hook point first; the last sentence with its doers, and its 'higher doses didn't work' clause gone, which his 800 mg made wrong"),
        ('feel', paras[i_feel], feel_new, 'checks-1206h2 feel, Human High in one window (f495381f)', "his answer to 76: 'it can indicate high cortisol. other things can also cause it.'"),
    ]
    for _, old, new, _, _ in changes:
        paras[paras.index(old)] = new
    text = '\n\n'.join(paras)
    assert text.count(T.P5_OLD) == 1
    text = text.replace(T.P5_OLD, T.P5_NEW)
    i = text.index(T.P5_NEW)
    p5_stretch = text[i:text.index('\n\n', text.index('For the zinc, I'))]
    changes.append(('p5', T.P5_OLD, T.P5_NEW, 'checks-1206h8 p5 (its stretch), Human High in one window (604d0b14)', WHY77 + ', followed through to the weeks 1-2 line'))
    G.require(str(LEDGER), [T.plain(T.DOSE2), T.plain(T.FOOD), T.plain(CATCH_NEW), T.plain(feel_new), T.plain(p5_stretch)])
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    tmp = pathlib.Path('/tmp/apply_x1206b.md')
    tmp.write_text(text, encoding='utf-8')
    cfg = json.loads(GATE.read_text(encoding='utf-8'))
    cfg['article'] = str(tmp)
    tmpc = pathlib.Path('/tmp/apply_x1206b.gate.json')
    tmpc.write_text(json.dumps(cfg), encoding='utf-8')
    g = subprocess.run([sys.executable, str(ROOT / 'tools/humanization/compare_read.py'), 'gate', '--config', str(tmpc)],
                       capture_output=True, text=True, cwd=str(ROOT))
    print(g.stdout.strip()[-700:], g.stderr.strip()[-300:])
    print(before[:8], '->', after[:8])
    if not write:
        return
    assert 'PASS' in g.stdout, 'the comparison gate does not pass'
    ARTICLE.write_text(text, encoding='utf-8')
    rec = json.loads(REC.read_text(encoding='utf-8')) if REC.exists() else {'about': __doc__.split('\n\n')[0], 'runs': []}
    rec['runs'].append({'applied': [{'key': k, 'whose': 'mine, on his answers', 'check': c, 'why': w, 'old': o, 'new': n}
                                    for k, o, n, c, w in changes],
                        'section_check': 'checks-1206h10 s5: Human High 209, Medium 3 ("Why 800 mg?"), High 487 (60d12684)',
                        'before_sha256': before, 'after_sha256': after})
    REC.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written', after[:8])


if __name__ == '__main__':
    main('--write' in sys.argv)
