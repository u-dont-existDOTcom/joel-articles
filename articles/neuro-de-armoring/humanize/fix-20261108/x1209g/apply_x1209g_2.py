"""Round x1209g's second changes into HUMANIZED-SO-FAR.md (after COL5, STR4 and DSR1, article 11c0d388):

  P2   s04's Problem line said with the reader's state first: across s03/s04 the line goes from AI Low 45 as it stands
       (9c67f509) to inside a Human High window of 326 (https://www.pangram.com/history/08b42821-2976-4dc7-a239-9c8ee5480c4e)
  HTP  my "And don't take it with anything else that raises serotonin ..." cut from the 5-HTP "Who this is for"
       paragraph: it said a third time what the top warnings (with the full drug list, MDMA included) and his stop-signs
       paragraph (W-P69) say; that paragraph then reads inside a High window of 417
       (https://www.pangram.com/history/a651de9a-7cb2-4e0f-a447-e68e16c584bc)

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209g/apply_x1209g_2.py [--write]
"""
import hashlib, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
sys.path.insert(0, str(HERE))
import texts_x1209g as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'
KEYS = ['P2', 'HTP']
CHECKS = {'P2': 'https://www.pangram.com/history/08b42821-2976-4dc7-a239-9c8ee5480c4e',
          'HTP': 'https://www.pangram.com/history/a651de9a-7cb2-4e0f-a447-e68e16c584bc'}


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.A2, 'the article changed since the first x1209g changes'
    after_text = T.fixed(KEYS, T.A2)
    after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    f = HERE / 'APPLIED-X1209G.json'
    rec = json.loads(f.read_text(encoding='utf-8'))
    rec['runs'].append({'applied': [{'key': k, 'before': old, 'after': new, 'whose': 'mine', 'check': CHECKS[k]}
                                    for k in KEYS for old, new in T.FIXES[k]],
                        'before_sha256': before, 'after_sha256': after})
    f.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
