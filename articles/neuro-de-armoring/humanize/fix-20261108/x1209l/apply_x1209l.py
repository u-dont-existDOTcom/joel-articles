"""Strategy A V4 into HUMANIZED-SO-FAR.md, through the apply gate (880f0b08, the article as it went into his post):
his recommendation (joel-20261209-1925-message.txt: "i'd recommend people try real keto if they don't get much immediate
benefit from BHB salts"), with the reason (the ketones from one drink of the salts are back to baseline within 3-4 hours,
Stubbs, et al, 2017), and the crisis sentence saying why the salts (a keto diet takes a few days to get the liver making
ketones). By itself one Human High window of 180 (https://www.pangram.com/history/5d5d35b4-b94c-49d6-86c9-9415bca427ed);
in its section with Strategy B as it stands one Human High window of 464
(https://www.pangram.com/history/36ca840b-adef-4849-8e46-0a285dfd702b). Strategy B stays as it is: by itself one High
window of 148 (https://www.pangram.com/history/eb7e975a-650e-465d-aaab-248a3183a252); every reworking of it read below
High by itself.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209l/apply_x1209l.py [--write]
"""
import hashlib, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]; ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / 'tools' / 'humanization')); sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1209l as T  # noqa: E402
ARTICLE = H / 'HUMANIZED-SO-FAR.md'; LEDGER = H / 'pangram-ledger.jsonl'


def main(write):
    text = ARTICLE.read_text(encoding='utf-8'); before = hashlib.sha256(text.encode('utf-8')).hexdigest()
    assert text == T.A, 'the article is not at 880f0b08'
    G.require(str(LEDGER), [T.plain(T.SA_V4)])
    assert text.count(T.SA) == 1
    after_text = text.replace(T.SA, T.SA_V4); after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    rec = {'round': 'x1209l', 'runs': [{'applied': [{'key': 'SA-V4', 'old': T.SA, 'new': T.SA_V4,
                                                     'whose': 'mine, with his recommendation (his message of 19:25 UTC)',
                                                     'check': 'https://www.pangram.com/history/5d5d35b4-b94c-49d6-86c9-9415bca427ed'}],
                                        'gate': 'apply_gate passed', 'before_sha256': before, 'after_sha256': after}]}
    (HERE / 'APPLIED-X1209L.json').write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
