"""Put his answers on Neuro De-Armoring Cards, 3 December (x1203a, exported 2026-12-05 01:56 UTC) into
HUMANIZED-SO-FAR.md.

Both teaching cards came back Revise with his own versions, each Human High in one window by his own check
(2e6c630f for W-P48, 2e38773c for W-P51; HIS-CHECKS-X1205.json). They go in as he wrote them, read from his answers
file, never retyped. W-P48 replaces P48. W-P51 replaces the three blocks the card merged (P51, P52, P53).

Fixed without a card, each listed in APPLIED-X1203A.json:
- his typo "too little cortisol and have" becomes "too little cortisol can have" (his rule: fix obvious typos, no
  Pangram recheck);
- his new claims get the two Endocrine Society guidelines his research named, on the words that carry them (the plain
  text Pangram read doesn't change).

Not done here: P54 ("Either one means...") and P55 (the rule of thumb) no longer fit his P51, which says how you feel
can't tell high cortisol from low. That change is mine and changes the meaning, so it goes on a card (x1205a).

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/apply_answers_x1203a.py [--write]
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

ARTICLE = H / 'HUMANIZED-SO-FAR.md'
LEDGER = H / 'pangram-ledger.jsonl'
ANS = HERE / 'ANSWERS-X1203A-20261205-0157.json'
OUT = HERE / 'APPLIED-X1203A.json'

L_LOW = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4880116/'
L_HIGH = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2386281/'
FIXES = {
    'W-P51': [
        ('too little cortisol and have', 'too little cortisol can have', 'his typo ("and" for "can")'),
        ('the main symptoms to look for', 'the [main symptoms to look for](%s)' % L_LOW,
         'Endocrine Society guideline on adrenal insufficiency (Bornstein 2016): low blood pressure and postural '
         'dizziness, weight loss, salt craving, hyperpigmentation, appetite loss, low sodium and high potassium'),
        ('the most important indicators', 'the [most important indicators](%s)' % L_HIGH,
         'Endocrine Society guideline on Cushing\'s syndrome (Nieman 2008), its "features that best discriminate": '
         'easy bruising, facial plethora, proximal muscle weakness, reddish-purple striae over 1 cm wide'),
    ],
}
REPLACES = {
    'W-P48': ['Who it\'s for: People running high or *reactive* cortisol'],
    'W-P51': ['⚠️ The catch, again: PS is only for genuinely high cortisol',
              'Flat / numb / no drive--you\'ve over-suppressed.',
              'More wired, not less--racing thoughts, 3 a.m. waking'],
}


def main():
    write = '--write' in sys.argv
    ans = json.loads(ANS.read_text(encoding='utf-8'))
    items = {it['id']: it for it in ans['items']}
    art = ARTICLE.read_text(encoding='utf-8')
    before_sha = hashlib.sha256(art.encode()).hexdigest()
    blocks = art.split('\n\n')
    rec = []
    for cid, starts in REPLACES.items():
        it = items[cid]
        assert it['status'] == 'revise' and it.get('your_version'), cid
        idx = []
        for s in starts:
            (i,) = [k for k, b in enumerate(blocks) if b.startswith(s)]
            idx.append(i)
        assert idx == list(range(idx[0], idx[0] + len(idx))), (cid, idx)
        old = [blocks[i] for i in idx]
        new = it['your_version'].strip()
        done = []
        for a, b, why in FIXES.get(cid, []):
            assert new.count(a) == 1, (cid, a)
            new = new.replace(a, b)
            done.append({'from': a, 'to': b, 'why': why})
        G.require(str(LEDGER), [it['your_version']], owner_approved={
            'card': cid, 'words': it['comment'][:300], 'where': '%s, exported %s' % (ANS.name, ans['exported_at'])})
        blocks[idx[0]:idx[-1] + 1] = [new]
        rec.append({'card': cid, 'status': 'revise', 'his_comment': it['comment'][:600], 'before': old,
                    'after': new, 'fixed_without_a_card': done})
    art = '\n\n'.join(blocks)
    if not write:
        print('ok, not written (give --write)')
        return
    ARTICLE.write_text(art, encoding='utf-8')
    OUT.write_text(json.dumps({'answers': ANS.name, 'article_before': before_sha,
                               'article_after': hashlib.sha256(art.encode()).hexdigest(), 'applied': rec,
                               'left_for_a_card': 'P54 and P55 no longer fit his P51 (how you feel cannot tell high '
                                                  'cortisol from low); a card, x1205a'},
                              ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print('written: HUMANIZED-SO-FAR.md %s -> %s' % (before_sha[:8], hashlib.sha256(art.encode()).hexdigest()[:8]))


if __name__ == '__main__':
    main()
