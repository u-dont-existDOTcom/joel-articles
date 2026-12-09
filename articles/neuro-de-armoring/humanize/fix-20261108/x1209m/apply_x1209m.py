"""Strategy B with his keto observation into HUMANIZED-SO-FAR.md, through the apply gate (18323259, the article as it went
into his post at 20:15 UTC), on his "yes to both" (joel-20261209-2035-message.txt). By itself one Human High window of 208
(https://www.pangram.com/history/ee49137f-2915-4b9e-bdd0-45b0a48d7970); in its section one Human High window of 524
(https://www.pangram.com/history/24d96236-b28a-48bd-987a-f8c1333567d2).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209m/apply_x1209m.py [--write]
"""
import hashlib, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1209m as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.A, 'the article is not at 18323259'
    G.require(str(H / 'pangram-ledger.jsonl'), [T.plain(T.SB_NEW)])
    after_text = T.article_after(); after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    rec = {'round': 'x1209m', 'runs': [{'applied': [{'key': 'SB-KETO-OBS', 'old': T.SB, 'new': T.SB_NEW,
                                                     'whose': 'his observation (his message of 19:25 UTC), fitted by me, on his "yes to both" (20:35 UTC)',
                                                     'check': 'https://www.pangram.com/history/ee49137f-2915-4b9e-bdd0-45b0a48d7970'}],
                                        'gate': 'apply_gate passed', 'before_sha256': before, 'after_sha256': after}]}
    (HERE / 'APPLIED-X1209M.json').write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
