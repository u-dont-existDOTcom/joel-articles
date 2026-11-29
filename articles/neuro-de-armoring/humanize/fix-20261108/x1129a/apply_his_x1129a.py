#!/usr/bin/env python3
"""Put his version on card W-P033 (the Red Line's second paragraph) into HUMANIZED-SO-FAR.md, as he checked it (his
answers, exported 2026-11-29 13:13 UTC: ANSWERS-X1127C-20261129-1313.json; his check read back from his link:
HIS-CHECKS-X1129A.json, Human Written, one window, High, 82 words).

His comment: "the ai hedging is annoying, you don't need to do it like that, and you had a long run on sentence. also
need to connect the ideas as i keep saying". Against my faithful try on the card (#346), his version:
- says the hedge in one word, "the protein that is implicated in armoring", where mine tacked a clause on ("the protein
  this protocol treats as the armor itself, though research hasn't settled whether it is");
- splits my 56-word second sentence in two ("Above the line, your functional IQ drops a lot." / "That's because ...");
- connects them with "That's because".

His version doesn't go through apply_gate.py (it is his); its text is asserted to be the one he checked, by SHA-256.
His plain wording goes on the keep-as-is list (K12): a pass that adds a caveat back would undo it.
Whether "That's because" ties the IQ drop to the right cause is question 79, with a version for him to choose; his
version stays in until he answers.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1129a/apply_his_x1129a.py [--write]
"""
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = HERE.parents[4]
ARTICLE = H / 'HUMANIZED-SO-FAR.md'
KEEP = H / 'KEEP-AS-IS.json'
KEYS = H / 'FIDELITY-KEYS.json'
REC = HERE / 'APPLIED-X1129A.json'
ANSWERS = HERE / 'ANSWERS-X1127C-20261129-1313.json'
CHECKS = json.loads((HERE / 'HIS-CHECKS-X1129A.json').read_text(encoding='utf-8'))['checks']
CARDS = {i['id']: i for i in json.loads(ANSWERS.read_text(encoding='utf-8'))['items']}

OLD_P033 = ('So if you try to process trauma while you\'re above this red line, you\'re adding to the armor instead of taking '
            'it off. That\'s why many trauma therapies emphasize staying within a manageable "window of tolerance" rather '
            'than overwhelming activation. In that state your functional IQ drops a lot, and the Nucleus Accumbens gets '
            'flooded with the catecholamines that transcribe new DeltaFosB proteins, the "armor" itself (DeltaFosB may be '
            'the master switch, but the research isn\'t settled).')

V = CARDS['W-P033']['your_version']
(C,) = [c for c in CHECKS if c['uuid'].startswith('b645beb4')]
assert hashlib.sha256(V.encode('utf-8')).hexdigest() == C['sha256']
assert [(w['label'], w['confidence']) for w in C['windows']] == [('Human', 'High')]

KEEP_NEW = [
    {'id': 'K12', 'kind': 'choice', 'quote': 'the protein that is implicated in armoring',
     'what': ('his plain way of saying the claim about DeltaFosB: "implicated in" says how far it holds, without the '
              'caveat about unsettled research that my version tacked on ("though research hasn\'t settled whether it '
              'is"); a pass that adds such a caveat back undoes his fix'),
     'joel': 'the ai hedging is annoying, you don\'t need to do it like that',
     'when': '2026-11-29 13:13 UTC', 'where': 'card W-P033, his comment (fix-20261108/x1129a/ANSWERS-X1127C-20261129-1313.json)',
     'basis': 'his answer'},
]

OWNER_CHANGES = [
    {'by': 'card W-P033, his version (fix-20261108/x1129a/ANSWERS-X1127C-20261129-1313.json), applied by '
           'fix-20261108/x1129a/apply_his_x1129a.py',
     'why': ('the Red Line\'s second paragraph, his version: the post\'s "That\'s why many trauma therapies emphasize staying '
             'within a manageable "window of tolerance" rather than overwhelming activation" becomes the closing '
             'instruction "Only work on your trauma while you\'re under that line (what trauma therapists call your '
             '"window of tolerance")"; the catecholamines that "transcribe new DeltaFosB proteins, the "armor" itself '
             '(DeltaFosB may be the master switch, but the research isn\'t settled)" become stress chemicals that "build up '
             'DeltaFosB, the protein that is implicated in armoring", the uncertainty kept in "implicated". His check: ' +
             C['link'] + ' (Human Written, one window, High, 82 words).'),
     'numbers_lost': [], 'numbers_new': [], 'keys_lost': {}},
]


def main(write):
    text = ARTICLE.read_text(encoding='utf-8')
    before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert before.startswith('8a930251'), before
    assert text.count(OLD_P033) == 1
    text = text.replace(OLD_P033, V, 1)
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    print(before[:8], '->', after[:8])
    keys = json.loads(KEYS.read_text(encoding='utf-8'))
    seen = {c['by'] for c in keys['owner_changes']}
    keys['owner_changes'] += [c for c in OWNER_CHANGES if c['by'] not in seen]
    if not write:
        tmp = pathlib.Path('/tmp/apply_his_x1129a.md')
        tmp.write_text(text, encoding='utf-8')
        tmpk = pathlib.Path('/tmp/apply_his_x1129a.keys.json')
        tmpk.write_text(json.dumps(keys, ensure_ascii=False), encoding='utf-8')
        subprocess.run([sys.executable, str(ROOT / 'tools/humanization/fidelity_keys.py'), 'check', str(tmpk), str(tmp)])
        return
    ARTICLE.write_text(text, encoding='utf-8')
    KEYS.write_text(json.dumps(keys, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    keep = json.loads(KEEP.read_text(encoding='utf-8'))
    have = {k['id'] for k in keep['keep']}
    keep['keep'] += [k for k in KEEP_NEW if k['id'] not in have]
    KEEP.write_text(json.dumps(keep, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    rec = {'about': 'his answer on card W-P033 (2026-11-29 13:13 UTC), applied by apply_his_x1129a.py', 'runs': [{
        'applied': [{'key': 'W-P033', 'whose': 'his version on the card, as he checked it',
                     'check': 'his check: ' + C['link'] + ' (Human Written, one window, High, 82 words)',
                     'old': OLD_P033, 'new': V}],
        'answers': 'x1129a/ANSWERS-X1127C-20261129-1313.json', 'his_checks': 'x1129a/HIS-CHECKS-X1129A.json',
        'before_sha256': before, 'after_sha256': after}]}
    REC.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written', after[:8])


if __name__ == '__main__':
    main('--write' in sys.argv)
