"""Round x1209g's second changes into HUMANIZED-SO-FAR.md (after COL5, STR4 and DSR1, article 11c0d388):

  P2   s04's Problem line said with the reader's state first: across s03/s04 the line goes from AI Low 45 as it stands
       (9c67f509) to inside a Human High window of 326 (https://www.pangram.com/history/08b42821-2976-4dc7-a239-9c8ee5480c4e)
  HTP  my "And don't take it with anything else that raises serotonin ..." cut from the 5-HTP "Who this is for"
       paragraph: it said a third time what the top warnings (with the full drug list, MDMA included) and his stop-signs
       paragraph (W-P69) say; that paragraph then reads inside a High window of 417
       (https://www.pangram.com/history/a651de9a-7cb2-4e0f-a447-e68e16c584bc)

  RL   s03's "You'll know you've crossed it by your heart rate." joined to the sentence that says when (R7, one High window
       of 906 over s03)
  PSD  s07's "Why 800mg? Because that's the dose" said as a fact (D1)

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209g/apply_x1209g_2.py [--third | --fourth] [--write]

  FEEL s04's "What does all that feel like?" (mine, SC-37) folded into the sentence that answers it (F1, one High window of 445)
"""
import hashlib, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
sys.path.insert(0, str(HERE))
import texts_x1209g as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'
THIRD = '--third' in sys.argv  # RL and PSD, after P2 and HTP (a13f2d34)
FOURTH = '--fourth' in sys.argv  # FEEL, after RL and PSD (465c4930)
KEYS = ['FEEL'] if FOURTH else ['RL', 'PSD'] if THIRD else ['P2', 'HTP']
BASE = T.A4 if FOURTH else T.A3 if THIRD else T.A2
CHECKS = {'P2': 'https://www.pangram.com/history/08b42821-2976-4dc7-a239-9c8ee5480c4e',
          'HTP': 'https://www.pangram.com/history/a651de9a-7cb2-4e0f-a447-e68e16c584bc',
          'RL': 'https://www.pangram.com/history/c99115fc-d573-4078-a1b9-b203b5e606de',
          'PSD': 'https://www.pangram.com/history/0289f88e-3260-4329-a3ac-426ec5f975a1',
          'FEEL': 'https://www.pangram.com/history/34d5d1e2-db6f-4b7c-a8c2-51b004ff6ca3'}


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == BASE, 'the article changed since this stage was pinned'
    after_text = T.fixed(KEYS, BASE)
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
