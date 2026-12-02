"""Put his answers on Neuro De-Armoring Cards, 2 December (3) (x1202c, exported 2026-12-02 22:53 UTC) into
HUMANIZED-SO-FAR.md.

W-P66 and W-P71 came back Approved. Each card's edit goes in as he approved it, from the comparison reads' pairs (read-1202l,
read-1202m: the Markdown with its links), never retyped, after a check that each pair is the card's text; the script checks that the card's text, links taken out, is the
my_version his answers file shows. Both changed texts read Human High in one window (P66: 27d18fce, e9bf6ac2; P71:
7a189a71), and their comparison reads are read-1202l/p66 and read-1202m/p71.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/apply_answers_x1202c.py [--write]
"""
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
H = HERE.parents[1]
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO / 'tools/humanization'))
sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402
import texts_x1201a as T  # noqa: E402

ARTICLE = H / 'HUMANIZED-SO-FAR.md'
LEDGER = H / 'pangram-ledger.jsonl'
ANS = HERE / 'ANSWERS-X1202C-20261202-2253.json'
REVIEW = HERE / 'REVIEW-X1202C.json'
OUT = HERE / 'APPLIED-X1202C.json'
_L = json.loads((HERE / 'read-1202l' / 'PAIRS.json').read_text(encoding='utf-8'))
_M = json.loads((HERE / 'read-1202m' / 'PAIRS.json').read_text(encoding='utf-8'))
PAIRS = {'W-P66': (_L['old']['p66'], _L['new']['p66']), 'W-P71': (_M['old']['p71'], _M['new']['p71'])}


def main():
    write = '--write' in sys.argv
    ans = json.loads(ANS.read_text(encoding='utf-8'))
    items = {it['id']: it for it in ans['items']}
    cards = {c['id']: c for c in json.loads(REVIEW.read_text(encoding='utf-8'))['suggestions']}
    art = ARTICLE.read_text(encoding='utf-8')
    before_sha = hashlib.sha256(art.encode()).hexdigest()
    rec = []
    for cid in ('W-P66', 'W-P71'):
        it = items[cid]
        assert it['status'] == 'approved', cid
        # the card's blocks are plain text (its links taken out), so the Markdown comes from the comparison reads'
        # pairs, which keep the links; the card's text must be that pair's, links out
        (e,) = cards[cid]['edits']
        old, new = PAIRS[cid]
        assert T.plain(old) == e['before'] and T.plain(new) == e['after'], (cid, 'the pair is not the card\'s')
        assert art.count(old) == 1, (cid, 'the paragraph as it stood is not in the article once')
        assert T.plain(new) == it['my_version'], (cid, 'the card\'s text is not what he approved')
        G.require(str(LEDGER), [T.plain(new)], owner_approved={
            'card': cid, 'words': 'approved (no comment)',
            'where': '%s, his answers exported %s' % (ANS.name, ans['exported_at'])})
        art = art.replace(old, new)
        rec.append({'card': cid, 'status': it['status'], 'approved_at': it['updated'], 'before': old, 'after': new})
    if not write:
        print('ok, not written (give --write)')
        return
    ARTICLE.write_text(art, encoding='utf-8')
    OUT.write_text(json.dumps({'answers': ANS.name, 'article_before': before_sha,
                               'article_after': hashlib.sha256(art.encode()).hexdigest(), 'applied': rec},
                              ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print('written: HUMANIZED-SO-FAR.md %s -> %s' % (before_sha[:8], hashlib.sha256(art.encode()).hexdigest()[:8]))


if __name__ == '__main__':
    main()
