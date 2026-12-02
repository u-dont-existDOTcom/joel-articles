"""Put his answers on Neuro De-Armoring Cards, 2 December (x1202a, exported 2026-12-02 18:50 UTC) into
HUMANIZED-SO-FAR.md.

Both cards came back Revise, each with his own version, read here from his answers file, never retyped (UDA
patterns/safety-layer-cuts.md, rule 3). They are content changes of his, so they go in without the Human High check
(apply_gate's owner record; R-approved-goes-in), and any window short of High is open work after.

What I change in his words without a card, each listed in APPLIED-X1202A.json:
- W-P30: the links his plain-text version drops, put back where my card had them (Wolosker 1999, Mataix-Cols 2017,
  Smits 2013, the D-Serine Sessions, the red line);
- W-P35: a double space ("therapy  or"). His same-post link to the Glutamate Shield ("#2-the-glutamate-shield-anxiety")
  stays as he wrote it: he uses same-post anchors on purpose (bad trips router, 2026-12-02), and "Serine" stays too,
  since the L-Serine of the Repair paragraph and D-serine both count there.

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/apply_answers_x1202a.py [--write]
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
ANS = HERE / 'ANSWERS-X1202A-20261202-1850.json'
OUT = HERE / 'APPLIED-X1202A.json'
CARD = {'W-P30': 'p30', 'W-P35': 'p35'}

L_SMITS = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3747985'
L_MATAIX = 'https://jamanetwork.com/journals/jamapsychiatry/fullarticle/2599177'
FIXES = {
    'W-P30': [
        ('(Wolosker, et al, 1999)', '([Wolosker, et al, 1999](%s))' % T.L_WOL, 'the Wolosker 1999 link, as on my card'),
        ('(Mataix-Cols, et al, 2017)', '([Mataix-Cols, et al, 2017](%s))' % L_MATAIX, 'the Mataix-Cols 2017 link'),
        ('(Smits, et al, 2013)', '([Smits, et al, 2013](%s))' % L_SMITS, 'the Smits 2013 link'),
        ('the D-Serine Sessions below', 'the [D-Serine Sessions](%s) below' % T.L_DSS, 'the D-Serine Sessions link'),
        ('under the red line', 'under [the red line](%s)' % T.L_RED, 'the red line link'),
    ],
    'W-P35': [
        ('therapy  or', 'therapy or', 'a double space'),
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
