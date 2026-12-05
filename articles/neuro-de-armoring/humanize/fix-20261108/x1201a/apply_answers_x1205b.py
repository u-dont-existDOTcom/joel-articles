"""Put card W-P51b (round x1205b) into HUMANIZED-SO-FAR.md: his catch and P54+P55 rewritten after his answer to
question 75. At 02:54 UTC he wrote that the low-cortisol signs aren't from PS and readers should watch for anhedonia;
at 02:56 UTC, after re-reading the card: "but i checked your version it seems fine". The card's version already says
both (flattening can't be ruled out, stop if it happens; his signs are framed as adrenal disease, see a doctor), so it
goes in as the card shows it, with its three links. Each paragraph read Human High in one window by itself
(dabd47ed, 91eeb9b8) and together (2ec77244).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/apply_answers_x1205b.py [--write]
"""
import hashlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO / 'tools/humanization'))
import apply_gate as G  # noqa: E402

ARTICLE = H / 'HUMANIZED-SO-FAR.md'
LEDGER = H / 'pangram-ledger.jsonl'
REVIEW = HERE / 'REVIEW-X1205B.json'
OUT = HERE / 'APPLIED-X1205B.json'
LINK = re.compile(r'\[([^\]]*)\]\([^)]*\)')
HIS = 'but i checked your version it seems fine (chat, 2026-12-05 02:56 UTC, about card W-P51b)'


def main():
    write = '--write' in sys.argv
    rv = json.loads(REVIEW.read_text(encoding='utf-8'))
    (card,) = rv['suggestions']
    assert card['id'] == 'W-P51b'
    art = ARTICLE.read_text(encoding='utf-8')
    before_sha = hashlib.sha256(art.encode()).hexdigest()
    assert before_sha == rv['article']['sha256'], 'the article changed since the card was built'
    blocks = art.split('\n\n')
    rec = []
    # the card's "before" is the page's plain view (no links or italics); match by block index and plain text
    for e in card['edits']:
        assert LINK.sub(r'\1', blocks[e['block']]).replace('*', '') == e['before'].replace('*', ''), e['before'][:60]
    news = [e['after'] for e in card['edits'] if e['after']]
    G.require(str(LEDGER), [LINK.sub(r'\1', t) for t in news], owner_approved={
        'card': 'W-P51b', 'words': HIS, 'where': 'chat'})
    for e in card['edits']:
        i = e['block']
        rec.append({'before': blocks[i], 'after': e['after']})
        blocks[i] = e['after']
    blocks = [b for b in blocks if b != '']
    art = '\n\n'.join(blocks)
    if not write:
        print('ok, not written (give --write)')
        return
    ARTICLE.write_text(art, encoding='utf-8')
    OUT.write_text(json.dumps({'card': 'W-P51b', 'his_words': HIS, 'article_before': before_sha,
                               'article_after': hashlib.sha256(art.encode()).hexdigest(), 'applied': rec},
                              ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print('written: HUMANIZED-SO-FAR.md %s -> %s' % (before_sha[:8], hashlib.sha256(art.encode()).hexdigest()[:8]))


if __name__ == '__main__':
    main()
