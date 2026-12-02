"""Put his answer on Neuro De-Armoring Cards, 2 December (2) (x1202b, exported 2026-12-02 20:32 UTC) into
HUMANIZED-SO-FAR.md.

W-P39 came back Revise with his own version (Human High in one window, his check 9bd60089), read here from his answers
file, never retyped. It goes in as his (apply_gate's owner record; R-approved-goes-in). The only change in his words:
the two study links his plain-text version drops, put back (He 2005, Shao 2021), listed in APPLIED-X1202B.json.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/apply_answers_x1202b.py [--write]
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
ANS = HERE / 'ANSWERS-X1202B-20261202-2032.json'
OUT = HERE / 'APPLIED-X1202B.json'
CARD = {'W-P39': 'p39'}

L_HE = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC1193648'
L_SHAO = 'https://pubmed.ncbi.nlm.nih.gov/34228959/'
FIXES = {
    'W-P39': [
        ('(He, et al, 2005)', '([He, et al, 2005](%s))' % L_HE, 'the He 2005 link, as the article had it'),
        ('(Shao, et al, 2021)', '([Shao, et al, 2021](%s))' % L_SHAO, 'the Shao 2021 link'),
    ],
}


def main():
    write = '--write' in sys.argv
    ans = json.loads(ANS.read_text(encoding='utf-8'))
    items = {it['id']: it for it in ans['items']}
    art = ARTICLE.read_text(encoding='utf-8')
    before_sha = hashlib.sha256(art.encode()).hexdigest()
    rec = []
    for cid, key in CARD.items():
        it = items[cid]
        assert it['status'] == 'revise' and it.get('your_version'), cid
        old = T.OLD[key]
        assert art.count(old) == 1, (cid, 'the paragraph as it stood is not in the article once')
        new = it['your_version']
        done = []
        for a, b, why in FIXES[cid]:
            assert new.count(a) == 1, (cid, a)
            new = new.replace(a, b)
            done.append({'from': a, 'to': b, 'why': why})
        G.require(str(LEDGER), [new], owner_approved={
            'card': cid, 'words': it['comment'][:300],
            'where': '%s, his answers exported %s' % (ANS.name, ans['exported_at'])})
        art = art.replace(old, new)
        rec.append({'card': cid, 'key': key, 'status': it['status'], 'his_comment': it['comment'],
                    'before': old, 'after': new, 'fixed_without_a_card': done})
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
