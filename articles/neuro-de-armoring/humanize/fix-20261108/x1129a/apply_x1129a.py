#!/usr/bin/env python3
"""Put this turn's paragraphs into "A. The Metabolic Red Line" (TEXTS-X1129A.json), each through the apply gate
(tools/humanization/apply_gate.py: a check of the paragraph by itself read Human High in every window).

- P032, its first paragraph, for question 77 ("77 it's gemini's term, if you have a better one you can use it",
  2026-11-29 13:18 UTC): the term is the protocol's, not Perry's; "Fear" stays Perry's. Try 2 (#354, one window High),
  from #340 with only the attribution changed; try 1's shorter close (#350) left the heart-rate sentence Medium.
- P033, its second paragraph, for question 79 ("79 ok you can mention prefrontal cortex issue also, ...", 15:23 UTC):
  his W-P033 version with "That's because" on the armor claim, and the IQ drop above the line given the cause the
  sources give, the same chemicals weakening the prefrontal cortex (Arnsten 2009, linked). #351, one window High.
- P033B, a new paragraph after it, for the rest of his answer: the armor itself lowers IQ ("thinking critically requires
  flexibility, armor inhibits flexibility"), with his condition that a role that works with rigid thinking can go well,
  maybe even better, and then reinforces the armor if the armor helps perform it. #352, one window High.
The section with all three: #355, Human Written, one window, High, 267 words.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1129a/apply_x1129a.py [--write]
"""
import hashlib
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
import apply_gate as G  # noqa: E402

ARTICLE = H / 'HUMANIZED-SO-FAR.md'
KEYS = H / 'FIDELITY-KEYS.json'
LEDGER = H / 'pangram-ledger.jsonl'
REC = HERE / 'APPLIED-X1129A.json'
T = json.loads((HERE / 'TEXTS-X1129A.json').read_text(encoding='utf-8'))


def plain(s):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)


P032_OLD, P032_NEW = T['p032_old'], T['p032_new2']
P033_OLD, P033_NEW, P033B = T['p033_his'], T['p033_v2'], T['p033b']

OWNER_CHANGES = [
    {'by': 'question 79, his answer of 2026-11-29 15:23 UTC (fix-20261108/joel-20261129-1523-message.txt), applied by '
           'fix-20261108/x1129a/apply_x1129a.py',
     'why': ('the Red Line\'s second paragraph: his "That\'s because" moved from the IQ drop to the armor claim, which the '
             'sources support (Perrotti 2004: repeated stress builds up DeltaFosB in the Nucleus Accumbens); the IQ drop above '
             'the line given the cause the sources give (Arnsten 2009: the same chemicals weaken the prefrontal cortex), as he '
             'asked ("you can mention prefrontal cortex issue also"); and a new paragraph for "the armor definitely drops IQ as '
             'well" with his condition about rigid roles (police, soldier, bureaucrat). Checks: #351, #352, the section #355 '
             '(one window High).'),
     'numbers_lost': [], 'numbers_new': ['2009'], 'keys_lost': {}},
]


def main(write):
    text = ARTICLE.read_text(encoding='utf-8')
    before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    G.require(str(LEDGER), [plain(P032_NEW)])
    G.require(str(LEDGER), [plain(P033_NEW)])
    G.require(str(LEDGER), [plain(P033B)])
    for old, new in ((P032_OLD, P032_NEW), (P033_OLD, P033_NEW + '\n\n' + P033B)):
        assert text.count(old) == 1, old[:60]
        text = text.replace(old, new, 1)
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    print(before[:8], '->', after[:8])
    keys = json.loads(KEYS.read_text(encoding='utf-8'))
    seen = {c['by'] for c in keys['owner_changes']}
    keys['owner_changes'] += [c for c in OWNER_CHANGES if c['by'] not in seen]
    if not write:
        tmp = pathlib.Path('/tmp/apply_x1129a.md')
        tmp.write_text(text, encoding='utf-8')
        tmpk = pathlib.Path('/tmp/apply_x1129a.keys.json')
        tmpk.write_text(json.dumps(keys, ensure_ascii=False), encoding='utf-8')
        subprocess.run([sys.executable, str(ROOT / 'tools/humanization/fidelity_keys.py'), 'check', str(tmpk), str(tmp)])
        return
    ARTICLE.write_text(text, encoding='utf-8')
    KEYS.write_text(json.dumps(keys, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    rec = json.loads(REC.read_text(encoding='utf-8'))
    rec['runs'].append({'applied': [
        {'key': 'P032', 'whose': 'mine, for his answer to question 77', 'check': 'https://www.pangram.com/history/05a5bc3c-3064-43f5-b696-fd3a53bf72c3 (#354, one window High)', 'old': P032_OLD, 'new': P032_NEW},
        {'key': 'P033', 'whose': 'his W-P033 version, changed for his answer to question 79', 'check': 'https://www.pangram.com/history/37bdbd6a-f057-4b88-b87f-97549ff194af (#351, one window High)', 'old': P033_OLD, 'new': P033_NEW},
        {'key': 'P033B', 'whose': 'mine, his points of 15:23 UTC fitted to the article', 'check': 'https://www.pangram.com/history/3e887ba7-30e1-4308-8a23-27b7f98b1bc7 (#352, one window High)', 'old': '', 'new': P033B}],
        'section_check': 'https://www.pangram.com/history/6cfc3692-09f3-4a9c-9e00-99f429409522 (#355, Human Written, one window High, 267 words)',
        'before_sha256': before, 'after_sha256': after})
    REC.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written', after[:8])


if __name__ == '__main__':
    main('--write' in sys.argv)
