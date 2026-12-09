"""Round x1209h's own changes into HUMANIZED-SO-FAR.md, through the apply gate (gate bad-trips-2026-11-12l), after his UMP
paragraphs (e55f7954):

  V1b  the Color-Path paragraph: one Human High window of 132 by itself
       (https://www.pangram.com/history/a29f31b4-61d1-4f5f-9211-5e855a5ad320)
  V2   How to play: one Human High window of 145 by itself
       (https://www.pangram.com/history/8d9d9a5e-b45b-476b-a6e3-bd835f93acf4)
  In the ~1000-word part: one High window of 1029 (https://www.pangram.com/history/453d271a-0a71-4fa9-a53a-2739e82c0b74).

It also runs the gate over x1209g's other paragraphs as the article has them (checked by themselves in checks-1209aq, each
one High window), since x1209g's apply scripts never called it.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209h/apply_x1209h_2.py [--write]
"""
import hashlib, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1209h as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.A2, 'the article is not at his UMP fix (e55f7954)'
    after_text = T.A4
    G.require(str(LEDGER), [T.plain(T.COLA_NEW2), T.plain(T.COLB_NEW)])
    G.require(str(LEDGER), [T.solo(s) for s in T.SOLO_STARTS[2:]])
    after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    f = HERE / 'APPLIED-X1209H.json'; rec = json.loads(f.read_text(encoding='utf-8'))
    rec['runs'].append({'applied': [
        {'key': 'V1b', 'old': T.COLA_OLD, 'new': T.COLA_NEW2, 'whose': 'mine',
         'check': 'https://www.pangram.com/history/a29f31b4-61d1-4f5f-9211-5e855a5ad320'},
        {'key': 'V2', 'old': T.COLB_OLD, 'new': T.COLB_NEW, 'whose': 'mine',
         'check': 'https://www.pangram.com/history/8d9d9a5e-b45b-476b-a6e3-bd835f93acf4'}],
        'gate': 'apply_gate passed for V1b, V2 and x1209g\'s paragraphs Q03-Q10 by themselves',
        'before_sha256': before, 'after_sha256': after})
    f.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
