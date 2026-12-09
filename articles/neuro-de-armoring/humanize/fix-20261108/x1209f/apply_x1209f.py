"""Round x1209f into HUMANIZED-SO-FAR.md: my potassium caution moved after the plant medicines in the top disclaimer, its
words as they stand. Tested: s01 and the two paragraphs after it read one Human High window of 980 words (e3c8a1a1); as it
stands, s01 read 2.9% AI with AI Low 30 on the DMSO caution and Medium 37 / Low 22 on the potassium caution (be0abfbf).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209f/apply_x1209f.py [--write]
"""
import hashlib, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
sys.path.insert(0, str(HERE))
import texts_x1209f as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.A, 'the article changed since x1209f was pinned'
    after_text = T.moved(T.K_PARA)
    assert sorted(after_text.split('\n\n')) == sorted(text.split('\n\n')), 'an order change only'
    after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    (HERE / 'APPLIED-X1209F.json').write_text(json.dumps({'about': __doc__.split('\n\n')[0], 'runs': [{
        'applied': [{'key': 'K-MOVE', 'moved': T.K_PARA, 'after': 'the plant medicines paragraph',
                     'whose': 'mine (x1125a, x1126c)', 'check': 'https://www.pangram.com/history/e3c8a1a1-ba98-40e9-ae61-8bd8a484c3e5'}],
        'before_sha256': before, 'after_sha256': after}]}, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
