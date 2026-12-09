"""Scenario B into HUMANIZED-SO-FAR.md, through the apply gate (after his answers, 61b3c8f0): its two labels made one
Symptoms block in the shape of his Scenario A, with "dissociation" for "Disassociation" (B4). Checked with Scenario C's
symptoms (one Human High window of 63, https://www.pangram.com/history/939c0f03-dda4-4ce4-9b7d-458d8526f4b9) and in s12
(one Human High window of 1007, https://www.pangram.com/history/78a8a054-564b-4600-82f6-0010a4352d00).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209i/apply_x1209i_2.py [--write]
"""
import hashlib, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1209i as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.A2, 'the article is not at his answers (61b3c8f0)'
    G.require(str(LEDGER), [T.plain(T.SB_B4)])
    after_text = T.A3; after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    f = HERE / 'APPLIED-X1209I.json'; rec = json.loads(f.read_text(encoding='utf-8'))
    rec['runs'].append({'applied': [{'key': 'B4', 'old': T.SB_SYM_OLD + '\n\n' + T.SB_MECH_OLD, 'new': T.SB_B4, 'whose': 'mine (the published labels)',
                                     'check': 'https://www.pangram.com/history/939c0f03-dda4-4ce4-9b7d-458d8526f4b9'}],
                        'gate': 'apply_gate passed', 'before_sha256': before, 'after_sha256': after})
    f.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
