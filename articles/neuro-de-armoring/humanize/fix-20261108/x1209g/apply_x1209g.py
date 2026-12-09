"""Round x1209g into HUMANIZED-SO-FAR.md: three of the four windows below High in my own text, each fixed for the reader
and tested at part scale; the fourth (the Lagging opening) reads High at part scale as it stands and is unchanged.

  COL5  the Color-Path lines: C5, one Human High window of 1026 words from "While the science" to Part 2's "Who it's for"
        (https://www.pangram.com/history/e1d74702-de1a-4e41-a747-600e5716e8ff); as they stand, 9.0% AI there (1f6a479c)
  STR   the Calabrese and two-strategies lines: S09P, one Human High window of 608 words over s09 into Part 3
        (https://www.pangram.com/history/9cf8a358-932c-4459-a40b-697cf2e90516)
  DSR   the D-Serine opening: S12P, Human High 920 over s12, Medium 20 on the cut's last line only
        (https://www.pangram.com/history/3dbec166-e2b3-4a46-a99f-3f52b3a6673a); DSR0 and DSR1 each one High window

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209g/apply_x1209g.py [--write]
"""
import hashlib, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
sys.path.insert(0, str(HERE))
import texts_x1209g as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'
KEYS = ['COL5', 'STR', 'DSR']
CHECKS = {'COL5': 'https://www.pangram.com/history/e1d74702-de1a-4e41-a747-600e5716e8ff',
          'STR': 'https://www.pangram.com/history/9cf8a358-932c-4459-a40b-697cf2e90516',
          'DSR': 'https://www.pangram.com/history/3dbec166-e2b3-4a46-a99f-3f52b3a6673a'}


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.A, 'the article changed since x1209g was pinned'
    after_text = T.fixed(KEYS)
    after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    applied = [{'key': k, 'before': old, 'after': new, 'whose': 'mine', 'check': CHECKS[k]}
               for k in KEYS for old, new in T.FIXES[k]]
    (HERE / 'APPLIED-X1209G.json').write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{
        'applied': applied, 'before_sha256': before, 'after_sha256': after}]}, indent=1, ensure_ascii=False) + '\n',
        encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
