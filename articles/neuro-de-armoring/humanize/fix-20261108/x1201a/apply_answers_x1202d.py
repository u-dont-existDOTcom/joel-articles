"""Put his answers on Neuro De-Armoring Cards, 2 December (4) (x1202d, exported 2026-12-03 00:08 UTC) into
HUMANIZED-SO-FAR.md.

W-P59 came back Approved: the card's two paragraphs go in from the comparison read's pair (read-1202s, with the DAWS
link), after a check that they are the text he approved. W-P61 and W-P69 came back Revise with his own versions, each
Human High in one window by his own check (b2bafcc8, 546336d0; HIS-CHECKS-X1203.json); they go in as he wrote them,
read from his answers file, never retyped. His P69 drops four links; three of their claims are still in it, so those
links go back on the words that carry the claim (gate E380), listed in APPLIED-X1202D.json; the fourth, the case
report, goes with the story he cut, and MedlinePlus still backs "can cause serotonin syndrome".

  python3 articles/neuro-de-armoring/humanize/fix-20261108/x1201a/apply_answers_x1202d.py [--write]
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
sys.path.insert(0, str(HERE))
import apply_gate as G  # noqa: E402

ARTICLE = H / 'HUMANIZED-SO-FAR.md'
LEDGER = H / 'pangram-ledger.jsonl'
ANS = HERE / 'ANSWERS-X1202D-20261203-0008.json'
OUT = HERE / 'APPLIED-X1202D.json'
LINK = re.compile(r'\[([^\]]*)\]\([^)]*\)')

L_MED = 'https://medlineplus.gov/ency/article/007272.htm'
L_HARM = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7678905/'
L_REC = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4813425/'
FIXES = {
    'W-P69': [
        ('can cause serotonin syndrome', 'can cause [serotonin syndrome](%s)' % L_MED,
         'the MedlinePlus link, which the paragraph had on "Serotonin syndrome"'),
        ('on the same day as ayahuasca', 'on the same day as [ayahuasca](%s)' % L_HARM,
         'the harmala MAOI link, which backs why ayahuasca and 5-HTP don\'t mix'),
        ('as those don\'t raise serotonin', 'as those [don\'t raise serotonin](%s)' % L_REC,
         'the link that backed "act on serotonin receptors rather than raising serotonin"'),
    ],
}


def main():
    write = '--write' in sys.argv
    ans = json.loads(ANS.read_text(encoding='utf-8'))
    items = {it['id']: it for it in ans['items']}
    art = ARTICLE.read_text(encoding='utf-8')
    before_sha = hashlib.sha256(art.encode()).hexdigest()
    blocks = art.split('\n\n')

    def block(start):
        (b,) = [x for x in blocks if x.startswith(start)]
        return b
    rec = []
    # W-P59: approved
    it = items['W-P59']
    assert it['status'] == 'approved'
    pair = json.loads((HERE / 'read-1202s' / 'PAIRS.json').read_text(encoding='utf-8'))
    old, new = pair['old']['p59'], pair['new']['p59']
    assert art.count(old) == 1 and LINK.sub(r'\1', new) == it['my_version'], 'W-P59 is not what he approved'
    G.require(str(LEDGER), [LINK.sub(r'\1', p) for p in new.split('\n\n')], owner_approved={
        'card': 'W-P59', 'words': 'approved; ' + it['comment'][:200], 'where': ANS.name})
    art = art.replace(old, new)
    rec.append({'card': 'W-P59', 'status': 'approved', 'his_comment': it['comment'], 'before': old, 'after': new})
    # W-P61, W-P69: his versions
    for cid, start in (('W-P61', 'Scott added a standard dose of UMP'),
                       ('W-P69', '[Serotonin syndrome](https://medlineplus.gov/ency/article/007272.htm) usually comes')):
        it = items[cid]
        assert it['status'] == 'revise' and it.get('your_version'), cid
        old = block(start)
        new = it['your_version']
        done = []
        for a, b, why in FIXES.get(cid, []):
            assert new.count(a) == 1, (cid, a)
            new = new.replace(a, b)
            done.append({'from': a, 'to': b, 'why': why})
        G.require(str(LEDGER), [it['your_version']], owner_approved={
            'card': cid, 'words': it['comment'][:300], 'where': '%s, exported %s' % (ANS.name, ans['exported_at'])})
        art = art.replace(old, new)
        rec.append({'card': cid, 'status': 'revise', 'his_comment': it['comment'], 'before': old, 'after': new,
                    'fixed_without_a_card': done})
    if not write:
        print('ok, not written (give --write)')
        return
    ARTICLE.write_text(art, encoding='utf-8')
    OUT.write_text(json.dumps({'answers': ANS.name, 'article_before': before_sha,
                               'article_after': hashlib.sha256(art.encode()).hexdigest(), 'applied': rec,
                               'left_out': [{'link': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5580516/',
                                             'why': 'the case report went with the story he cut; MedlinePlus still '
                                                    'backs "can cause serotonin syndrome"'}]},
                              ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print('written: HUMANIZED-SO-FAR.md %s -> %s' % (before_sha[:8], hashlib.sha256(art.encode()).hexdigest()[:8]))


if __name__ == '__main__':
    main()
