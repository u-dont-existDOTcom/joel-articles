#!/usr/bin/env python3
"""Put the Gibson paragraph's sense fix and the subheading's "vs" into HUMANIZED-SO-FAR.md, through the apply gate.

His answer to question 80 (2026-11-29 15:57 UTC, fix-20261108/joel-20261129-1557-message.txt): "i guess i wrote part of
it. you can fix the vagueness except the quotes are not vague, those are scare quotes, mocking the word that's in them".
- P-SW18, the Gibson paragraph (TEXTS-X1129A.json sw18_v2): only the vague parts change, in his words where they can
  stay: the proverb tied to the sentence it backs ("since it really is true what they say"), "Role Self" spelled as two
  sentences before it, and "vastly insufficient" said of the one or two carers, not the society; "Dr." comes off Perry
  (a Pangram hack, last: the split at "As Dr." in SEC-PSYCH#332). His scare quotes on "enriched", "explains that" and
  "creating" stay. #357, one window High, 117 words.
- The subheading "The Modern "Role-Self" vs. The Ancient "True-Self"" loses the full stop after "vs", as the article's
  own heading "Agmatine vs PS vs Phosphatidylcholine" writes it (a hack, last: the split at "vs." in SEC-PSYCH#332); a
  7-word line, so it goes in on the section check.
The Psychology section with both: SEC-PSYCH#358, Human Written, one window, High, 587 words.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1129a/apply_x1129b.py [--write]
"""
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization'))
import apply_gate as G  # noqa: E402
import pangram_ledger as PL  # noqa: E402

ARTICLE = H / 'HUMANIZED-SO-FAR.md'
KEYS = H / 'FIDELITY-KEYS.json'
KEEP = H / 'KEEP-AS-IS.json'
LEDGER = H / 'pangram-ledger.jsonl'
REC = HERE / 'APPLIED-X1129A.json'
T = json.loads((HERE / 'TEXTS-X1129A.json').read_text(encoding='utf-8'))
SECTION = (HERE / 'checks-1129c' / 'texts' / 'sec-psych.txt').read_text(encoding='utf-8')
SUB_OLD = 'The Modern "Role-Self" vs. The Ancient "True-Self"'
SUB_NEW = 'The Modern "Role-Self" vs The Ancient "True-Self"'

KEEP_NEW = [
    {'id': 'K13', 'kind': 'device', 'quote': 'our "enriched" environments',
     'what': 'his scare quotes, which mock the word in them; they are not vague, so no pass explains, rewords or asks '
             'about them, whatever a fresh reader marks',
     'joel': "the quotes are not vague, those are scare quotes, mocking the word that's in them",
     'when': '2026-11-29 15:57 UTC', 'where': 'question 80, his answer (fix-20261108/joel-20261129-1557-message.txt)',
     'basis': 'his answer'},
]

OWNER_CHANGES = [
    {'by': 'question 80, his answer of 2026-11-29 15:57 UTC (fix-20261108/joel-20261129-1557-message.txt), applied by '
           'fix-20261108/x1129a/apply_x1129b.py',
     'why': ('the Gibson paragraph, partly his: "you can fix the vagueness except the quotes"; the proverb tied with "since", '
             '"The modern large society with only one or two people caring for the children is vastly insufficient" becomes '
             '"In our modern large society, only one or two people care for the children, which is vastly insufficient", '
             '"Dr." off Bruce Perry; the 4 to 1 and 1 to 4 ratios, the book, Gibson and Perry stay. Check #357, the section '
             '#358 (one window High).'),
     'numbers_lost': [], 'numbers_new': [], 'keys_lost': {}},
]


def section_checked():
    """The subheading goes in on the section check that holds it: SEC-PSYCH#358, every window Human High."""
    sha = hashlib.sha256(SECTION.encode('utf-8')).hexdigest()
    recs = PL.read(str(LEDGER))
    res = [r for r in recs if r.get('type') == 'result' and r.get('sha256') == sha]
    assert res and all(str(w.get('label', '')).startswith('Human') and w.get('confidence') == 'High'
                       for w in res[-1]['windows']), 'the section check has no all-High result'
    assert SUB_NEW in SECTION
    return res[-1]['link']


def main(write):
    text = ARTICLE.read_text(encoding='utf-8')
    before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    G.require(str(LEDGER), [G.plain(T['sw18_v2'])])
    sec_link = section_checked()
    for old, new in ((T['sw18_old'], T['sw18_v2']), (SUB_OLD, SUB_NEW)):
        assert text.count(old) == 1, old[:60]
        text = text.replace(old, new, 1)
    after = hashlib.sha256(text.encode('utf-8')).hexdigest()
    print(before[:8], '->', after[:8], sec_link)
    keys = json.loads(KEYS.read_text(encoding='utf-8'))
    seen = {c['by'] for c in keys['owner_changes']}
    keys['owner_changes'] += [c for c in OWNER_CHANGES if c['by'] not in seen]
    if not write:
        tmp = pathlib.Path('/tmp/apply_x1129b.md')
        tmp.write_text(text, encoding='utf-8')
        tmpk = pathlib.Path('/tmp/apply_x1129b.keys.json')
        tmpk.write_text(json.dumps(keys, ensure_ascii=False), encoding='utf-8')
        subprocess.run([sys.executable, str(ROOT / 'tools/humanization/fidelity_keys.py'), 'check', str(tmpk), str(tmp)])
        return
    ARTICLE.write_text(text, encoding='utf-8')
    KEYS.write_text(json.dumps(keys, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    keep = json.loads(KEEP.read_text(encoding='utf-8'))
    have = {k['id'] for k in keep['keep']}
    keep['keep'] += [k for k in KEEP_NEW if k['id'] not in have]
    KEEP.write_text(json.dumps(keep, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    rec = json.loads(REC.read_text(encoding='utf-8'))
    rec['runs'].append({'applied': [
        {'key': 'P-SW18', 'whose': 'his paragraph (partly his), its vague parts fixed for his answer to question 80',
         'check': 'https://www.pangram.com/history/0aee33d8-2455-49b8-973c-fd12bf7d42c9 (#357, one window High)',
         'old': T['sw18_old'], 'new': T['sw18_v2']},
        {'key': 'SUB', 'whose': 'the subheading, "vs" without a full stop', 'check': sec_link + ' (#358, the section)',
         'old': SUB_OLD, 'new': SUB_NEW}],
        'section_check': sec_link + ' (#358, Human Written, one window High, 587 words)',
        'before_sha256': before, 'after_sha256': after})
    REC.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written', after[:8])


if __name__ == '__main__':
    main('--write' in sys.argv)
