"""The word-for-sense read's fixes into HUMANIZED-SO-FAR.md (c81296d0 -> A5), through the apply gate: every changed
paragraph checked by itself in checks-1209au (a block under 50 words with the block after it; Scenario B's six-word
Symptoms line with its section, --section-ok). Slips in his own paragraphs go in under his standing rule, "no need to ask
me for obvious corrections"; they are checked all the same.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1209h/apply_x1209h_3.py [--write]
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
    assert text == T.A4, 'the article is not at c81296d0'
    paras = [(i, T.plain(n)) for i, n, _ in T.changed_paras()]
    short = [p for i, p in paras if p.startswith('Symptoms: Confusion, Dissociation')]
    G.require(str(LEDGER), [p for i, p in paras if p not in short])
    G.require(str(LEDGER), short, section_ok='a six-word Symptoms line under its Scenario heading, checked with Scenario B and C\'s opening')
    after_text = T.A5
    after = hashlib.sha256(after_text.encode('utf-8')).hexdigest()
    print(before[:8], '->', after[:8])
    if not write:
        return
    ARTICLE.write_text(after_text, encoding='utf-8')
    f = HERE / 'APPLIED-X1209H.json'; rec = json.loads(f.read_text(encoding='utf-8'))
    rec['runs'].append({'applied': [{'key': k, 'old': o, 'new': n, 'why': 'word-for-sense read (sense-read/FINDINGS-RAW.json)'}
                                    for k, o, n in T.SLIPS],
                        'gate': 'apply_gate passed for every changed paragraph by itself (checks-1209au)',
                        'before_sha256': before, 'after_sha256': after})
    f.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
